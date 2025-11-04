"""
Pattern 29.03: Canary
Gradual rollout with risk mitigation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class CanaryState(TypedDict):
    """State for Canary pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: CanaryState) -> CanaryState:
    """Canary agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Canary: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Canary", "status": "completed"}
    return state


def create_canary():
    """Create Canary workflow."""
    workflow = StateGraph(CanaryState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_canary()
    result = workflow.invoke({"input": "Test Canary", "output": "", "metadata": {}})
    print(f"\n=== Canary Pattern ===\nOutput: {result['output'][:200]}...")
