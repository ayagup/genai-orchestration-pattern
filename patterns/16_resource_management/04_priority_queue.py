"""
Pattern 16.04: Priority Queue
Task prioritization with queue management
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class PriorityQueueState(TypedDict):
    """State for Priority Queue pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: PriorityQueueState) -> PriorityQueueState:
    """Priority Queue agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Priority Queue: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Priority Queue", "status": "completed"}
    return state


def create_priority_queue():
    """Create Priority Queue workflow."""
    workflow = StateGraph(PriorityQueueState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_priority_queue()
    result = workflow.invoke({"input": "Test Priority Queue", "output": "", "metadata": {}})
    print(f"\n=== Priority Queue Pattern ===\nOutput: {result['output'][:200]}...")
