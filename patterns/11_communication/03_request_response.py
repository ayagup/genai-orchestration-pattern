"""
Pattern 11.03: Request-Response
Synchronous direct agent-to-agent interaction
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class RequestResponseState(TypedDict):
    """State for Request-Response pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: RequestResponseState) -> RequestResponseState:
    """Request-Response agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Request-Response: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Request-Response", "status": "completed"}
    return state


def create_request_response():
    """Create Request-Response workflow."""
    workflow = StateGraph(RequestResponseState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_request_response()
    result = workflow.invoke({"input": "Test Request-Response", "output": "", "metadata": {}})
    print(f"\n=== Request-Response Pattern ===\nOutput: {result['output'][:200]}...")
