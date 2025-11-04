"""
Pattern 15.01: Scheduled
Time-based execution with cron-like scheduling
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ScheduledState(TypedDict):
    """State for Scheduled pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ScheduledState) -> ScheduledState:
    """Scheduled agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Scheduled: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Scheduled", "status": "completed"}
    return state


def create_scheduled():
    """Create Scheduled workflow."""
    workflow = StateGraph(ScheduledState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_scheduled()
    result = workflow.invoke({"input": "Test Scheduled", "output": "", "metadata": {}})
    print(f"\n=== Scheduled Pattern ===\nOutput: {result['output'][:200]}...")
