"""
Pattern 21.01: Saga
Long-running distributed transactions
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class SagaState(TypedDict):
    """State for Saga pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: SagaState) -> SagaState:
    """Saga agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Saga: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Saga", "status": "completed"}
    return state


def create_saga():
    """Create Saga workflow."""
    workflow = StateGraph(SagaState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_saga()
    result = workflow.invoke({"input": "Test Saga", "output": "", "metadata": {}})
    print(f"\n=== Saga Pattern ===\nOutput: {result['output'][:200]}...")
