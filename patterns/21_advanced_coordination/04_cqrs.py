"""
Pattern 21.04: CQRS
Command-query separation pattern
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class CqrsState(TypedDict):
    """State for CQRS pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: CqrsState) -> CqrsState:
    """CQRS agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using CQRS: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "CQRS", "status": "completed"}
    return state


def create_cqrs():
    """Create CQRS workflow."""
    workflow = StateGraph(CqrsState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_cqrs()
    result = workflow.invoke({"input": "Test CQRS", "output": "", "metadata": {}})
    print(f"\n=== CQRS Pattern ===\nOutput: {result['output'][:200]}...")
