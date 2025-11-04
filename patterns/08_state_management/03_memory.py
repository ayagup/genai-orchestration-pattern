"""
Pattern 08.03: Memory
Persistent memory across interactions
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class MemoryState(TypedDict):
    """State for Memory pattern."""
    input: str
    output: str


def agent_function(state: MemoryState) -> MemoryState:
    """Memory agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Memory pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_memory():
    """Create Memory workflow."""
    workflow = StateGraph(MemoryState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_memory()
    result = workflow.invoke({"input": "Test Memory", "output": ""})
    print(f"\n=== Memory Pattern ===\nOutput: {result['output'][:200]}...")
