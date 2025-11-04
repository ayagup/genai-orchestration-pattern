"""
Pattern 06.03: Monitor-Controller
Monitoring agent observes, controller adjusts
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class MonitorControllerState(TypedDict):
    """State for Monitor-Controller pattern."""
    input: str
    output: str


def agent_function(state: MonitorControllerState) -> MonitorControllerState:
    """Monitor-Controller agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Monitor-Controller pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_monitor_controller():
    """Create Monitor-Controller workflow."""
    workflow = StateGraph(MonitorControllerState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_monitor_controller()
    result = workflow.invoke({"input": "Test Monitor-Controller", "output": ""})
    print(f"\n=== Monitor-Controller Pattern ===\nOutput: {result['output'][:200]}...")
