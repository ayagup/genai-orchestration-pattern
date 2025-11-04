"""
Pattern 19.04: Dashboard
Real-time visualization of agent activities
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class DashboardState(TypedDict):
    """State for Dashboard pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: DashboardState) -> DashboardState:
    """Dashboard agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Dashboard: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Dashboard", "status": "completed"}
    return state


def create_dashboard():
    """Create Dashboard workflow."""
    workflow = StateGraph(DashboardState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_dashboard()
    result = workflow.invoke({"input": "Test Dashboard", "output": "", "metadata": {}})
    print(f"\n=== Dashboard Pattern ===\nOutput: {result['output'][:200]}...")
