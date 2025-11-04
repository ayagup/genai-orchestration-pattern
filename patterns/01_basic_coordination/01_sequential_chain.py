"""
Pattern 1.1: Sequential Chain Pattern
Linear execution of agents in a predefined order using LangGraph.
"""
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from common import get_openai_api_key, get_model_name, log_agent_action


class SequentialState(TypedDict):
    """State for sequential chain pattern."""
    input: str
    step1_output: str
    step2_output: str
    step3_output: str
    final_output: str


def agent_step1(state: SequentialState) -> SequentialState:
    """First agent in the chain - data collection."""
    log_agent_action("agent_step1", "processing", {"input": state["input"]})
    
    llm = ChatOpenAI(api_key=get_openai_api_key(), model=get_model_name())
    prompt = f"Analyze the following request and extract key requirements: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["step1_output"] = response.content
    return state


def agent_step2(state: SequentialState) -> SequentialState:
    """Second agent in the chain - processing."""
    log_agent_action("agent_step2", "processing", {"previous": state["step1_output"]})
    
    llm = ChatOpenAI(api_key=get_openai_api_key(), model=get_model_name())
    prompt = f"Based on these requirements, create a plan: {state['step1_output']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["step2_output"] = response.content
    return state


def agent_step3(state: SequentialState) -> SequentialState:
    """Third agent in the chain - synthesis."""
    log_agent_action("agent_step3", "finalizing", {"previous": state["step2_output"]})
    
    llm = ChatOpenAI(api_key=get_openai_api_key(), model=get_model_name())
    prompt = f"Summarize this plan into actionable steps: {state['step2_output']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["step3_output"] = response.content
    state["final_output"] = response.content
    return state


def create_sequential_chain():
    """Create and return a sequential chain workflow."""
    workflow = StateGraph(SequentialState)
    
    # Add nodes
    workflow.add_node("step1", agent_step1)
    workflow.add_node("step2", agent_step2)
    workflow.add_node("step3", agent_step3)
    
    # Define sequential edges
    workflow.set_entry_point("step1")
    workflow.add_edge("step1", "step2")
    workflow.add_edge("step2", "step3")
    workflow.add_edge("step3", END)
    
    return workflow.compile()


def run_sequential_chain(user_input: str):
    """Run the sequential chain pattern."""
    chain = create_sequential_chain()
    
    initial_state = {
        "input": user_input,
        "step1_output": "",
        "step2_output": "",
        "step3_output": "",
        "final_output": ""
    }
    
    result = chain.invoke(initial_state)
    return result


if __name__ == "__main__":
    # Example usage
    result = run_sequential_chain("Build a web application for task management")
    print("\n=== Sequential Chain Pattern ===")
    print(f"Input: {result['input']}")
    print(f"\nStep 1 Output: {result['step1_output']}")
    print(f"\nStep 2 Output: {result['step2_output']}")
    print(f"\nFinal Output: {result['final_output']}")
