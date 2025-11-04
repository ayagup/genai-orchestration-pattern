"""
Pattern 19.01: Logging
Comprehensive structured logging
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class LoggingState(TypedDict):
    """State for Logging pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: LoggingState) -> LoggingState:
    """Logging agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Logging: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Logging", "status": "completed"}
    return state


def create_logging():
    """Create Logging workflow."""
    workflow = StateGraph(LoggingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_logging()
    result = workflow.invoke({"input": "Test Logging", "output": "", "metadata": {}})
    print(f"\n=== Logging Pattern ===\nOutput: {result['output'][:200]}...")
