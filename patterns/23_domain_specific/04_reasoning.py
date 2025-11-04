"""
Pattern 23.04: Reasoning
Chain-of-thought and logical inference
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ReasoningState(TypedDict):
    """State for Reasoning pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ReasoningState) -> ReasoningState:
    """Reasoning agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Reasoning: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Reasoning", "status": "completed"}
    return state


def create_reasoning():
    """Create Reasoning workflow."""
    workflow = StateGraph(ReasoningState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_reasoning()
    result = workflow.invoke({"input": "Test Reasoning", "output": "", "metadata": {}})
    print(f"\n=== Reasoning Pattern ===\nOutput: {result['output'][:200]}...")
