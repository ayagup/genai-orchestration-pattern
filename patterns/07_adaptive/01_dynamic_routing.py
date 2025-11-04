"""
Pattern 07.01: Dynamic Routing
Runtime determination of execution path
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class DynamicRoutingState(TypedDict):
    """State for Dynamic Routing pattern."""
    input: str
    output: str


def agent_function(state: DynamicRoutingState) -> DynamicRoutingState:
    """Dynamic Routing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Dynamic Routing pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_dynamic_routing():
    """Create Dynamic Routing workflow."""
    workflow = StateGraph(DynamicRoutingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_dynamic_routing()
    result = workflow.invoke({"input": "Test Dynamic Routing", "output": ""})
    print(f"\n=== Dynamic Routing Pattern ===\nOutput: {result['output'][:200]}...")
