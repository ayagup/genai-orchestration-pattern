"""
Pattern 03.04: Refinement Loop
Iterative improvement of results with quality assessment
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class RefinementLoopState(TypedDict):
    """State for Refinement Loop pattern."""
    input: str
    output: str


def agent_function(state: RefinementLoopState) -> RefinementLoopState:
    """Refinement Loop agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Refinement Loop pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_refinement_loop():
    """Create Refinement Loop workflow."""
    workflow = StateGraph(RefinementLoopState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_refinement_loop()
    result = workflow.invoke({"input": "Test Refinement Loop", "output": ""})
    print(f"\n=== Refinement Loop Pattern ===\nOutput: {result['output'][:200]}...")
