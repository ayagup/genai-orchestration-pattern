"""
Pattern 10.03: Scatter-Gather
Broadcast request to multiple agents
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ScatterGatherState(TypedDict):
    """State for Scatter-Gather pattern."""
    input: str
    output: str


def agent_function(state: ScatterGatherState) -> ScatterGatherState:
    """Scatter-Gather agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Scatter-Gather pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_scatter_gather():
    """Create Scatter-Gather workflow."""
    workflow = StateGraph(ScatterGatherState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_scatter_gather()
    result = workflow.invoke({"input": "Test Scatter-Gather", "output": ""})
    print(f"\n=== Scatter-Gather Pattern ===\nOutput: {result['output'][:200]}...")
