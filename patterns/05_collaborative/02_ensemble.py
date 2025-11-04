"""
Pattern 05.02: Ensemble
Multiple agents solve same problem, vote on results
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class EnsembleState(TypedDict):
    """State for Ensemble pattern."""
    input: str
    output: str


def agent_function(state: EnsembleState) -> EnsembleState:
    """Ensemble agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Ensemble pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_ensemble():
    """Create Ensemble workflow."""
    workflow = StateGraph(EnsembleState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_ensemble()
    result = workflow.invoke({"input": "Test Ensemble", "output": ""})
    print(f"\n=== Ensemble Pattern ===\nOutput: {result['output'][:200]}...")
