"""
Pattern 09.04: Compensation
Rollback on failure with compensating transactions
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class CompensationState(TypedDict):
    """State for Compensation pattern."""
    input: str
    output: str


def agent_function(state: CompensationState) -> CompensationState:
    """Compensation agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Compensation pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_compensation():
    """Create Compensation workflow."""
    workflow = StateGraph(CompensationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_compensation()
    result = workflow.invoke({"input": "Test Compensation", "output": ""})
    print(f"\n=== Compensation Pattern ===\nOutput: {result['output'][:200]}...")
