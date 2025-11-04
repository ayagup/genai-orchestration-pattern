"""
Pattern 08.04: Blackboard
Shared knowledge space for collaborative problem solving
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class BlackboardState(TypedDict):
    """State for Blackboard pattern."""
    input: str
    output: str


def agent_function(state: BlackboardState) -> BlackboardState:
    """Blackboard agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Blackboard pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_blackboard():
    """Create Blackboard workflow."""
    workflow = StateGraph(BlackboardState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_blackboard()
    result = workflow.invoke({"input": "Test Blackboard", "output": ""})
    print(f"\n=== Blackboard Pattern ===\nOutput: {result['output'][:200]}...")
