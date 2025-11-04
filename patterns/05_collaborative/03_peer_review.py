"""
Pattern 05.03: Peer Review
Agents review each other's work
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class PeerReviewState(TypedDict):
    """State for Peer Review pattern."""
    input: str
    output: str


def agent_function(state: PeerReviewState) -> PeerReviewState:
    """Peer Review agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Peer Review pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_peer_review():
    """Create Peer Review workflow."""
    workflow = StateGraph(PeerReviewState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_peer_review()
    result = workflow.invoke({"input": "Test Peer Review", "output": ""})
    print(f"\n=== Peer Review Pattern ===\nOutput: {result['output'][:200]}...")
