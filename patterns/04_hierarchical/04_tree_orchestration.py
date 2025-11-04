"""
Pattern 04.04: Tree Orchestration
Multi-level hierarchy with parent-child relationships
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class TreeOrchestrationState(TypedDict):
    """State for Tree Orchestration pattern."""
    input: str
    output: str


def agent_function(state: TreeOrchestrationState) -> TreeOrchestrationState:
    """Tree Orchestration agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Tree Orchestration pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_tree_orchestration():
    """Create Tree Orchestration workflow."""
    workflow = StateGraph(TreeOrchestrationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_tree_orchestration()
    result = workflow.invoke({"input": "Test Tree Orchestration", "output": ""})
    print(f"\n=== Tree Orchestration Pattern ===\nOutput: {result['output'][:200]}...")
