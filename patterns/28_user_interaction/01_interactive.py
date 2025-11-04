"""
Pattern 28.01: Interactive
User in the loop with interactive refinement
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class InteractiveState(TypedDict):
    """State for Interactive pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: InteractiveState) -> InteractiveState:
    """Interactive agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Interactive: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Interactive", "status": "completed"}
    return state


def create_interactive():
    """Create Interactive workflow."""
    workflow = StateGraph(InteractiveState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_interactive()
    result = workflow.invoke({"input": "Test Interactive", "output": "", "metadata": {}})
    print(f"\n=== Interactive Pattern ===\nOutput: {result['output'][:200]}...")
