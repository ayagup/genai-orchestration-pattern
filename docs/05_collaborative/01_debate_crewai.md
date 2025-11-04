# 01 Debate Crewai Pattern - Detailed Documentation

## Overview

**File**: `05_collaborative/01_debate_crewai.py`  
**Pattern Category**: 05 Collaborative  
**Implementation**: LangGraph/CrewAI

## Pattern Description

Pattern 5.1: Debate Pattern (CrewAI Implementation)
Multiple agents argue different perspectives and synthesize views.

---

## Code Structure

### Imports

```python
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
import os
```

**Purpose of imports**:
- `ChatOpenAI`: OpenAI LLM integration
- `crewai`: Multi-agent collaboration framework

### State Definition

---

## Functions

### `create_debate_crew()`

**Line**: 10  
**Arguments**: `topic`

Create a debate crew with multiple perspectives.

```python
def create_debate_crew(topic: str):
    """Create a debate crew with multiple perspectives."""

    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4")

    # Create agents with different perspectives
    optimist = Agent(
        role="Optimistic Analyst",
        goal=f"Argue the positive aspects and opportunities of {topic}",
        backstory="You are an optimistic analyst who always sees the bright side and potential benefits.",
        verbose=True,
        llm=llm
    )

    pessimist = Agent(
        role="Critical Analyst",
        goal=f"Identify risks, challenges, and potential problems with {topic}",
        backstory="You are a critical thinker who identifies risks and challenges to ensure thorough analysis.",
        verbose=True,
        llm=llm
    )

    realist = Agent(
        role="Pragmatic Analyst",
        goal=f"Provide a balanced, practical perspective on {topic}",
        backstory="You are a pragmatic analyst who balances optimism with realism and provides actionable insights.",
        verbose=True,
        llm=llm
    )
```

### `run_debate()`

**Line**: 87  
**Arguments**: `topic`

Run the debate pattern.

```python
def run_debate(topic: str):
    """Run the debate pattern."""
    print(f"\n{'='*60}")
    print(f"Debate Pattern: {topic}")
    print(f"{'='*60}\n")

    crew = create_debate_crew(topic)
    result = crew.kickoff()

    return result


if __name__ == "__main__":
```

---

## Line-by-Line Explanation

**Line 5**: Import statement
```python
from crewai import Agent, Task, Crew, Process
```
Required import for the pattern implementation.

**Line 6**: Import statement
```python
from langchain_openai import ChatOpenAI
```
Imports `ChatOpenAI` for LLM interactions.

**Line 7**: Import statement
```python
import os
```
Required import for the pattern implementation.

**Line 10**: Function `create_debate_crew` definition
```python
def create_debate_crew(topic: str):
```
Defines the `create_debate_crew` function that processes the workflow state.

**Line 11**: Module docstring
```python
    """Create a debate crew with multiple perspectives."""
```
Describes the pattern and its purpose.

**Line 87**: Function `run_debate` definition
```python
def run_debate(topic: str):
```
Defines the `run_debate` function that processes the workflow state.

**Line 88**: Module docstring
```python
    """Run the debate pattern."""
```
Describes the pattern and its purpose.

---

## Usage Example

```python
if __name__ == "__main__":
    # Example usage
    topic = "Implementing AI in healthcare diagnostics"
    result = run_debate(topic)
    
    print(f"\n\n{'='*60}")
    print("FINAL SYNTHESIS")
    print(f"{'='*60}")
    print(result)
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
