"""
Pattern 27.02: Lazy Evaluation
Deferred execution and on-demand processing
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class LazyEvaluationState(TypedDict):
    """State for Lazy Evaluation pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: LazyEvaluationState) -> LazyEvaluationState:
    """Lazy Evaluation agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Lazy Evaluation: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Lazy Evaluation", "status": "completed"}
    return state


def create_lazy_evaluation():
    """Create Lazy Evaluation workflow."""
    workflow = StateGraph(LazyEvaluationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_lazy_evaluation()
    result = workflow.invoke({"input": "Test Lazy Evaluation", "output": "", "metadata": {}})
    print(f"\n=== Lazy Evaluation Pattern ===\nOutput: {result['output'][:200]}...")
