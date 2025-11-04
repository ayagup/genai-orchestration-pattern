"""
Pattern 19.02: Metrics
Performance metrics and health indicators
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class MetricsState(TypedDict):
    """State for Metrics pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: MetricsState) -> MetricsState:
    """Metrics agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Metrics: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Metrics", "status": "completed"}
    return state


def create_metrics():
    """Create Metrics workflow."""
    workflow = StateGraph(MetricsState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_metrics()
    result = workflow.invoke({"input": "Test Metrics", "output": "", "metadata": {}})
    print(f"\n=== Metrics Pattern ===\nOutput: {result['output'][:200]}...")
