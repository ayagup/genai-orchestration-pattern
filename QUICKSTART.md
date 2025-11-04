# 🚀 Quick Start Guide

Welcome to the Agentic Orchestration Patterns implementation! This guide will get you up and running in minutes.

## ⚡ 5-Minute Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure API Key
```bash
# Copy the environment template
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-...
```

### Step 3: Run Your First Pattern
```bash
# Try the Sequential Chain pattern
python patterns/01_basic_coordination/01_sequential_chain.py
```

## 📚 What's Included

### ✅ 123 Patterns Across 30 Categories

| # | Category | Patterns | Location |
|---|----------|----------|----------|
| 1 | Basic Coordination | 4 | `patterns/01_basic_coordination/` |
| 2 | Decision-Based | 4 | `patterns/02_decision_based/` |
| 3 | Iterative | 4 | `patterns/03_iterative/` |
| 4 | Hierarchical | 4 | `patterns/04_hierarchical/` |
| 5 | Collaborative | 5 | `patterns/05_collaborative/` |
| ... | ... | ... | ... |
| 30 | Documentation | 4 | `patterns/30_documentation/` |

**[See full pattern list in ORCHESTRATION_PATTERNS.md]**

## 🎯 Pattern Examples

### Example 1: Sequential Chain
```python
from patterns.01_basic_coordination.01_sequential_chain import run_sequential_chain

result = run_sequential_chain("Build a web application for task management")
print(result['final_output'])
```

### Example 2: Router Pattern
```python
from patterns.02_decision_based.01_router import create_router

router = create_router()
result = router.invoke({
    "input": "Design a scalable microservices architecture",
    "category": "",
    "output": ""
})
print(result['output'])
```

### Example 3: Debate Pattern (CrewAI)
```python
from patterns.05_collaborative.01_debate_crewai import run_debate

result = run_debate("Implementing AI in healthcare diagnostics")
print(result)
```

## 📖 Documentation Files

| File | Purpose |
|------|---------|
| **README.md** | Main documentation with setup and usage |
| **ORCHESTRATION_PATTERNS.md** | Complete catalog of all 123 patterns |
| **PATTERN_INDEX.md** | Quick reference guide with use cases |
| **IMPLEMENTATION_SUMMARY.md** | Technical implementation details |
| **QUICKSTART.md** | This file - getting started guide |

## 🏃 Running Patterns

### Run Any Pattern Directly
```bash
# Navigate to the project directory
cd agentic_orchestration_patterns

# Run any pattern
python patterns/<category>/<pattern_file>.py

# Examples:
python patterns/01_basic_coordination/01_sequential_chain.py
python patterns/02_decision_based/01_router.py
python patterns/05_collaborative/01_debate.py
python patterns/23_domain_specific/01_rag.py
```

### Run Complex Examples
```bash
# Content creation pipeline (Sequential + Feedback + Validation)
python examples/content_creation_pipeline.py

# Multi-agent research (Router + Parallel + Aggregator)
python examples/multi_agent_research.py
```

## 🎓 Learning Path

### 🟢 Beginner (Start Here!)
1. **Sequential Chain** - `patterns/01_basic_coordination/01_sequential_chain.py`
2. **Parallel Execution** - `patterns/01_basic_coordination/02_parallel_execution.py`
3. **Router** - `patterns/02_decision_based/01_router.py`
4. **Loop** - `patterns/03_iterative/01_loop.py`

### 🟡 Intermediate (Next Steps)
1. **Debate** - `patterns/05_collaborative/01_debate.py`
2. **Feedback Loop** - `patterns/06_feedback_control/01_feedback_loop.py`
3. **Map-Reduce** - `patterns/10_optimization/01_map_reduce.py`
4. **State Machine** - `patterns/08_state_management/01_state_machine.py`

### 🔴 Advanced (Power User)
1. **RAG** - `patterns/23_domain_specific/01_rag.py`
2. **Saga** - `patterns/21_advanced_coordination/01_saga.py`
3. **Meta-Learning** - `patterns/22_meta_orchestration/02_meta_learning.py`
4. **Swarm** - `patterns/25_experimental/01_swarm.py`

## 💡 Common Use Cases

### Use Case 1: Content Generation
**Patterns**: Sequential Chain + Feedback Loop + Validation
```bash
python examples/content_creation_pipeline.py
```

### Use Case 2: Research & Analysis
**Patterns**: Router + Parallel Execution + Aggregator
```bash
python examples/multi_agent_research.py
```

### Use Case 3: Decision Making
**Patterns**: Debate + Consensus + Ensemble
```bash
python patterns/05_collaborative/01_debate_crewai.py
```

### Use Case 4: Data Processing
**Patterns**: Pipeline + Map-Reduce + Validation
```bash
python patterns/01_basic_coordination/03_pipeline.py
python patterns/10_optimization/01_map_reduce.py
```

## 🔧 Customization

### Modify a Pattern
1. Find the pattern file: `patterns/<category>/<pattern>.py`
2. Edit the agent functions
3. Modify the workflow graph
4. Run to test: `python patterns/<category>/<pattern>.py`

### Create Your Own Pattern
1. Copy a similar pattern as template
2. Modify the state definition (TypedDict)
3. Update agent functions
4. Rebuild the workflow graph
5. Test with example data

### Combine Patterns
See `examples/` directory for examples of combining multiple patterns:
- `content_creation_pipeline.py` - Sequential + Feedback + Validation
- `multi_agent_research.py` - Router + Parallel + Aggregator

## 🐛 Troubleshooting

### Issue: "Import Error"
**Solution**: Make sure you're in the project directory
```bash
cd agentic_orchestration_patterns
python patterns/...
```

### Issue: "API Key Error"
**Solution**: Set your OpenAI API key in `.env`
```bash
# Edit .env file
OPENAI_API_KEY=sk-your-key-here
```

### Issue: "Module not found: crewai"
**Solution**: CrewAI is optional, use LangGraph versions
```bash
# Instead of:
python patterns/05_collaborative/01_debate_crewai.py

# Use:
python patterns/05_collaborative/01_debate.py
```

## 📊 Pattern Categories at a Glance

| Category | Key Patterns | Best For |
|----------|-------------|----------|
| **Basic Coordination** | Sequential, Parallel | Simple workflows |
| **Decision-Based** | Router, Selector | Routing & branching |
| **Iterative** | Loop, Retry | Repeated tasks |
| **Collaborative** | Debate, Ensemble | Multi-agent decisions |
| **Domain-Specific** | RAG, Planning | AI applications |
| **Error Handling** | Circuit Breaker, Retry | Fault tolerance |
| **Optimization** | Map-Reduce, Fan-Out | Scalable processing |

## 🎯 Next Steps

1. ✅ **Run your first pattern** (Sequential Chain recommended)
2. ✅ **Try the examples** in `examples/` directory
3. ✅ **Read the pattern catalog** (ORCHESTRATION_PATTERNS.md)
4. ✅ **Customize a pattern** for your use case
5. ✅ **Combine patterns** to build complex workflows

## 📬 Project Structure Quick Reference

```
agentic_orchestration_patterns/
├── patterns/              # All 123 pattern implementations
│   ├── 01_basic_coordination/
│   ├── 02_decision_based/
│   ├── ...
│   └── 30_documentation/
├── examples/             # Complex workflow examples
├── common/               # Shared utilities
├── README.md             # Main documentation
├── ORCHESTRATION_PATTERNS.md  # Pattern catalog
├── PATTERN_INDEX.md      # Quick reference
└── requirements.txt      # Dependencies
```

## 🚀 Ready to Start!

You're all set! Choose one of these commands to begin:

```bash
# Start simple
python patterns/01_basic_coordination/01_sequential_chain.py

# Try something collaborative
python patterns/05_collaborative/01_debate.py

# Run a complex example
python examples/content_creation_pipeline.py

# Explore a domain-specific pattern
python patterns/23_domain_specific/01_rag.py
```

---

**Need Help?**
- 📖 Read the full documentation in README.md
- 📋 Browse patterns in ORCHESTRATION_PATTERNS.md
- 🔍 Check the pattern index in PATTERN_INDEX.md
- 📊 See implementation details in IMPLEMENTATION_SUMMARY.md

**Happy Orchestrating! 🎉**
