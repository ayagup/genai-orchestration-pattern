"""
Pattern 26.04: Localization
Multi-language and cultural adaptation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class LocalizationState(TypedDict):
    """State for Localization pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: LocalizationState) -> LocalizationState:
    """Localization agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Localization: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Localization", "status": "completed"}
    return state


def create_localization():
    """Create Localization workflow."""
    workflow = StateGraph(LocalizationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_localization()
    result = workflow.invoke({"input": "Test Localization", "output": "", "metadata": {}})
    print(f"\n=== Localization Pattern ===\nOutput: {result['output'][:200]}...")
