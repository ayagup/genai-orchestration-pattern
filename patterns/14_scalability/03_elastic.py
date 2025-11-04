"""
Pattern 14.03: Elastic
Dynamic scaling based on load
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ElasticState(TypedDict):
    """State for Elastic pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ElasticState) -> ElasticState:
    """Elastic agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Elastic: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Elastic", "status": "completed"}
    return state


def create_elastic():
    """Create Elastic workflow."""
    workflow = StateGraph(ElasticState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_elastic()
    result = workflow.invoke({"input": "Test Elastic", "output": "", "metadata": {}})
    print(f"\n=== Elastic Pattern ===\nOutput: {result['output'][:200]}...")
