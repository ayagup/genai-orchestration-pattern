"""
Pattern 06.01: Feedback Loop
Output fed back as input for self-correction
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class FeedbackLoopState(TypedDict):
    """State for Feedback Loop pattern."""
    input: str
    output: str


def agent_function(state: FeedbackLoopState) -> FeedbackLoopState:
    """Feedback Loop agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Feedback Loop pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_feedback_loop():
    """Create Feedback Loop workflow."""
    workflow = StateGraph(FeedbackLoopState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_feedback_loop()
    result = workflow.invoke({"input": "Test Feedback Loop", "output": ""})
    print(f"\n=== Feedback Loop Pattern ===\nOutput: {result['output'][:200]}...")
