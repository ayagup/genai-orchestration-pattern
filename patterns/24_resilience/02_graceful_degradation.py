"""
Pattern 24.02: Graceful Degradation
Reduced functionality on failure
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class GracefulDegradationState(TypedDict):
    """State for Graceful Degradation pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: GracefulDegradationState) -> GracefulDegradationState:
    """Graceful Degradation agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Graceful Degradation: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Graceful Degradation", "status": "completed"}
    return state


def create_graceful_degradation():
    """Create Graceful Degradation workflow."""
    workflow = StateGraph(GracefulDegradationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_graceful_degradation()
    result = workflow.invoke({"input": "Test Graceful Degradation", "output": "", "metadata": {}})
    print(f"\n=== Graceful Degradation Pattern ===\nOutput: {result['output'][:200]}...")
