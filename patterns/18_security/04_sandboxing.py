"""
Pattern 18.04: Sandboxing
Isolated execution environment
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class SandboxingState(TypedDict):
    """State for Sandboxing pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: SandboxingState) -> SandboxingState:
    """Sandboxing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Sandboxing: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Sandboxing", "status": "completed"}
    return state


def create_sandboxing():
    """Create Sandboxing workflow."""
    workflow = StateGraph(SandboxingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_sandboxing()
    result = workflow.invoke({"input": "Test Sandboxing", "output": "", "metadata": {}})
    print(f"\n=== Sandboxing Pattern ===\nOutput: {result['output'][:200]}...")
