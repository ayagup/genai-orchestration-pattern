"""
Pattern 11.04: Streaming
Continuous data flow with real-time processing
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class StreamingState(TypedDict):
    """State for Streaming pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: StreamingState) -> StreamingState:
    """Streaming agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Streaming: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Streaming", "status": "completed"}
    return state


def create_streaming():
    """Create Streaming workflow."""
    workflow = StateGraph(StreamingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_streaming()
    result = workflow.invoke({"input": "Test Streaming", "output": "", "metadata": {}})
    print(f"\n=== Streaming Pattern ===\nOutput: {result['output'][:200]}...")
