# 03 Reinforcement Learning Pattern - Detailed Documentation

## Overview

**File**: `25_experimental/03_reinforcement_learning.py`  
**Pattern Category**: 25 Experimental  
**Implementation**: LangGraph/CrewAI

## Pattern Description

Pattern 25.03: Reinforcement Learning
Learn from rewards and policy optimization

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
class ReinforcementLearningState(TypedDict):
    """State for Reinforcement Learning pattern."""
    input: str
    output: str
    metadata: dict


def agent_function(state: ReinforcementLearningState) -> ReinforcementLearningState:
```

**ReinforcementLearningState**: State for Reinforcement Learning pattern.

**State Fields**:
- `input`: Stores input
- `output`: Stores output
- `metadata`: Stores metadata
- `def agent_function(state`: Stores def agent function(state
- `prompt = f"Process using Reinforcement Learning`: Stores prompt = f"Process using Reinforcement Learning
- `state["metadata"] = {"pattern"`: Stores state["metadata"] = {"pattern"

---

## Functions

### `agent_function()`

**Line**: 18  
**Arguments**: `state`

Reinforcement Learning agent implementation.

```python
def agent_function(state: ReinforcementLearningState) -> ReinforcementLearningState:
    """Reinforcement Learning agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process using Reinforcement Learning: {state['input']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    state["metadata"] = {"pattern": "Reinforcement Learning", "status": "completed"}
    return state


def create_reinforcement_learning():
```

### `create_reinforcement_learning()`

**Line**: 28  
**Arguments**: ``

Create Reinforcement Learning workflow.

```python
def create_reinforcement_learning():
    """Create Reinforcement Learning workflow."""
    workflow = StateGraph(ReinforcementLearningState)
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
class ReinforcementLearningState(TypedDict):
```
Defines the state structure using TypedDict for type safety.

**Line 12**: Module docstring
```python
    """State for Reinforcement Learning pattern."""
```
Describes the pattern and its purpose.

**Line 18**: Function `agent_function` definition
```python
def agent_function(state: ReinforcementLearningState) -> ReinforcementLearningState:
```
Defines the `agent_function` function that processes the workflow state.

**Line 19**: Module docstring
```python
    """Reinforcement Learning agent implementation."""
```
Describes the pattern and its purpose.

**Line 28**: Function `create_reinforcement_learning` definition
```python
def create_reinforcement_learning():
```
Defines the `create_reinforcement_learning` function that processes the workflow state.

**Line 29**: Module docstring
```python
    """Create Reinforcement Learning workflow."""
```
Describes the pattern and its purpose.

---

## Usage Example

```python
if __name__ == "__main__":
    workflow = create_reinforcement_learning()
    result = workflow.invoke({"input": "Test Reinforcement Learning", "output": "", "metadata": {}})
    print(f"\n=== Reinforcement Learning Pattern ===\nOutput: {result['output'][:200]}...")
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
