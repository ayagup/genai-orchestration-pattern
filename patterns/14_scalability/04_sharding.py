"""
Pattern 14.04: Sharding
Data and task partitioning across agents
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ShardingState(TypedDict):
    """State for Sharding pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ShardingState) -> ShardingState:
    """Sharding agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Sharding: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Sharding", "status": "completed"}
    return state


def create_sharding():
    """Create Sharding workflow."""
    workflow = StateGraph(ShardingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_sharding()
    result = workflow.invoke({"input": "Test Sharding", "output": "", "metadata": {}})
    print(f"\n=== Sharding Pattern ===\nOutput: {result['output'][:200]}...")
