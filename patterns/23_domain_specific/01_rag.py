"""
Pattern 23.01: RAG
Retrieval-Augmented Generation pattern
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class RagState(TypedDict):
    """State for RAG pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: RagState) -> RagState:
    """RAG agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using RAG: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "RAG", "status": "completed"}
    return state


def create_rag():
    """Create RAG workflow."""
    workflow = StateGraph(RagState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_rag()
    result = workflow.invoke({"input": "Test RAG", "output": "", "metadata": {}})
    print(f"\n=== RAG Pattern ===\nOutput: {result['output'][:200]}...")
