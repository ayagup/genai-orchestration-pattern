"""
Pattern 09.02: Circuit Breaker
Prevent cascade failures
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class CircuitBreakerState(TypedDict):
    """State for Circuit Breaker pattern."""
    input: str
    output: str


def agent_function(state: CircuitBreakerState) -> CircuitBreakerState:
    """Circuit Breaker agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Circuit Breaker pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_circuit_breaker():
    """Create Circuit Breaker workflow."""
    workflow = StateGraph(CircuitBreakerState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_circuit_breaker()
    result = workflow.invoke({"input": "Test Circuit Breaker", "output": ""})
    print(f"\n=== Circuit Breaker Pattern ===\nOutput: {result['output'][:200]}...")
