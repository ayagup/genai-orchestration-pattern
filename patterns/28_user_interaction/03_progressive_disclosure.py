"""
Pattern 28.03: Progressive Disclosure
Gradual information reveal
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ProgressiveDisclosureState(TypedDict):
    """State for Progressive Disclosure pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ProgressiveDisclosureState) -> ProgressiveDisclosureState:
    """Progressive Disclosure agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Progressive Disclosure: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Progressive Disclosure", "status": "completed"}
    return state


def create_progressive_disclosure():
    """Create Progressive Disclosure workflow."""
    workflow = StateGraph(ProgressiveDisclosureState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_progressive_disclosure()
    result = workflow.invoke({"input": "Test Progressive Disclosure", "output": "", "metadata": {}})
    print(f"\n=== Progressive Disclosure Pattern ===\nOutput: {result['output'][:200]}...")
