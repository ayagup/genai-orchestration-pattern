"""
Pattern 11.02: Publish-Subscribe
Publishers emit events, subscribers receive
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class PublishSubscribeState(TypedDict):
    """State for Publish-Subscribe pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: PublishSubscribeState) -> PublishSubscribeState:
    """Publish-Subscribe agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Publish-Subscribe: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Publish-Subscribe", "status": "completed"}
    return state


def create_publish_subscribe():
    """Create Publish-Subscribe workflow."""
    workflow = StateGraph(PublishSubscribeState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_publish_subscribe()
    result = workflow.invoke({"input": "Test Publish-Subscribe", "output": "", "metadata": {}})
    print(f"\n=== Publish-Subscribe Pattern ===\nOutput: {result['output'][:200]}...")
