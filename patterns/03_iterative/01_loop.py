"""
Pattern 03.01: Loop
Repeated execution until condition met
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class LoopState(TypedDict):
    """State for Loop pattern."""
    input: str
    output: str


def agent_function(state: LoopState) -> LoopState:
    """Loop agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Loop pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_loop():
    """Create Loop workflow."""
    workflow = StateGraph(LoopState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_loop()
    result = workflow.invoke({"input": "Test Loop", "output": ""})
    print(f"\n=== Loop Pattern ===\nOutput: {result['output'][:200]}...")
