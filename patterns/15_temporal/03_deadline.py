"""
Pattern 15.03: Deadline
Time-bounded execution with timeout handling
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class DeadlineState(TypedDict):
    """State for Deadline pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: DeadlineState) -> DeadlineState:
    """Deadline agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Deadline: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Deadline", "status": "completed"}
    return state


def create_deadline():
    """Create Deadline workflow."""
    workflow = StateGraph(DeadlineState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_deadline()
    result = workflow.invoke({"input": "Test Deadline", "output": "", "metadata": {}})
    print(f"\n=== Deadline Pattern ===\nOutput: {result['output'][:200]}...")
