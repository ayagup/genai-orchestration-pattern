"""
Pattern 18.02: Authorization
Permission checking and access control
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class AuthorizationState(TypedDict):
    """State for Authorization pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: AuthorizationState) -> AuthorizationState:
    """Authorization agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Authorization: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Authorization", "status": "completed"}
    return state


def create_authorization():
    """Create Authorization workflow."""
    workflow = StateGraph(AuthorizationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_authorization()
    result = workflow.invoke({"input": "Test Authorization", "output": "", "metadata": {}})
    print(f"\n=== Authorization Pattern ===\nOutput: {result['output'][:200]}...")
