# 04 Brainstorming Pattern - Detailed Documentation

## Overview

**File**: `05_collaborative/04_brainstorming.py`  
**Pattern Category**: 05 Collaborative  
**Implementation**: LangGraph/CrewAI

## Pattern Description

Pattern 05.04: Brainstorming
Parallel ideation by multiple agents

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
class BrainstormingState(TypedDict):
    """State for Brainstorming pattern."""
    input: str
    output: str


def agent_function(state: BrainstormingState) -> BrainstormingState:
```

**BrainstormingState**: State for Brainstorming pattern.

**State Fields**:
- `input`: Stores input
- `output`: Stores output
- `def agent_function(state`: Stores def agent function(state
- `prompt = f"Process this using Brainstorming pattern`: Stores prompt = f"Process this using Brainstorming pattern
- `def create_brainstorming()`: Stores def create brainstorming()

---

## Functions

### `agent_function()`

**Line**: 17  
**Arguments**: `state`

Brainstorming agent implementation.

```python
def agent_function(state: BrainstormingState) -> BrainstormingState:
    """Brainstorming agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using Brainstorming pattern: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_brainstorming():
```

### `create_brainstorming()`

**Line**: 26  
**Arguments**: ``

Create Brainstorming workflow.

```python
def create_brainstorming():
    """Create Brainstorming workflow."""
    workflow = StateGraph(BrainstormingState)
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
class BrainstormingState(TypedDict):
```
Defines the state structure using TypedDict for type safety.

**Line 12**: Module docstring
```python
    """State for Brainstorming pattern."""
```
Describes the pattern and its purpose.

**Line 17**: Function `agent_function` definition
```python
def agent_function(state: BrainstormingState) -> BrainstormingState:
```
Defines the `agent_function` function that processes the workflow state.

**Line 18**: Module docstring
```python
    """Brainstorming agent implementation."""
```
Describes the pattern and its purpose.

**Line 26**: Function `create_brainstorming` definition
```python
def create_brainstorming():
```
Defines the `create_brainstorming` function that processes the workflow state.

**Line 27**: Module docstring
```python
    """Create Brainstorming workflow."""
```
Describes the pattern and its purpose.

---

## Usage Example

```python
if __name__ == "__main__":
    workflow = create_brainstorming()
    result = workflow.invoke({"input": "Test Brainstorming", "output": ""})
    print(f"\n=== Brainstorming Pattern ===\nOutput: {result['output'][:200]}...")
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
