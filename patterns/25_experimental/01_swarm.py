"""
Pattern 25.01: Swarm
Swarm intelligence and collective behavior
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class SwarmState(TypedDict):
    """State for Swarm pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: SwarmState) -> SwarmState:
    """Swarm agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Swarm: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Swarm", "status": "completed"}
    return state


def create_swarm():
    """Create Swarm workflow."""
    workflow = StateGraph(SwarmState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_swarm()
    result = workflow.invoke({"input": "Test Swarm", "output": "", "metadata": {}})
    print(f"\n=== Swarm Pattern ===\nOutput: {result['output'][:200]}...")
