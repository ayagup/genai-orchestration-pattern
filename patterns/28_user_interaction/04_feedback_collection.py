"""
Pattern 28.04: Feedback Collection
User feedback integration and learning
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class FeedbackCollectionState(TypedDict):
    """State for Feedback Collection pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: FeedbackCollectionState) -> FeedbackCollectionState:
    """Feedback Collection agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Feedback Collection: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Feedback Collection", "status": "completed"}
    return state


def create_feedback_collection():
    """Create Feedback Collection workflow."""
    workflow = StateGraph(FeedbackCollectionState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_feedback_collection()
    result = workflow.invoke({"input": "Test Feedback Collection", "output": "", "metadata": {}})
    print(f"\n=== Feedback Collection Pattern ===\nOutput: {result['output'][:200]}...")
