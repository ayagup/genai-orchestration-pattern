"""
Pattern 24.03: Health Check
Regular health monitoring and recovery
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class HealthCheckState(TypedDict):
    """State for Health Check pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: HealthCheckState) -> HealthCheckState:
    """Health Check agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Health Check: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Health Check", "status": "completed"}
    return state


def create_health_check():
    """Create Health Check workflow."""
    workflow = StateGraph(HealthCheckState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_health_check()
    result = workflow.invoke({"input": "Test Health Check", "output": "", "metadata": {}})
    print(f"\n=== Health Check Pattern ===\nOutput: {result['output'][:200]}...")
