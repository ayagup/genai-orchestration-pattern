"""
Pattern 09.03: Bulkhead
Isolate failures through resource partitioning
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class BulkheadState(TypedDict):
    """State for Bulkhead pattern."""
    input: str
    output: str


def agent_function(state: BulkheadState) -> BulkheadState:
    """Bulkhead agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Bulkhead pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_bulkhead():
    """Create Bulkhead workflow."""
    workflow = StateGraph(BulkheadState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_bulkhead()
    result = workflow.invoke({"input": "Test Bulkhead", "output": ""})
    print(f"\n=== Bulkhead Pattern ===\nOutput: {result['output'][:200]}...")
