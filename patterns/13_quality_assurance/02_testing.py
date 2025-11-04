"""
Pattern 13.02: Testing
Automated testing of agent outputs
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class TestingState(TypedDict):
    """State for Testing pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: TestingState) -> TestingState:
    """Testing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Testing: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Testing", "status": "completed"}
    return state


def create_testing():
    """Create Testing workflow."""
    workflow = StateGraph(TestingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_testing()
    result = workflow.invoke({"input": "Test Testing", "output": "", "metadata": {}})
    print(f"\n=== Testing Pattern ===\nOutput: {result['output'][:200]}...")
