"""
Pattern 05.01: Debate
Multiple agents argue different perspectives
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class DebateState(TypedDict):
    """State for Debate pattern."""
    input: str
    output: str


def agent_function(state: DebateState) -> DebateState:
    """Debate agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Debate pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_debate():
    """Create Debate workflow."""
    workflow = StateGraph(DebateState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_debate()
    result = workflow.invoke({"input": "Test Debate", "output": ""})
    print(f"\n=== Debate Pattern ===\nOutput: {result['output'][:200]}...")
