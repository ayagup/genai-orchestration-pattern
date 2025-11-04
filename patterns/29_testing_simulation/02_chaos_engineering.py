"""
Pattern 29.02: Chaos Engineering
Intentional failure injection
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ChaosEngineeringState(TypedDict):
    """State for Chaos Engineering pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ChaosEngineeringState) -> ChaosEngineeringState:
    """Chaos Engineering agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Chaos Engineering: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Chaos Engineering", "status": "completed"}
    return state


def create_chaos_engineering():
    """Create Chaos Engineering workflow."""
    workflow = StateGraph(ChaosEngineeringState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_chaos_engineering()
    result = workflow.invoke({"input": "Test Chaos Engineering", "output": "", "metadata": {}})
    print(f"\n=== Chaos Engineering Pattern ===\nOutput: {result['output'][:200]}...")
