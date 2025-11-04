"""
Pattern 16.01: Pool
Agent pool management and resource allocation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class PoolState(TypedDict):
    """State for Pool pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: PoolState) -> PoolState:
    """Pool agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Pool: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Pool", "status": "completed"}
    return state


def create_pool():
    """Create Pool workflow."""
    workflow = StateGraph(PoolState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_pool()
    result = workflow.invoke({"input": "Test Pool", "output": "", "metadata": {}})
    print(f"\n=== Pool Pattern ===\nOutput: {result['output'][:200]}...")
