"""
Pattern 20.04: Bridge
Connect disparate systems
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class BridgeState(TypedDict):
    """State for Bridge pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: BridgeState) -> BridgeState:
    """Bridge agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Bridge: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Bridge", "status": "completed"}
    return state


def create_bridge():
    """Create Bridge workflow."""
    workflow = StateGraph(BridgeState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_bridge()
    result = workflow.invoke({"input": "Test Bridge", "output": "", "metadata": {}})
    print(f"\n=== Bridge Pattern ===\nOutput: {result['output'][:200]}...")
