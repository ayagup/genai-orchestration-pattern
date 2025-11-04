"""
Pattern 23.02: Tool-Use
Agents use external tools and APIs
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ToolUseState(TypedDict):
    """State for Tool-Use pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ToolUseState) -> ToolUseState:
    """Tool-Use agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Tool-Use: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Tool-Use", "status": "completed"}
    return state


def create_tool_use():
    """Create Tool-Use workflow."""
    workflow = StateGraph(ToolUseState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_tool_use()
    result = workflow.invoke({"input": "Test Tool-Use", "output": "", "metadata": {}})
    print(f"\n=== Tool-Use Pattern ===\nOutput: {result['output'][:200]}...")
