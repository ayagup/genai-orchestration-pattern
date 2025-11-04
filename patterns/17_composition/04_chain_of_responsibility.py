"""
Pattern 17.04: Chain of Responsibility
Request passed through processing chain
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ChainOfResponsibilityState(TypedDict):
    """State for Chain of Responsibility pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ChainOfResponsibilityState) -> ChainOfResponsibilityState:
    """Chain of Responsibility agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Chain of Responsibility: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Chain of Responsibility", "status": "completed"}
    return state


def create_chain_of_responsibility():
    """Create Chain of Responsibility workflow."""
    workflow = StateGraph(ChainOfResponsibilityState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_chain_of_responsibility()
    result = workflow.invoke({"input": "Test Chain of Responsibility", "output": "", "metadata": {}})
    print(f"\n=== Chain of Responsibility Pattern ===\nOutput: {result['output'][:200]}...")
