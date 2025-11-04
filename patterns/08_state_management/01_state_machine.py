"""
Pattern 08.01: State Machine
Explicit states and transitions
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class StateMachineState(TypedDict):
    """State for State Machine pattern."""
    input: str
    output: str


def agent_function(state: StateMachineState) -> StateMachineState:
    """State Machine agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using State Machine pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_state_machine():
    """Create State Machine workflow."""
    workflow = StateGraph(StateMachineState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_state_machine()
    result = workflow.invoke({"input": "Test State Machine", "output": ""})
    print(f"\n=== State Machine Pattern ===\nOutput: {result['output'][:200]}...")
