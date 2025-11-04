"""
Pattern 18.01: Authentication
Agent identity verification and credentials
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class AuthenticationState(TypedDict):
    """State for Authentication pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: AuthenticationState) -> AuthenticationState:
    """Authentication agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Authentication: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Authentication", "status": "completed"}
    return state


def create_authentication():
    """Create Authentication workflow."""
    workflow = StateGraph(AuthenticationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_authentication()
    result = workflow.invoke({"input": "Test Authentication", "output": "", "metadata": {}})
    print(f"\n=== Authentication Pattern ===\nOutput: {result['output'][:200]}...")
