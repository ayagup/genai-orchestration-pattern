"""
Pattern 20.03: Mediator
Centralized communication hub
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class MediatorState(TypedDict):
    """State for Mediator pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: MediatorState) -> MediatorState:
    """Mediator agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Mediator: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Mediator", "status": "completed"}
    return state


def create_mediator():
    """Create Mediator workflow."""
    workflow = StateGraph(MediatorState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_mediator()
    result = workflow.invoke({"input": "Test Mediator", "output": "", "metadata": {}})
    print(f"\n=== Mediator Pattern ===\nOutput: {result['output'][:200]}...")
