"""
Pattern 04.02: Supervisor-Subordinate
Hierarchical command structure with escalation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class SupervisorSubordinateState(TypedDict):
    """State for Supervisor-Subordinate pattern."""
    input: str
    output: str


def agent_function(state: SupervisorSubordinateState) -> SupervisorSubordinateState:
    """Supervisor-Subordinate agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Supervisor-Subordinate pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_supervisor_subordinate():
    """Create Supervisor-Subordinate workflow."""
    workflow = StateGraph(SupervisorSubordinateState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_supervisor_subordinate()
    result = workflow.invoke({"input": "Test Supervisor-Subordinate", "output": ""})
    print(f"\n=== Supervisor-Subordinate Pattern ===\nOutput: {result['output'][:200]}...")
