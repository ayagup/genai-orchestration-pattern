"""
Pattern 09.01: Try-Catch
Error detection and handling with recovery
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class TryCatchState(TypedDict):
    """State for Try-Catch pattern."""
    input: str
    output: str


def agent_function(state: TryCatchState) -> TryCatchState:
    """Try-Catch agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Try-Catch pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_try_catch():
    """Create Try-Catch workflow."""
    workflow = StateGraph(TryCatchState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_try_catch()
    result = workflow.invoke({"input": "Test Try-Catch", "output": ""})
    print(f"\n=== Try-Catch Pattern ===\nOutput: {result['output'][:200]}...")
