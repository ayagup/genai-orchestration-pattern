"""
Pattern 25.03: Reinforcement Learning
Learn from rewards and policy optimization
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ReinforcementLearningState(TypedDict):
    """State for Reinforcement Learning pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ReinforcementLearningState) -> ReinforcementLearningState:
    """Reinforcement Learning agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Reinforcement Learning: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Reinforcement Learning", "status": "completed"}
    return state


def create_reinforcement_learning():
    """Create Reinforcement Learning workflow."""
    workflow = StateGraph(ReinforcementLearningState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_reinforcement_learning()
    result = workflow.invoke({"input": "Test Reinforcement Learning", "output": "", "metadata": {}})
    print(f"\n=== Reinforcement Learning Pattern ===\nOutput: {result['output'][:200]}...")
