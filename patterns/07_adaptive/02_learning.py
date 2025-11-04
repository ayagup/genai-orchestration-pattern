"""
Pattern 07.02: Learning
Agents improve from experience
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class LearningState(TypedDict):
    """State for Learning pattern."""
    input: str
    output: str


def agent_function(state: LearningState) -> LearningState:
    """Learning agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Learning pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_learning():
    """Create Learning workflow."""
    workflow = StateGraph(LearningState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_learning()
    result = workflow.invoke({"input": "Test Learning", "output": ""})
    print(f"\n=== Learning Pattern ===\nOutput: {result['output'][:200]}...")
