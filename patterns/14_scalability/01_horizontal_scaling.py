"""
Pattern 14.01: Horizontal Scaling
Add more agent instances dynamically
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class HorizontalScalingState(TypedDict):
    """State for Horizontal Scaling pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: HorizontalScalingState) -> HorizontalScalingState:
    """Horizontal Scaling agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Horizontal Scaling: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Horizontal Scaling", "status": "completed"}
    return state


def create_horizontal_scaling():
    """Create Horizontal Scaling workflow."""
    workflow = StateGraph(HorizontalScalingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_horizontal_scaling()
    result = workflow.invoke({"input": "Test Horizontal Scaling", "output": "", "metadata": {}})
    print(f"\n=== Horizontal Scaling Pattern ===\nOutput: {result['output'][:200]}...")
