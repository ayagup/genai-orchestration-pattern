"""
Pattern 26.01: Transaction
ACID properties and distributed transactions
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class TransactionState(TypedDict):
    """State for Transaction pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: TransactionState) -> TransactionState:
    """Transaction agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Transaction: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Transaction", "status": "completed"}
    return state


def create_transaction():
    """Create Transaction workflow."""
    workflow = StateGraph(TransactionState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_transaction()
    result = workflow.invoke({"input": "Test Transaction", "output": "", "metadata": {}})
    print(f"\n=== Transaction Pattern ===\nOutput: {result['output'][:200]}...")
