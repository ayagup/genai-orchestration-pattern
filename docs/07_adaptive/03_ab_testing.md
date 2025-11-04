# 03 Ab Testing Pattern - Detailed Documentation

## Overview

**File**: `07_adaptive/03_ab_testing.py`  
**Pattern Category**: 07 Adaptive  
**Implementation**: LangGraph/CrewAI

## Pattern Description

Pattern 07.03: AB Testing
Parallel execution of alternatives with comparison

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
class AbTestingState(TypedDict):
    """State for AB Testing pattern."""
    input: str
    output: str


def agent_function(state: AbTestingState) -> AbTestingState:
```

**AbTestingState**: State for AB Testing pattern.

**State Fields**:
- `input`: Stores input
- `output`: Stores output
- `def agent_function(state`: Stores def agent function(state
- `prompt = f"Process this using AB Testing pattern`: Stores prompt = f"Process this using AB Testing pattern
- `def create_ab_testing()`: Stores def create ab testing()

---

## Functions

### `agent_function()`

**Line**: 17  
**Arguments**: `state`

AB Testing agent implementation.

```python
def agent_function(state: AbTestingState) -> AbTestingState:
    """AB Testing agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using AB Testing pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_ab_testing():
```

### `create_ab_testing()`

**Line**: 26  
**Arguments**: ``

Create AB Testing workflow.

```python
def create_ab_testing():
    """Create AB Testing workflow."""
    workflow = StateGraph(AbTestingState)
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
class AbTestingState(TypedDict):
```
Defines the state structure using TypedDict for type safety.

**Line 12**: Module docstring
```python
    """State for AB Testing pattern."""
```
Describes the pattern and its purpose.

**Line 17**: Function `agent_function` definition
```python
def agent_function(state: AbTestingState) -> AbTestingState:
```
Defines the `agent_function` function that processes the workflow state.

**Line 18**: Module docstring
```python
    """AB Testing agent implementation."""
```
Describes the pattern and its purpose.

**Line 26**: Function `create_ab_testing` definition
```python
def create_ab_testing():
```
Defines the `create_ab_testing` function that processes the workflow state.

**Line 27**: Module docstring
```python
    """Create AB Testing workflow."""
```
Describes the pattern and its purpose.

---

## Usage Example

```python
if __name__ == "__main__":
    workflow = create_ab_testing()
    result = workflow.invoke({"input": "Test AB Testing", "output": ""})
    print(f"\n=== AB Testing Pattern ===\nOutput: {result['output'][:200]}...")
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
