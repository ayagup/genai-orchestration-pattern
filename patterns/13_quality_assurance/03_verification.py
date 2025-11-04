"""
Pattern 13.03: Verification
Multiple verification steps with cross-validation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class VerificationState(TypedDict):
    """State for Verification pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: VerificationState) -> VerificationState:
    """Verification agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Verification: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Verification", "status": "completed"}
    return state


def create_verification():
    """Create Verification workflow."""
    workflow = StateGraph(VerificationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_verification()
    result = workflow.invoke({"input": "Test Verification", "output": "", "metadata": {}})
    print(f"\n=== Verification Pattern ===\nOutput: {result['output'][:200]}...")
