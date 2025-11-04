"""
Pattern 30.02: Explanation
Generate explanations for transparency
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ExplanationState(TypedDict):
    """State for Explanation pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ExplanationState) -> ExplanationState:
    """Explanation agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Explanation: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Explanation", "status": "completed"}
    return state


def create_explanation():
    """Create Explanation workflow."""
    workflow = StateGraph(ExplanationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_explanation()
    result = workflow.invoke({"input": "Test Explanation", "output": "", "metadata": {}})
    print(f"\n=== Explanation Pattern ===\nOutput: {result['output'][:200]}...")
