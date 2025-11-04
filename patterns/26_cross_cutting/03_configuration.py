"""
Pattern 26.03: Configuration
Dynamic configuration management
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ConfigurationState(TypedDict):
    """State for Configuration pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ConfigurationState) -> ConfigurationState:
    """Configuration agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Configuration: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Configuration", "status": "completed"}
    return state


def create_configuration():
    """Create Configuration workflow."""
    workflow = StateGraph(ConfigurationState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_configuration()
    result = workflow.invoke({"input": "Test Configuration", "output": "", "metadata": {}})
    print(f"\n=== Configuration Pattern ===\nOutput: {result['output'][:200]}...")
