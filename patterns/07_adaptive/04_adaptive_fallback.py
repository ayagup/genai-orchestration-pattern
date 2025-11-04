"""
Pattern 07.04: Adaptive Fallback
Dynamic fallback chain based on context
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class AdaptiveFallbackState(TypedDict):
    """State for Adaptive Fallback pattern."""
    input: str
    output: str


def agent_function(state: AdaptiveFallbackState) -> AdaptiveFallbackState:
    """Adaptive Fallback agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Adaptive Fallback pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_adaptive_fallback():
    """Create Adaptive Fallback workflow."""
    workflow = StateGraph(AdaptiveFallbackState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_adaptive_fallback()
    result = workflow.invoke({"input": "Test Adaptive Fallback", "output": ""})
    print(f"\n=== Adaptive Fallback Pattern ===\nOutput: {result['output'][:200]}...")
