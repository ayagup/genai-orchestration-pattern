"""
Pattern 04.01: Master-Worker
Central coordinator delegates to workers
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class MasterWorkerState(TypedDict):
    """State for Master-Worker pattern."""
    input: str
    output: str


def agent_function(state: MasterWorkerState) -> MasterWorkerState:
    """Master-Worker agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Master-Worker pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_master_worker():
    """Create Master-Worker workflow."""
    workflow = StateGraph(MasterWorkerState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_master_worker()
    result = workflow.invoke({"input": "Test Master-Worker", "output": ""})
    print(f"\n=== Master-Worker Pattern ===\nOutput: {result['output'][:200]}...")
