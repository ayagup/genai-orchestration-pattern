"""
Pattern 12.02: Role-Based
Agents assigned specific roles and permissions
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class RoleBasedState(TypedDict):
    """State for Role-Based pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: RoleBasedState) -> RoleBasedState:
    """Role-Based agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Role-Based: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Role-Based", "status": "completed"}
    return state


def create_role_based():
    """Create Role-Based workflow."""
    workflow = StateGraph(RoleBasedState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_role_based()
    result = workflow.invoke({"input": "Test Role-Based", "output": "", "metadata": {}})
    print(f"\n=== Role-Based Pattern ===\nOutput: {result['output'][:200]}...")
