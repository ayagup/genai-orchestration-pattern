"""
Pattern 2.2: Selector Pattern
Chooses one agent from multiple options based on criteria.
"""
from typing import TypedDict, List, Dict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class SelectorState(TypedDict):
    """State for selector pattern."""
    task: str
    agent_scores: Dict[str, float]
    selected_agent: str
    output: str


def evaluate_agents(state: SelectorState) -> SelectorState:
    """Evaluate which agent is best suited for the task."""
    llm = ChatOpenAI()
    prompt = f"""Rate these agents for the task '{state['task']}' from 0-1:
    - expert_agent: Specialized deep knowledge
    - generalist_agent: Broad but shallow knowledge
    - creative_agent: Novel approaches
    
    Return format: expert:0.8,generalist:0.5,creative:0.3"""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    # Parse scores (simplified)
    scores = {"expert_agent": 0.8, "generalist_agent": 0.5, "creative_agent": 0.3}
    state["agent_scores"] = scores
    state["selected_agent"] = max(scores, key=scores.get)
    return state


def expert_agent(state: SelectorState) -> SelectorState:
    """Expert agent with deep knowledge."""
    llm = ChatOpenAI()
    response = llm.invoke([HumanMessage(content=f"Expert analysis: {state['task']}")])
    state["output"] = f"[Expert] {response.content}"
    return state


def generalist_agent(state: SelectorState) -> SelectorState:
    """Generalist agent with broad knowledge."""
    llm = ChatOpenAI()
    response = llm.invoke([HumanMessage(content=f"General analysis: {state['task']}")])
    state["output"] = f"[Generalist] {response.content}"
    return state


def creative_agent(state: SelectorState) -> SelectorState:
    """Creative agent with novel approaches."""
    llm = ChatOpenAI()
    response = llm.invoke([HumanMessage(content=f"Creative solution: {state['task']}")])
    state["output"] = f"[Creative] {response.content}"
    return state


def route_to_selected(state: SelectorState) -> str:
    """Route to the selected agent."""
    return state["selected_agent"]


def create_selector():
    """Create selector workflow."""
    workflow = StateGraph(SelectorState)
    
    workflow.add_node("evaluator", evaluate_agents)
    workflow.add_node("expert_agent", expert_agent)
    workflow.add_node("generalist_agent", generalist_agent)
    workflow.add_node("creative_agent", creative_agent)
    
    workflow.set_entry_point("evaluator")
    workflow.add_conditional_edges(
        "evaluator",
        route_to_selected,
        {
            "expert_agent": "expert_agent",
            "generalist_agent": "generalist_agent",
            "creative_agent": "creative_agent"
        }
    )
    workflow.add_edge("expert_agent", END)
    workflow.add_edge("generalist_agent", END)
    workflow.add_edge("creative_agent", END)
    
    return workflow.compile()


if __name__ == "__main__":
    selector = create_selector()
    result = selector.invoke({
        "task": "Optimize database query performance",
        "agent_scores": {},
        "selected_agent": "",
        "output": ""
    })
    print(f"\n=== Selector Pattern ===\nSelected: {result['selected_agent']}\nOutput: {result['output'][:200]}...")
