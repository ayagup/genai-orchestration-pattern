"""
Pattern 17.01: Composite Agent
Agents composed of sub-agents
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class CompositeAgentState(TypedDict):
    """State for Composite Agent pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: CompositeAgentState) -> CompositeAgentState:
    """Composite Agent agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Composite Agent: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Composite Agent", "status": "completed"}
    return state


def create_composite_agent():
    """Create Composite Agent workflow."""
    workflow = StateGraph(CompositeAgentState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_composite_agent()
    result = workflow.invoke({"input": "Test Composite Agent", "output": "", "metadata": {}})
    print(f"\n=== Composite Agent Pattern ===\nOutput: {result['output'][:200]}...")
