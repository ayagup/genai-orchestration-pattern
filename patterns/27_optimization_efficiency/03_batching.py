"""
Pattern 27.03: Batching
Batch processing for throughput optimization
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class BatchingState(TypedDict):
    """State for Batching pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: BatchingState) -> BatchingState:
    """Batching agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Batching: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Batching", "status": "completed"}
    return state


def create_batching():
    """Create Batching workflow."""
    workflow = StateGraph(BatchingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_batching()
    result = workflow.invoke({"input": "Test Batching", "output": "", "metadata": {}})
    print(f"\n=== Batching Pattern ===\nOutput: {result['output'][:200]}...")
