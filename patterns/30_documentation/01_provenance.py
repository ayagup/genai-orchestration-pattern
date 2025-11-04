"""
Pattern 30.01: Provenance
Track data lineage and decision attribution
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ProvenanceState(TypedDict):
    """State for Provenance pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ProvenanceState) -> ProvenanceState:
    """Provenance agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Provenance: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Provenance", "status": "completed"}
    return state


def create_provenance():
    """Create Provenance workflow."""
    workflow = StateGraph(ProvenanceState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_provenance()
    result = workflow.invoke({"input": "Test Provenance", "output": "", "metadata": {}})
    print(f"\n=== Provenance Pattern ===\nOutput: {result['output'][:200]}...")
