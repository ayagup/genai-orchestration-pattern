"""
Pattern 29.01: Mock
Simulated agents for testing
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class MockState(TypedDict):
    """State for Mock pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: MockState) -> MockState:
    """Mock agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Mock: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Mock", "status": "completed"}
    return state


def create_mock():
    """Create Mock workflow."""
    workflow = StateGraph(MockState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_mock()
    result = workflow.invoke({"input": "Test Mock", "output": "", "metadata": {}})
    print(f"\n=== Mock Pattern ===\nOutput: {result['output'][:200]}...")
