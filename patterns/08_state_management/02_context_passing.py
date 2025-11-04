"""
Pattern 08.02: Context Passing
Shared context between agents
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ContextPassingState(TypedDict):
    """State for Context Passing pattern."""
    input: str
    output: str


def agent_function(state: ContextPassingState) -> ContextPassingState:
    """Context Passing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Context Passing pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_context_passing():
    """Create Context Passing workflow."""
    workflow = StateGraph(ContextPassingState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_context_passing()
    result = workflow.invoke({"input": "Test Context Passing", "output": ""})
    print(f"\n=== Context Passing Pattern ===\nOutput: {result['output'][:200]}...")
