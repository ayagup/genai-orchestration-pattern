# 01 Rag Crewai Pattern - Detailed Documentation

## Overview

**File**: `23_domain_specific/01_rag_crewai.py`  
**Pattern Category**: 23 Domain Specific  
**Implementation**: LangGraph/CrewAI

## Pattern Description

Pattern 23.1: RAG Pattern - Retrieval-Augmented Generation (CrewAI Implementation)
Retrieve relevant information and generate using retrieved context.

---

## Code Structure

### Imports

```python
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from langchain.tools import Tool
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
```

**Purpose of imports**:
- `ChatOpenAI`: OpenAI LLM integration
- `crewai`: Multi-agent collaboration framework

### State Definition

---

## Functions

### `create_rag_crew()`

**Line**: 14  
**Arguments**: `query, knowledge_base_path`

Create a RAG crew with retrieval and generation agents.

```python
def create_rag_crew(query: str, knowledge_base_path: str = None):
    """Create a RAG crew with retrieval and generation agents."""

    llm = ChatOpenAI(model="gpt-4")

    # Retrieval Agent
    retriever = Agent(
        role="Information Retriever",
        goal="Find and retrieve the most relevant information from the knowledge base",
        backstory="""You are an expert at finding relevant information.
        You understand context and can identify the most pertinent documents.""",
        verbose=True,
        llm=llm
    )

    # Analysis Agent
    analyzer = Agent(
        role="Information Analyzer",
        goal="Analyze retrieved information and extract key insights",
        backstory="""You are skilled at analyzing information and identifying patterns.
        You can distill complex information into clear insights.""",
        verbose=True,
        llm=llm
    )

    # Generation Agent
    generator = Agent(
        role="Content Generator",
        goal="Generate comprehensive responses based on analyzed information",
        backstory="""You are an expert at synthesizing information into clear,
```

### `run_rag()`

**Line**: 84  
**Arguments**: `query`

Run the RAG pattern.

```python
def run_rag(query: str):
    """Run the RAG pattern."""
    print(f"\n{'='*60}")
    print(f"RAG Pattern: {query}")
    print(f"{'='*60}\n")

    crew = create_rag_crew(query)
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
from langchain.tools import Tool
```
Required import for the pattern implementation.

**Line 8**: Import statement
```python
from langchain_community.vectorstores import FAISS
```
Required import for the pattern implementation.

**Line 9**: Import statement
```python
from langchain_openai import OpenAIEmbeddings
```
Required import for the pattern implementation.

**Line 10**: Import statement
```python
from langchain_community.document_loaders import TextLoader
```
Required import for the pattern implementation.

**Line 11**: Import statement
```python
from langchain.text_splitter import CharacterTextSplitter
```
Required import for the pattern implementation.

**Line 14**: Function `create_rag_crew` definition
```python
def create_rag_crew(query: str, knowledge_base_path: str = None):
```
Defines the `create_rag_crew` function that processes the workflow state.

**Line 15**: Module docstring
```python
    """Create a RAG crew with retrieval and generation agents."""
```
Describes the pattern and its purpose.

**Line 84**: Function `run_rag` definition
```python
def run_rag(query: str):
```
Defines the `run_rag` function that processes the workflow state.

**Line 85**: Module docstring
```python
    """Run the RAG pattern."""
```
Describes the pattern and its purpose.

---

## Usage Example

```python
if __name__ == "__main__":
    # Example usage
    query = "What are the best practices for implementing microservices architecture?"
    result = run_rag(query)
    
    print(f"\n\n{'='*60}")
    print("GENERATED RESPONSE")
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
