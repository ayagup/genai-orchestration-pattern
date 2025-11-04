"""
Pattern 26.02: Versioning
Agent version management and compatibility
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class VersioningState(TypedDict):
    """State for Versioning pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: VersioningState) -> VersioningState:
    """Versioning agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Versioning: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Versioning", "status": "completed"}
    return state


def create_versioning():
    """Create Versioning workflow."""
    workflow = StateGraph(VersioningState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_versioning()
    result = workflow.invoke({"input": "Test Versioning", "output": "", "metadata": {}})
    print(f"\n=== Versioning Pattern ===\nOutput: {result['output'][:200]}...")
