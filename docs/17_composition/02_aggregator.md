# 02 Aggregator Pattern - Detailed Documentation

## Overview

**File**: `17_composition/02_aggregator.py`  
**Pattern Category**: 17 Composition  
**Implementation**: LangGraph/CrewAI

## Pattern Description

Pattern 17.02: Aggregator
Combine multiple agent outputs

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
class AggregatorState(TypedDict):
    """State for Aggregator pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: AggregatorState) -> AggregatorState:
```

**AggregatorState**: State for Aggregator pattern.

**State Fields**:
- `input`: Stores input
- `output`: Stores output
- `metadata`: Stores metadata
- `def agent_function(state`: Stores def agent function(state
- `prompt = f"Process using Aggregator`: Stores prompt = f"Process using Aggregator
- `state["metadata"] = {"pattern"`: Stores state["metadata"] = {"pattern"

---

## Functions

### `agent_function()`

**Line**: 18  
**Arguments**: `state`

Aggregator agent implementation.

```python
def agent_function(state: AggregatorState) -> AggregatorState:
    """Aggregator agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Aggregator: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Aggregator", "status": "completed"}
    return state


def create_aggregator():
```

### `create_aggregator()`

**Line**: 28  
**Arguments**: ``

Create Aggregator workflow.

```python
def create_aggregator():
    """Create Aggregator workflow."""
    workflow = StateGraph(AggregatorState)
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
class AggregatorState(TypedDict):
```
Defines the state structure using TypedDict for type safety.

**Line 12**: Module docstring
```python
    """State for Aggregator pattern."""
```
Describes the pattern and its purpose.

**Line 18**: Function `agent_function` definition
```python
def agent_function(state: AggregatorState) -> AggregatorState:
```
Defines the `agent_function` function that processes the workflow state.

**Line 19**: Module docstring
```python
    """Aggregator agent implementation."""
```
Describes the pattern and its purpose.

**Line 28**: Function `create_aggregator` definition
```python
def create_aggregator():
```
Defines the `create_aggregator` function that processes the workflow state.

**Line 29**: Module docstring
```python
    """Create Aggregator workflow."""
```
Describes the pattern and its purpose.

---

## Usage Example

```python
if __name__ == "__main__":
    workflow = create_aggregator()
    result = workflow.invoke({"input": "Test Aggregator", "output": "", "metadata": {}})
    print(f"\n=== Aggregator Pattern ===\nOutput: {result['output'][:200]}...")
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
