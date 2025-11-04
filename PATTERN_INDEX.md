"""
Pattern Index and Quick Reference Guide
========================================

This file provides a quick reference to all 123 implemented orchestration patterns.

## Pattern Categories Overview

### Category 1: Basic Coordination (4 patterns)
Location: patterns/01_basic_coordination/

01. Sequential Chain (01_sequential_chain.py)
    - Linear execution in predefined order
    - Use case: Step-by-step workflows
    
02. Parallel Execution (02_parallel_execution.py)
    - Simultaneous execution, aggregated results
    - Use case: Independent parallel tasks
    
03. Pipeline (03_pipeline.py)
    - Continuous data flow through stages
    - Use case: Stream processing
    
04. Waterfall (04_waterfall.py)
    - Sequential with validation gates
    - Use case: Traditional project management


### Category 2: Decision-Based (4 patterns)
Location: patterns/02_decision_based/

01. Router (01_router.py)
    - Dynamic agent selection
    - Use case: Request routing
    
02. Selector (02_selector.py)
    - Best agent selection
    - Use case: Capability-based routing
    
03. Conditional Branching (03_conditional_branching.py)
    - If-then-else logic
    - Use case: Decision trees
    
04. Switch/Case (04_switch_case.py)
    - Pattern matching
    - Use case: Multiple discrete paths


### Category 3: Iterative (4 patterns)
Location: patterns/03_iterative/

01. Loop (01_loop.py)
    - Repeated execution
    - Use case: Batch processing
    
02. Recursive (02_recursive.py)
    - Self-calling with modified params
    - Use case: Hierarchical data processing
    
03. Retry (03_retry.py)
    - Automatic retry with backoff
    - Use case: Fault tolerance
    
04. Refinement Loop (04_refinement_loop.py)
    - Iterative improvement
    - Use case: Quality optimization


### Category 4: Hierarchical (4 patterns)
Location: patterns/04_hierarchical/

01. Master-Worker (01_master_worker.py)
    - Central coordinator with workers
    - Use case: Distributed processing
    
02. Supervisor-Subordinate (02_supervisor_subordinate.py)
    - Command hierarchy
    - Use case: Organizational workflows
    
03. Delegation (03_delegation.py)
    - Task delegation to specialists
    - Use case: Complex multi-step processes
    
04. Tree Orchestration (04_tree_orchestration.py)
    - Multi-level hierarchy
    - Use case: Enterprise workflows


### Category 5: Collaborative (5 patterns)
Location: patterns/05_collaborative/

01. Debate (01_debate.py, 01_debate_crewai.py)
    - Multiple perspectives synthesis
    - Use case: Decision making
    
02. Ensemble (02_ensemble.py)
    - Voting/averaging results
    - Use case: ML model ensembles
    
03. Peer Review (03_peer_review.py)
    - Collaborative validation
    - Use case: Code review, quality assurance
    
04. Brainstorming (04_brainstorming.py)
    - Parallel ideation
    - Use case: Creative problem solving
    
05. Consensus (05_consensus.py)
    - Negotiated agreement
    - Use case: Group decision making


### Category 6-10: Feedback, Adaptive, State, Errors, Optimization
(See full documentation for categories 6-10)


### Category 11-20: Communication, Specialization, QA, Scalability, Temporal, etc.
(See full documentation for categories 11-20)


### Category 21-30: Advanced Coordination through Documentation
(See full documentation for categories 21-30)


## Quick Selection Guide

### By Complexity Level

**Beginner-Friendly:**
- Sequential Chain
- Parallel Execution  
- Router
- Retry

**Intermediate:**
- Pipeline
- Selector
- Feedback Loop
- State Machine
- Map-Reduce

**Advanced:**
- Saga
- CQRS
- Meta-Learning
- Swarm
- Quantum-Inspired


### By Use Case

**Data Processing:**
- Pipeline, Map-Reduce, Fan-Out/Fan-In, Streaming

**Decision Making:**
- Router, Selector, Debate, Ensemble, Consensus

**Error Handling:**
- Retry, Circuit Breaker, Bulkhead, Compensation

**Scalability:**
- Horizontal Scaling, Sharding, Load Balancing, Elastic

**AI/ML Specific:**
- RAG, Tool-Use, Planning, Reasoning, Reinforcement Learning

**Real-time Systems:**
- Event-Driven, Streaming, Publish-Subscribe

**Enterprise:**
- Saga, CQRS, Authentication, Authorization, Audit


## Running Patterns

### Basic Usage:
```python
# Import and run a pattern
from patterns.01_basic_coordination.01_sequential_chain import run_sequential_chain

result = run_sequential_chain("Your input here")
print(result)
```

### With Configuration:
```python
import os
os.environ["OPENAI_API_KEY"] = "your-key"

from patterns.02_decision_based.01_router import create_router

router = create_router()
result = router.invoke({
    "input": "Your query",
    "category": "",
    "output": ""
})
```

### CrewAI Patterns:
```python
from patterns.05_collaborative.01_debate_crewai import run_debate

result = run_debate("Your topic")
print(result)
```


## Pattern Combinations

### Common Combinations:

1. **Router + Retry + Circuit Breaker**
   - Resilient routing with fault tolerance
   
2. **Pipeline + Validation + Logging**
   - Reliable data processing with observability
   
3. **Fan-Out/Fan-In + Load Balancing + Health Check**
   - Scalable parallel processing
   
4. **RAG + Planning + Tool-Use**
   - Advanced AI agent capabilities
   
5. **Saga + Compensation + Event Sourcing**
   - Distributed transaction management


## Testing Patterns

Most patterns include a `__main__` block for testing:

```bash
python patterns/01_basic_coordination/01_sequential_chain.py
```


## Performance Considerations

**Fast Patterns** (<1s typical):
- Sequential Chain, Router, Selector

**Medium Patterns** (1-5s):
- Parallel Execution, Pipeline, Debate

**Slow Patterns** (>5s):
- Swarm, Genetic Algorithm, Meta-Learning


## Resource Requirements

**Low Memory** (<100MB):
- Most basic patterns

**Medium Memory** (100-500MB):
- Parallel patterns, caching patterns

**High Memory** (>500MB):
- RAG with large vector stores, Swarm patterns


## File Structure

Each pattern includes:
- Pattern implementation
- State type definitions
- Agent/node functions
- Workflow creation
- Example usage in __main__


## Next Steps

1. Start with basic patterns (Category 1-2)
2. Experiment with decision and iterative patterns (Category 2-3)
3. Explore collaborative patterns (Category 5)
4. Try domain-specific patterns like RAG (Category 23)
5. Combine patterns for complex workflows


## Support

For issues or questions:
- Check ORCHESTRATION_PATTERNS.md for pattern details
- Review README.md for setup instructions
- Examine pattern source code for implementation details
