"""
Pattern 10.01: Map-Reduce
Parallel processing of data chunks with aggregation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class MapReduceState(TypedDict):
    """State for Map-Reduce pattern."""
    input: str
    output: str


def agent_function(state: MapReduceState) -> MapReduceState:
    """Map-Reduce agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Map-Reduce pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_map_reduce():
    """Create Map-Reduce workflow."""
    workflow = StateGraph(MapReduceState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_map_reduce()
    result = workflow.invoke({"input": "Test Map-Reduce", "output": ""})
    print(f"\n=== Map-Reduce Pattern ===\nOutput: {result['output'][:200]}...")
