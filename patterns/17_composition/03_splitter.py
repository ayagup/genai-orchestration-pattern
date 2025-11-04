"""
Pattern 17.03: Splitter
Decompose complex tasks for distribution
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class SplitterState(TypedDict):
    """State for Splitter pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: SplitterState) -> SplitterState:
    """Splitter agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Splitter: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Splitter", "status": "completed"}
    return state


def create_splitter():
    """Create Splitter workflow."""
    workflow = StateGraph(SplitterState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_splitter()
    result = workflow.invoke({"input": "Test Splitter", "output": "", "metadata": {}})
    print(f"\n=== Splitter Pattern ===\nOutput: {result['output'][:200]}...")
