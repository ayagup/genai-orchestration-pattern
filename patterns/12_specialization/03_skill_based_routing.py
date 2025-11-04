"""
Pattern 12.03: Skill-Based Routing
Match tasks to agent capabilities
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class SkillBasedRoutingState(TypedDict):
    """State for Skill-Based Routing pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: SkillBasedRoutingState) -> SkillBasedRoutingState:
    """Skill-Based Routing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Skill-Based Routing: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Skill-Based Routing", "status": "completed"}
    return state


def create_skill_based_routing():
    """Create Skill-Based Routing workflow."""
    workflow = StateGraph(SkillBasedRoutingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_skill_based_routing()
    result = workflow.invoke({"input": "Test Skill-Based Routing", "output": "", "metadata": {}})
    print(f"\n=== Skill-Based Routing Pattern ===\nOutput: {result['output'][:200]}...")
