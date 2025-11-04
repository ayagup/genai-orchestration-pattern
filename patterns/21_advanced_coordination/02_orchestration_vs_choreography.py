"""
Pattern 21.02: Orchestration vs Choreography
Central vs decentralized coordination
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class OrchestrationVsChoreographyState(TypedDict):
    """State for Orchestration vs Choreography pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: OrchestrationVsChoreographyState) -> OrchestrationVsChoreographyState:
    """Orchestration vs Choreography agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Orchestration vs Choreography: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Orchestration vs Choreography", "status": "completed"}
    return state


def create_orchestration_vs_choreography():
    """Create Orchestration vs Choreography workflow."""
    workflow = StateGraph(OrchestrationVsChoreographyState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_orchestration_vs_choreography()
    result = workflow.invoke({"input": "Test Orchestration vs Choreography", "output": "", "metadata": {}})
    print(f"\n=== Orchestration vs Choreography Pattern ===\nOutput: {result['output'][:200]}...")
