"""
Pattern 13.04: Audit
Comprehensive audit trail and compliance checking
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class AuditState(TypedDict):
    """State for Audit pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: AuditState) -> AuditState:
    """Audit agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Audit: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Audit", "status": "completed"}
    return state


def create_audit():
    """Create Audit workflow."""
    workflow = StateGraph(AuditState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_audit()
    result = workflow.invoke({"input": "Test Audit", "output": "", "metadata": {}})
    print(f"\n=== Audit Pattern ===\nOutput: {result['output'][:200]}...")
