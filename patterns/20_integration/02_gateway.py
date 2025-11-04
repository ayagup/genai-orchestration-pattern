"""
Pattern 20.02: Gateway
Single entry point with API aggregation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class GatewayState(TypedDict):
    """State for Gateway pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: GatewayState) -> GatewayState:
    """Gateway agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Gateway: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Gateway", "status": "completed"}
    return state


def create_gateway():
    """Create Gateway workflow."""
    workflow = StateGraph(GatewayState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_gateway()
    result = workflow.invoke({"input": "Test Gateway", "output": "", "metadata": {}})
    print(f"\n=== Gateway Pattern ===\nOutput: {result['output'][:200]}...")
