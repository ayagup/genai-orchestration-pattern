# 02 Fan Out Fan In Pattern - Detailed Documentation

## Overview

**File**: `10_optimization/02_fan_out_fan_in.py`  
**Pattern Category**: 10 Optimization  
**Implementation**: LangGraph/CrewAI

## Pattern Description

Pattern 10.02: Fan-Out-Fan-In
Distribute work to multiple agents and collect results

---

## Code Structure

### Imports

```python
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
```

**Purpose of imports**:
- `TypedDict`: For type-safe state definitions
- `StateGraph`: LangGraph's graph-based workflow orchestration
- `ChatOpenAI`: OpenAI LLM integration
- `HumanMessage`: LangChain message formatting

### State Definition

```python
class FanOutFanInState(TypedDict):
    """State for Fan-Out-Fan-In pattern."""
    input: str
    output: str


def agent_function(state: FanOutFanInState) -> FanOutFanInState:
```

**FanOutFanInState**: State for Fan-Out-Fan-In pattern.

**State Fields**:
- `input`: Stores input
- `output`: Stores output
- `def agent_function(state`: Stores def agent function(state
- `prompt = f"Process this using Fan-Out-Fan-In pattern`: Stores prompt = f"Process this using Fan-Out-Fan-In pattern
- `def create_fan_out_fan_in()`: Stores def create fan out fan in()

---

## Functions

### `agent_function()`

**Line**: 17  
**Arguments**: `state`

Fan-Out-Fan-In agent implementation.

```python
def agent_function(state: FanOutFanInState) -> FanOutFanInState:
    """Fan-Out-Fan-In agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Fan-Out-Fan-In pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_fan_out_fan_in():
```

### `create_fan_out_fan_in()`

**Line**: 26  
**Arguments**: ``

Create Fan-Out-Fan-In workflow.

```python
def create_fan_out_fan_in():
    """Create Fan-Out-Fan-In workflow."""
    workflow = StateGraph(FanOutFanInState)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
```

---

## Line-by-Line Explanation

**Line 5**: Import statement
```python
from typing import TypedDict
```
Imports `TypedDict` for creating type-safe state dictionaries.

**Line 6**: Import statement
```python
from langgraph.graph import StateGraph, END
```
Imports `StateGraph` - the core LangGraph class for building workflows.

**Line 7**: Import statement
```python
from langchain_openai import ChatOpenAI
```
Imports `ChatOpenAI` for LLM interactions.

**Line 8**: Import statement
```python
from langchain_core.messages import HumanMessage
```
Imports `HumanMessage` for formatting prompts to the LLM.

**Line 11**: Class definition
```python
class FanOutFanInState(TypedDict):
```
Defines the state structure using TypedDict for type safety.

**Line 12**: Module docstring
```python
    """State for Fan-Out-Fan-In pattern."""
```
Describes the pattern and its purpose.

**Line 17**: Function `agent_function` definition
```python
def agent_function(state: FanOutFanInState) -> FanOutFanInState:
```
Defines the `agent_function` function that processes the workflow state.

**Line 18**: Module docstring
```python
    """Fan-Out-Fan-In agent implementation."""
```
Describes the pattern and its purpose.

**Line 26**: Function `create_fan_out_fan_in` definition
```python
def create_fan_out_fan_in():
```
Defines the `create_fan_out_fan_in` function that processes the workflow state.

**Line 27**: Module docstring
```python
    """Create Fan-Out-Fan-In workflow."""
```
Describes the pattern and its purpose.

---

## Usage Example

```python
if __name__ == "__main__":
    workflow = create_fan_out_fan_in()
    result = workflow.invoke({"input": "Test Fan-Out-Fan-In", "output": ""})
    print(f"\n=== Fan-Out-Fan-In Pattern ===\nOutput: {result['output'][:200]}...")
```

---

## Key Concepts

1. **State Management**: Uses TypedDict to maintain workflow state
2. **Graph-Based Flow**: LangGraph orchestrates execution flow
3. **Agent Functions**: Each node processes and updates state
4. **LLM Integration**: Uses ChatOpenAI for intelligent processing

## Pattern Benefits

- ✅ Type-safe state management
- ✅ Clear workflow visualization
- ✅ Modular and reusable components
- ✅ Easy to test and debug
- ✅ Scalable architecture

## Related Patterns

- See other patterns in the same category
- Explore combination possibilities
- Check the main documentation for pattern relationships
