"""
Pattern 29.04: Shadow
Parallel execution for testing
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ShadowState(TypedDict):
    """State for Shadow pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ShadowState) -> ShadowState:
    """Shadow agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Shadow: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Shadow", "status": "completed"}
    return state


def create_shadow():
    """Create Shadow workflow."""
    workflow = StateGraph(ShadowState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_shadow()
    result = workflow.invoke({"input": "Test Shadow", "output": "", "metadata": {}})
    print(f"\n=== Shadow Pattern ===\nOutput: {result['output'][:200]}...")
