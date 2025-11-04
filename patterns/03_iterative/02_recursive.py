"""
Pattern 03.02: Recursive
Agent calls itself with modified parameters
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class RecursiveState(TypedDict):
    """State for Recursive pattern."""
    input: str
    output: str


def agent_function(state: RecursiveState) -> RecursiveState:
    """Recursive agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Recursive pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_recursive():
    """Create Recursive workflow."""
    workflow = StateGraph(RecursiveState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_recursive()
    result = workflow.invoke({"input": "Test Recursive", "output": ""})
    print(f"\n=== Recursive Pattern ===\nOutput: {result['output'][:200]}...")
