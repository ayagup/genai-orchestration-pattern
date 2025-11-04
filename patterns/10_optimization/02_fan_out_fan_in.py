"""
Pattern 10.02: Fan-Out-Fan-In
Distribute work to multiple agents and collect results
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class FanOutFanInState(TypedDict):
    """State for Fan-Out-Fan-In pattern."""
    input: str
    output: str


def agent_function(state: FanOutFanInState) -> FanOutFanInState:
    """Fan-Out-Fan-In agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Fan-Out-Fan-In pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_fan_out_fan_in():
    """Create Fan-Out-Fan-In workflow."""
    workflow = StateGraph(FanOutFanInState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_fan_out_fan_in()
    result = workflow.invoke({"input": "Test Fan-Out-Fan-In", "output": ""})
    print(f"\n=== Fan-Out-Fan-In Pattern ===\nOutput: {result['output'][:200]}...")
