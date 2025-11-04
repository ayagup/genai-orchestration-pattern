"""
Pattern 11.01: Message Passing
Asynchronous communication with message queues
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class MessagePassingState(TypedDict):
    """State for Message Passing pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: MessagePassingState) -> MessagePassingState:
    """Message Passing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Message Passing: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Message Passing", "status": "completed"}
    return state


def create_message_passing():
    """Create Message Passing workflow."""
    workflow = StateGraph(MessagePassingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_message_passing()
    result = workflow.invoke({"input": "Test Message Passing", "output": "", "metadata": {}})
    print(f"\n=== Message Passing Pattern ===\nOutput: {result['output'][:200]}...")
