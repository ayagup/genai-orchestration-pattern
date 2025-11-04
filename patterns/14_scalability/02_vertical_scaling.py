"""
Pattern 14.02: Vertical Scaling
Enhance agent capabilities and resources
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class VerticalScalingState(TypedDict):
    """State for Vertical Scaling pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: VerticalScalingState) -> VerticalScalingState:
    """Vertical Scaling agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Vertical Scaling: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Vertical Scaling", "status": "completed"}
    return state


def create_vertical_scaling():
    """Create Vertical Scaling workflow."""
    workflow = StateGraph(VerticalScalingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_vertical_scaling()
    result = workflow.invoke({"input": "Test Vertical Scaling", "output": "", "metadata": {}})
    print(f"\n=== Vertical Scaling Pattern ===\nOutput: {result['output'][:200]}...")
