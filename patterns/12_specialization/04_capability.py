"""
Pattern 12.04: Capability
Dynamic capability discovery and composition
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class CapabilityState(TypedDict):
    """State for Capability pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: CapabilityState) -> CapabilityState:
    """Capability agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Capability: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Capability", "status": "completed"}
    return state


def create_capability():
    """Create Capability workflow."""
    workflow = StateGraph(CapabilityState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_capability()
    result = workflow.invoke({"input": "Test Capability", "output": "", "metadata": {}})
    print(f"\n=== Capability Pattern ===\nOutput: {result['output'][:200]}...")
