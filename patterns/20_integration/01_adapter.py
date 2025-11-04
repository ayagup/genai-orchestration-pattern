"""
Pattern 20.01: Adapter
Interface translation and legacy integration
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class AdapterState(TypedDict):
    """State for Adapter pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: AdapterState) -> AdapterState:
    """Adapter agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Adapter: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Adapter", "status": "completed"}
    return state


def create_adapter():
    """Create Adapter workflow."""
    workflow = StateGraph(AdapterState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_adapter()
    result = workflow.invoke({"input": "Test Adapter", "output": "", "metadata": {}})
    print(f"\n=== Adapter Pattern ===\nOutput: {result['output'][:200]}...")
