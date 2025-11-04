"""
Pattern 05.04: Brainstorming
Parallel ideation by multiple agents
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class BrainstormingState(TypedDict):
    """State for Brainstorming pattern."""
    input: str
    output: str


def agent_function(state: BrainstormingState) -> BrainstormingState:
    """Brainstorming agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Brainstorming pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_brainstorming():
    """Create Brainstorming workflow."""
    workflow = StateGraph(BrainstormingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_brainstorming()
    result = workflow.invoke({"input": "Test Brainstorming", "output": ""})
    print(f"\n=== Brainstorming Pattern ===\nOutput: {result['output'][:200]}...")
