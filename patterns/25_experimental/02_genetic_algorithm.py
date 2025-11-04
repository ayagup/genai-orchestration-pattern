"""
Pattern 25.02: Genetic Algorithm
Evolution of solutions
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class GeneticAlgorithmState(TypedDict):
    """State for Genetic Algorithm pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: GeneticAlgorithmState) -> GeneticAlgorithmState:
    """Genetic Algorithm agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Genetic Algorithm: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Genetic Algorithm", "status": "completed"}
    return state


def create_genetic_algorithm():
    """Create Genetic Algorithm workflow."""
    workflow = StateGraph(GeneticAlgorithmState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_genetic_algorithm()
    result = workflow.invoke({"input": "Test Genetic Algorithm", "output": "", "metadata": {}})
    print(f"\n=== Genetic Algorithm Pattern ===\nOutput: {result['output'][:200]}...")
