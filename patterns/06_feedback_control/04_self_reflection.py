"""
Pattern 06.04: Self-Reflection
Agent evaluates its own output
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class SelfReflectionState(TypedDict):
    """State for Self-Reflection pattern."""
    input: str
    output: str


def agent_function(state: SelfReflectionState) -> SelfReflectionState:
    """Self-Reflection agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Self-Reflection pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_self_reflection():
    """Create Self-Reflection workflow."""
    workflow = StateGraph(SelfReflectionState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_self_reflection()
    result = workflow.invoke({"input": "Test Self-Reflection", "output": ""})
    print(f"\n=== Self-Reflection Pattern ===\nOutput: {result['output'][:200]}...")
