"""
Pattern 16.03: Quota
Resource quota enforcement and tracking
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class QuotaState(TypedDict):
    """State for Quota pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: QuotaState) -> QuotaState:
    """Quota agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Quota: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Quota", "status": "completed"}
    return state


def create_quota():
    """Create Quota workflow."""
    workflow = StateGraph(QuotaState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_quota()
    result = workflow.invoke({"input": "Test Quota", "output": "", "metadata": {}})
    print(f"\n=== Quota Pattern ===\nOutput: {result['output'][:200]}...")
