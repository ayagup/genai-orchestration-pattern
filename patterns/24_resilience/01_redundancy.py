"""
Pattern 24.01: Redundancy
Multiple redundant agents for failover
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class RedundancyState(TypedDict):
    """State for Redundancy pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: RedundancyState) -> RedundancyState:
    """Redundancy agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Redundancy: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Redundancy", "status": "completed"}
    return state


def create_redundancy():
    """Create Redundancy workflow."""
    workflow = StateGraph(RedundancyState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_redundancy()
    result = workflow.invoke({"input": "Test Redundancy", "output": "", "metadata": {}})
    print(f"\n=== Redundancy Pattern ===\nOutput: {result['output'][:200]}...")
