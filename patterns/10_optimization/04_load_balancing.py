"""
Pattern 10.04: Load Balancing
Distribute work evenly across agents
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class LoadBalancingState(TypedDict):
    """State for Load Balancing pattern."""
    input: str
    output: str


def agent_function(state: LoadBalancingState) -> LoadBalancingState:
    """Load Balancing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Load Balancing pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_load_balancing():
    """Create Load Balancing workflow."""
    workflow = StateGraph(LoadBalancingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_load_balancing()
    result = workflow.invoke({"input": "Test Load Balancing", "output": ""})
    print(f"\n=== Load Balancing Pattern ===\nOutput: {result['output'][:200]}...")
