"""
Pattern 17.02: Aggregator
Combine multiple agent outputs
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class AggregatorState(TypedDict):
    """State for Aggregator pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: AggregatorState) -> AggregatorState:
    """Aggregator agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Aggregator: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Aggregator", "status": "completed"}
    return state


def create_aggregator():
    """Create Aggregator workflow."""
    workflow = StateGraph(AggregatorState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_aggregator()
    result = workflow.invoke({"input": "Test Aggregator", "output": "", "metadata": {}})
    print(f"\n=== Aggregator Pattern ===\nOutput: {result['output'][:200]}...")
