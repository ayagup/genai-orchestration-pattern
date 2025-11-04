"""
Pattern 22.04: Hybrid
Combine multiple orchestration patterns
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class HybridState(TypedDict):
    """State for Hybrid pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: HybridState) -> HybridState:
    """Hybrid agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Hybrid: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Hybrid", "status": "completed"}
    return state


def create_hybrid():
    """Create Hybrid workflow."""
    workflow = StateGraph(HybridState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_hybrid()
    result = workflow.invoke({"input": "Test Hybrid", "output": "", "metadata": {}})
    print(f"\n=== Hybrid Pattern ===\nOutput: {result['output'][:200]}...")
