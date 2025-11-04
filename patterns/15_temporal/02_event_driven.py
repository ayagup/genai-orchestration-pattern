"""
Pattern 15.02: Event-Driven
Trigger-based reactive execution
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class EventDrivenState(TypedDict):
    """State for Event-Driven pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: EventDrivenState) -> EventDrivenState:
    """Event-Driven agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Event-Driven: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Event-Driven", "status": "completed"}
    return state


def create_event_driven():
    """Create Event-Driven workflow."""
    workflow = StateGraph(EventDrivenState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_event_driven()
    result = workflow.invoke({"input": "Test Event-Driven", "output": "", "metadata": {}})
    print(f"\n=== Event-Driven Pattern ===\nOutput: {result['output'][:200]}...")
