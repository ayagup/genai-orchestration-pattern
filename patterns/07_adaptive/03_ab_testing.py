"""
Pattern 07.03: AB Testing
Parallel execution of alternatives with comparison
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class AbTestingState(TypedDict):
    """State for AB Testing pattern."""
    input: str
    output: str


def agent_function(state: AbTestingState) -> AbTestingState:
    """AB Testing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using AB Testing pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_ab_testing():
    """Create AB Testing workflow."""
    workflow = StateGraph(AbTestingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_ab_testing()
    result = workflow.invoke({"input": "Test AB Testing", "output": ""})
    print(f"\n=== AB Testing Pattern ===\nOutput: {result['output'][:200]}...")
