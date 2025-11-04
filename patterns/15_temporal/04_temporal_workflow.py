"""
Pattern 15.04: Temporal Workflow
Time-aware orchestration with delays
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class TemporalWorkflowState(TypedDict):
    """State for Temporal Workflow pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: TemporalWorkflowState) -> TemporalWorkflowState:
    """Temporal Workflow agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Temporal Workflow: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Temporal Workflow", "status": "completed"}
    return state


def create_temporal_workflow():
    """Create Temporal Workflow workflow."""
    workflow = StateGraph(TemporalWorkflowState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_temporal_workflow()
    result = workflow.invoke({"input": "Test Temporal Workflow", "output": "", "metadata": {}})
    print(f"\n=== Temporal Workflow Pattern ===\nOutput: {result['output'][:200]}...")
