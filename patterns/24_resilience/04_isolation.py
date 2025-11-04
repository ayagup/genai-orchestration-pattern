"""
Pattern 24.04: Isolation
Failure isolation and blast radius limitation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class IsolationState(TypedDict):
    """State for Isolation pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: IsolationState) -> IsolationState:
    """Isolation agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Isolation: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Isolation", "status": "completed"}
    return state


def create_isolation():
    """Create Isolation workflow."""
    workflow = StateGraph(IsolationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_isolation()
    result = workflow.invoke({"input": "Test Isolation", "output": "", "metadata": {}})
    print(f"\n=== Isolation Pattern ===\nOutput: {result['output'][:200]}...")
