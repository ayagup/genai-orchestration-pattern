"""
Pattern 22.03: Pattern Selection
Choose orchestration pattern dynamically
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class PatternSelectionState(TypedDict):
    """State for Pattern Selection pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: PatternSelectionState) -> PatternSelectionState:
    """Pattern Selection agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Pattern Selection: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Pattern Selection", "status": "completed"}
    return state


def create_pattern_selection():
    """Create Pattern Selection workflow."""
    workflow = StateGraph(PatternSelectionState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_pattern_selection()
    result = workflow.invoke({"input": "Test Pattern Selection", "output": "", "metadata": {}})
    print(f"\n=== Pattern Selection Pattern ===\nOutput: {result['output'][:200]}...")
