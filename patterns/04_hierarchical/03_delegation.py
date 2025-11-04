"""
Pattern 04.03: Delegation
High-level agent delegates to specialized agents
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class DelegationState(TypedDict):
    """State for Delegation pattern."""
    input: str
    output: str


def agent_function(state: DelegationState) -> DelegationState:
    """Delegation agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Delegation pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_delegation():
    """Create Delegation workflow."""
    workflow = StateGraph(DelegationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_delegation()
    result = workflow.invoke({"input": "Test Delegation", "output": ""})
    print(f"\n=== Delegation Pattern ===\nOutput: {result['output'][:200]}...")
