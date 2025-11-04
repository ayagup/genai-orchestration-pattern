"""
Pattern 12.01: Expert
Route to specialized domain experts
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ExpertState(TypedDict):
    """State for Expert pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ExpertState) -> ExpertState:
    """Expert agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Expert: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Expert", "status": "completed"}
    return state


def create_expert():
    """Create Expert workflow."""
    workflow = StateGraph(ExpertState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_expert()
    result = workflow.invoke({"input": "Test Expert", "output": "", "metadata": {}})
    print(f"\n=== Expert Pattern ===\nOutput: {result['output'][:200]}...")
