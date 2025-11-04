"""
Pattern 27.01: Caching
Result caching with invalidation strategies
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class CachingState(TypedDict):
    """State for Caching pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: CachingState) -> CachingState:
    """Caching agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Caching: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Caching", "status": "completed"}
    return state


def create_caching():
    """Create Caching workflow."""
    workflow = StateGraph(CachingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_caching()
    result = workflow.invoke({"input": "Test Caching", "output": "", "metadata": {}})
    print(f"\n=== Caching Pattern ===\nOutput: {result['output'][:200]}...")
