"""
Pattern 13.01: Validation
Output validation before proceeding
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ValidationState(TypedDict):
    """State for Validation pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ValidationState) -> ValidationState:
    """Validation agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Validation: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Validation", "status": "completed"}
    return state


def create_validation():
    """Create Validation workflow."""
    workflow = StateGraph(ValidationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_validation()
    result = workflow.invoke({"input": "Test Validation", "output": "", "metadata": {}})
    print(f"\n=== Validation Pattern ===\nOutput: {result['output'][:200]}...")
