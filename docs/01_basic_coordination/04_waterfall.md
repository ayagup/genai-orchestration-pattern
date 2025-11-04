# 04 Waterfall Pattern - Detailed Documentation

## Overview

**File**: `01_basic_coordination/04_waterfall.py`  
**Pattern Category**: 01 Basic Coordination  
**Implementation**: LangGraph/CrewAI

## Pattern Description

Pattern 1.4: Waterfall Pattern
Strictly sequential with phase gates and validation checkpoints.

---

## Code Structure

### Imports

```python
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
import os
```

**Purpose of imports**:
- `TypedDict`: For type-safe state definitions
- `StateGraph`: LangGraph's graph-based workflow orchestration
- `ChatOpenAI`: OpenAI LLM integration
- `HumanMessage`: LangChain message formatting

### State Definition

```python
class WaterfallState(TypedDict):
    """State for waterfall pattern with validation gates."""
    requirements: str
    design: str
    implementation: str
    testing: str
    deployment: str
    validation_passed: bool


def requirements_phase(state: WaterfallState) -> WaterfallState:
```

**WaterfallState**: State for waterfall pattern with validation gates.

**State Fields**:
- `requirements`: Stores requirements
- `design`: Stores design
- `implementation`: Stores implementation
- `testing`: Stores testing
- `deployment`: Stores deployment
- `validation_passed`: Stores validation passed
- `def requirements_phase(state`: Stores def requirements phase(state

---

## Functions

### `requirements_phase()`

**Line**: 22  
**Arguments**: `state`

Phase 1: Requirements gathering.

```python
def requirements_phase(state: WaterfallState) -> WaterfallState:
    """Phase 1: Requirements gathering."""
    llm = ChatOpenAI()
    prompt = "Define comprehensive requirements for a task management system"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["requirements"] = str(response.content)
    state["validation_passed"] = True  # Validation gate
    return state


def design_phase(state: WaterfallState) -> WaterfallState:
```

### `design_phase()`

**Line**: 32  
**Arguments**: `state`

Phase 2: Design based on requirements.

```python
def design_phase(state: WaterfallState) -> WaterfallState:
    """Phase 2: Design based on requirements."""
    if not state.get("validation_passed"):
        return state
    llm = ChatOpenAI()
    prompt = f"Create system design based on: {state['requirements']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["design"] = str(response.content)
    return state


def implementation_phase(state: WaterfallState) -> WaterfallState:
```

### `implementation_phase()`

**Line**: 43  
**Arguments**: `state`

Phase 3: Implementation.

```python
def implementation_phase(state: WaterfallState) -> WaterfallState:
    """Phase 3: Implementation."""
    llm = ChatOpenAI()
    prompt = f"Outline implementation steps for: {state['design']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["implementation"] = str(response.content)
    return state


def testing_phase(state: WaterfallState) -> WaterfallState:
```

### `testing_phase()`

**Line**: 52  
**Arguments**: `state`

Phase 4: Testing.

```python
def testing_phase(state: WaterfallState) -> WaterfallState:
    """Phase 4: Testing."""
    llm = ChatOpenAI()
    prompt = f"Define test plan for: {state['implementation']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["testing"] = str(response.content)
    return state


def deployment_phase(state: WaterfallState) -> WaterfallState:
```

### `deployment_phase()`

**Line**: 61  
**Arguments**: `state`

Phase 5: Deployment.

```python
def deployment_phase(state: WaterfallState) -> WaterfallState:
    """Phase 5: Deployment."""
    llm = ChatOpenAI()
    prompt = f"Create deployment strategy for tested system: {state['testing'][:100]}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["deployment"] = str(response.content)
    return state


def create_waterfall():
```

### `create_waterfall()`

**Line**: 70  
**Arguments**: ``

Create waterfall workflow.

```python
def create_waterfall():
    """Create waterfall workflow."""
    workflow = StateGraph(WaterfallState)

    workflow.add_node("requirements", requirements_phase)
    workflow.add_node("design", design_phase)
    workflow.add_node("implementation", implementation_phase)
    workflow.add_node("testing", testing_phase)
    workflow.add_node("deployment", deployment_phase)

    workflow.set_entry_point("requirements")
    workflow.add_edge("requirements", "design")
    workflow.add_edge("design", "implementation")
    workflow.add_edge("implementation", "testing")
    workflow.add_edge("testing", "deployment")
    workflow.add_edge("deployment", END)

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
from langchain_core.messages import HumanMessage
```
Imports `HumanMessage` for formatting prompts to the LLM.

**Line 8**: Import statement
```python
from langchain_openai import ChatOpenAI
```
Imports `ChatOpenAI` for LLM interactions.

**Line 9**: Import statement
```python
import os
```
Required import for the pattern implementation.

**Line 12**: Class definition
```python
class WaterfallState(TypedDict):
```
Defines the state structure using TypedDict for type safety.

**Line 13**: Module docstring
```python
    """State for waterfall pattern with validation gates."""
```
Describes the pattern and its purpose.

**Line 22**: Function `requirements_phase` definition
```python
def requirements_phase(state: WaterfallState) -> WaterfallState:
```
Defines the `requirements_phase` function that processes the workflow state.

**Line 23**: Module docstring
```python
    """Phase 1: Requirements gathering."""
```
Describes the pattern and its purpose.

**Line 32**: Function `design_phase` definition
```python
def design_phase(state: WaterfallState) -> WaterfallState:
```
Defines the `design_phase` function that processes the workflow state.

**Line 33**: Module docstring
```python
    """Phase 2: Design based on requirements."""
```
Describes the pattern and its purpose.

**Line 43**: Function `implementation_phase` definition
```python
def implementation_phase(state: WaterfallState) -> WaterfallState:
```
Defines the `implementation_phase` function that processes the workflow state.

**Line 44**: Module docstring
```python
    """Phase 3: Implementation."""
```
Describes the pattern and its purpose.

**Line 52**: Function `testing_phase` definition
```python
def testing_phase(state: WaterfallState) -> WaterfallState:
```
Defines the `testing_phase` function that processes the workflow state.

**Line 53**: Module docstring
```python
    """Phase 4: Testing."""
```
Describes the pattern and its purpose.

**Line 61**: Function `deployment_phase` definition
```python
def deployment_phase(state: WaterfallState) -> WaterfallState:
```
Defines the `deployment_phase` function that processes the workflow state.

**Line 62**: Module docstring
```python
    """Phase 5: Deployment."""
```
Describes the pattern and its purpose.

**Line 70**: Function `create_waterfall` definition
```python
def create_waterfall():
```
Defines the `create_waterfall` function that processes the workflow state.

**Line 71**: Module docstring
```python
    """Create waterfall workflow."""
```
Describes the pattern and its purpose.

---

## Usage Example

```python
if __name__ == "__main__":
    waterfall = create_waterfall()
    result = waterfall.invoke({
        "requirements": "",
        "design": "",
        "implementation": "",
        "testing": "",
        "deployment": "",
        "validation_passed": False
    })
    print(f"\n=== Waterfall Pattern ===\nDeployment Plan: {result['deployment'][:300]}...")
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
