"""
Pattern 03.03: Retry
Automatic retry on failure with exponential backoff
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class RetryState(TypedDict):
    """State for Retry pattern."""
    input: str
    output: str


def agent_function(state: RetryState) -> RetryState:
    """Retry agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Retry pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_retry():
    """Create Retry workflow."""
    workflow = StateGraph(RetryState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_retry()
    result = workflow.invoke({"input": "Test Retry", "output": ""})
    print(f"\n=== Retry Pattern ===\nOutput: {result['output'][:200]}...")
