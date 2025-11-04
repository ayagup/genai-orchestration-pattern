# 04 Priority Queue Pattern - Detailed Documentation

## Overview

**File**: `16_resource_management/04_priority_queue.py`  
**Pattern Category**: 16 Resource Management  
**Implementation**: LangGraph/CrewAI

## Pattern Description

Pattern 16.04: Priority Queue
Task prioritization with queue management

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
class PriorityQueueState(TypedDict):
    """State for Priority Queue pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: PriorityQueueState) -> PriorityQueueState:
```

**PriorityQueueState**: State for Priority Queue pattern.

**State Fields**:
- `input`: Stores input
- `output`: Stores output
- `metadata`: Stores metadata
- `def agent_function(state`: Stores def agent function(state
- `prompt = f"Process using Priority Queue`: Stores prompt = f"Process using Priority Queue
- `state["metadata"] = {"pattern"`: Stores state["metadata"] = {"pattern"

---

## Functions

### `agent_function()`

**Line**: 18  
**Arguments**: `state`

Priority Queue agent implementation.

```python
def agent_function(state: PriorityQueueState) -> PriorityQueueState:
    """Priority Queue agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Priority Queue: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Priority Queue", "status": "completed"}
    return state


def create_priority_queue():
```

### `create_priority_queue()`

**Line**: 28  
**Arguments**: ``

Create Priority Queue workflow.

```python
def create_priority_queue():
    """Create Priority Queue workflow."""
    workflow = StateGraph(PriorityQueueState)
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
class PriorityQueueState(TypedDict):
```
Defines the state structure using TypedDict for type safety.

**Line 12**: Module docstring
```python
    """State for Priority Queue pattern."""
```
Describes the pattern and its purpose.

**Line 18**: Function `agent_function` definition
```python
def agent_function(state: PriorityQueueState) -> PriorityQueueState:
```
Defines the `agent_function` function that processes the workflow state.

**Line 19**: Module docstring
```python
    """Priority Queue agent implementation."""
```
Describes the pattern and its purpose.

**Line 28**: Function `create_priority_queue` definition
```python
def create_priority_queue():
```
Defines the `create_priority_queue` function that processes the workflow state.

**Line 29**: Module docstring
```python
    """Create Priority Queue workflow."""
```
Describes the pattern and its purpose.

---

## Usage Example

```python
if __name__ == "__main__":
    workflow = create_priority_queue()
    result = workflow.invoke({"input": "Test Priority Queue", "output": "", "metadata": {}})
    print(f"\n=== Priority Queue Pattern ===\nOutput: {result['output'][:200]}...")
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
