"""
Pattern 19.03: Tracing
Distributed tracing and request correlation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class TracingState(TypedDict):
    """State for Tracing pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: TracingState) -> TracingState:
    """Tracing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Tracing: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Tracing", "status": "completed"}
    return state


def create_tracing():
    """Create Tracing workflow."""
    workflow = StateGraph(TracingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_tracing()
    result = workflow.invoke({"input": "Test Tracing", "output": "", "metadata": {}})
    print(f"\n=== Tracing Pattern ===\nOutput: {result['output'][:200]}...")
