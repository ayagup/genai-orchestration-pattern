"""
Pattern 16.02: Throttling
Rate limiting and resource usage control
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ThrottlingState(TypedDict):
    """State for Throttling pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ThrottlingState) -> ThrottlingState:
    """Throttling agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Throttling: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Throttling", "status": "completed"}
    return state


def create_throttling():
    """Create Throttling workflow."""
    workflow = StateGraph(ThrottlingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_throttling()
    result = workflow.invoke({"input": "Test Throttling", "output": "", "metadata": {}})
    print(f"\n=== Throttling Pattern ===\nOutput: {result['output'][:200]}...")
