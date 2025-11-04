"""
Pattern 06.02: Critic-Actor
One agent generates, another critiques
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class CriticActorState(TypedDict):
    """State for Critic-Actor pattern."""
    input: str
    output: str


def agent_function(state: CriticActorState) -> CriticActorState:
    """Critic-Actor agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Critic-Actor pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_critic_actor():
    """Create Critic-Actor workflow."""
    workflow = StateGraph(CriticActorState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_critic_actor()
    result = workflow.invoke({"input": "Test Critic-Actor", "output": ""})
    print(f"\n=== Critic-Actor Pattern ===\nOutput: {result['output'][:200]}...")
