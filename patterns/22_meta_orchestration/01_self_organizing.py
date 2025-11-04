"""
Pattern 22.01: Self-Organizing
Agents organize autonomously
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class SelfOrganizingState(TypedDict):
    """State for Self-Organizing pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: SelfOrganizingState) -> SelfOrganizingState:
    """Self-Organizing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Self-Organizing: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Self-Organizing", "status": "completed"}
    return state


def create_self_organizing():
    """Create Self-Organizing workflow."""
    workflow = StateGraph(SelfOrganizingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_self_organizing()
    result = workflow.invoke({"input": "Test Self-Organizing", "output": "", "metadata": {}})
    print(f"\n=== Self-Organizing Pattern ===\nOutput: {result['output'][:200]}...")
