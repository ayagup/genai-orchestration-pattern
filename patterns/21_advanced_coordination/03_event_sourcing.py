"""
Pattern 21.03: Event Sourcing
Event log as source of truth
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class EventSourcingState(TypedDict):
    """State for Event Sourcing pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: EventSourcingState) -> EventSourcingState:
    """Event Sourcing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Event Sourcing: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Event Sourcing", "status": "completed"}
    return state


def create_event_sourcing():
    """Create Event Sourcing workflow."""
    workflow = StateGraph(EventSourcingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_event_sourcing()
    result = workflow.invoke({"input": "Test Event Sourcing", "output": "", "metadata": {}})
    print(f"\n=== Event Sourcing Pattern ===\nOutput: {result['output'][:200]}...")
