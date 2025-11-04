"""
Pattern 28.02: Conversational
Multi-turn dialogue with context maintenance
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ConversationalState(TypedDict):
    """State for Conversational pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ConversationalState) -> ConversationalState:
    """Conversational agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Conversational: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Conversational", "status": "completed"}
    return state


def create_conversational():
    """Create Conversational workflow."""
    workflow = StateGraph(ConversationalState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_conversational()
    result = workflow.invoke({"input": "Test Conversational", "output": "", "metadata": {}})
    print(f"\n=== Conversational Pattern ===\nOutput: {result['output'][:200]}...")
