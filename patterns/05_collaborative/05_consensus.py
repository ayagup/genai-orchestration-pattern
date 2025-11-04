"""
Pattern 05.05: Consensus
Agents negotiate to reach agreement
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ConsensusState(TypedDict):
    """State for Consensus pattern."""
    input: str
    output: str


def agent_function(state: ConsensusState) -> ConsensusState:
    """Consensus agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Consensus pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_consensus():
    """Create Consensus workflow."""
    workflow = StateGraph(ConsensusState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_consensus()
    result = workflow.invoke({"input": "Test Consensus", "output": ""})
    print(f"\n=== Consensus Pattern ===\nOutput: {result['output'][:200]}...")
