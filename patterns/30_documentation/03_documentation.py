"""
Pattern 30.03: Documentation
Self-documenting behavior and knowledge capture
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class DocumentationState(TypedDict):
    """State for Documentation pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: DocumentationState) -> DocumentationState:
    """Documentation agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Documentation: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Documentation", "status": "completed"}
    return state


def create_documentation():
    """Create Documentation workflow."""
    workflow = StateGraph(DocumentationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_documentation()
    result = workflow.invoke({"input": "Test Documentation", "output": "", "metadata": {}})
    print(f"\n=== Documentation Pattern ===\nOutput: {result['output'][:200]}...")
