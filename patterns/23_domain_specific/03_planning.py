"""
Pattern 23.03: Planning
Generate and optimize execution plans
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class PlanningState(TypedDict):
    """State for Planning pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: PlanningState) -> PlanningState:
    """Planning agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Planning: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Planning", "status": "completed"}
    return state


def create_planning():
    """Create Planning workflow."""
    workflow = StateGraph(PlanningState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_planning()
    result = workflow.invoke({"input": "Test Planning", "output": "", "metadata": {}})
    print(f"\n=== Planning Pattern ===\nOutput: {result['output'][:200]}...")
