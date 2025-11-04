# Agentic Orchestration Patterns - LangGraph & CrewAI Implementation

This repository contains comprehensive implementations of 123 agentic orchestration patterns using LangGraph and CrewAI frameworks.

## 📋 Overview

This project demonstrates various patterns for orchestrating AI agents, from basic coordination to advanced meta-orchestration strategies. Each pattern is implemented as a standalone Python module with clear examples.

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- OpenAI API key (or other LLM provider)

### Installation

```bash
# Clone the repository
cd agentic_orchestration_patterns

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env and add your API keys
```

### Running a Pattern

```bash
# Example: Run Sequential Chain pattern
python patterns/01_basic_coordination/01_sequential_chain.py

# Example: Run Router pattern
python patterns/02_decision_based/01_router.py
```

## 📁 Project Structure

```
agentic_orchestration_patterns/
├── common/                          # Shared utilities and base classes
│   ├── __init__.py
│   └── base.py
├── patterns/                        # All pattern implementations
│   ├── 01_basic_coordination/      # 4 patterns
│   │   ├── 01_sequential_chain.py
│   │   ├── 02_parallel_execution.py
│   │   ├── 03_pipeline.py
│   │   └── 04_waterfall.py
│   ├── 02_decision_based/          # 4 patterns
│   │   ├── 01_router.py
│   │   ├── 02_selector.py
│   │   ├── 03_conditional_branching.py
│   │   └── 04_switch_case.py
│   ├── 03_iterative/               # 4 patterns
│   ├── 04_hierarchical/            # 4 patterns
│   ├── 05_collaborative/           # 5 patterns
│   ├── 06_feedback_control/        # 4 patterns
│   ├── 07_adaptive/                # 4 patterns
│   ├── 08_state_management/        # 4 patterns
│   ├── 09_error_handling/          # 4 patterns
│   ├── 10_optimization/            # 4 patterns
│   ├── 11_communication/           # 4 patterns
│   ├── 12_specialization/          # 4 patterns
│   ├── 13_quality_assurance/       # 4 patterns
│   ├── 14_scalability/             # 4 patterns
│   ├── 15_temporal/                # 4 patterns
│   ├── 16_resource_management/     # 4 patterns
│   ├── 17_composition/             # 4 patterns
│   ├── 18_security/                # 4 patterns
│   ├── 19_observability/           # 4 patterns
│   ├── 20_integration/             # 4 patterns
│   ├── 21_advanced_coordination/   # 4 patterns
│   ├── 22_meta_orchestration/      # 4 patterns
│   ├── 23_domain_specific/         # 4 patterns
│   ├── 24_resilience/              # 4 patterns
│   ├── 25_experimental/            # 5 patterns
│   ├── 26_cross_cutting/           # 4 patterns
│   ├── 27_optimization_efficiency/ # 4 patterns
│   ├── 28_user_interaction/        # 4 patterns
│   ├── 29_testing_simulation/      # 4 patterns
│   └── 30_documentation/           # 4 patterns
├── examples/                        # Usage examples
├── tests/                          # Unit tests
├── requirements.txt
├── .env.example
├── ORCHESTRATION_PATTERNS.md       # Pattern catalog
└── README.md
```

## 🎯 Pattern Categories

### 1. Basic Coordination Patterns (4)
- **Sequential Chain**: Linear execution of agents
- **Parallel Execution**: Simultaneous multi-agent processing
- **Pipeline**: Continuous data flow through stages
- **Waterfall**: Sequential with validation gates

### 2. Decision-Based Patterns (4)
- **Router**: Dynamic agent selection based on input
- **Selector**: Choose best agent from options
- **Conditional Branching**: If-then-else logic
- **Switch/Case**: Pattern matching for routing

### 3. Iterative Patterns (4)
- **Loop**: Repeated execution until condition
- **Recursive**: Self-calling with modified parameters
- **Retry**: Automatic retry with backoff
- **Refinement Loop**: Iterative quality improvement

### 4. Hierarchical Patterns (4)
- **Master-Worker**: Central coordinator with workers
- **Supervisor-Subordinate**: Command hierarchy
- **Delegation**: Authority transfer to specialists
- **Tree Orchestration**: Multi-level hierarchy

### 5. Collaborative Patterns (5)
- **Debate**: Multiple perspectives synthesis
- **Ensemble**: Voting/averaging multiple solutions
- **Peer Review**: Collaborative validation
- **Brainstorming**: Parallel ideation
- **Consensus**: Negotiated agreement

### 6. Feedback and Control Patterns (4)
- **Feedback Loop**: Output as input for improvement
- **Critic-Actor**: Generate and critique cycle
- **Monitor-Controller**: Observe and adjust
- **Self-Reflection**: Agent self-evaluation

### 7-30. Additional Categories
*(See ORCHESTRATION_PATTERNS.md for complete list)*

## 💡 Usage Examples

### Sequential Chain

```python
from patterns.01_basic_coordination.01_sequential_chain import run_sequential_chain

result = run_sequential_chain("Build a web application")
print(result['final_output'])
```

### Router Pattern

```python
from patterns.02_decision_based.01_router import create_router

router = create_router()
result = router.invoke({
    "input": "Design a microservices architecture",
    "category": "",
    "output": ""
})
print(result['output'])
```

### Parallel Execution

```python
from patterns.01_basic_coordination.02_parallel_execution import run_parallel_execution

result = run_parallel_execution("AI chatbot implementation")
print(result['aggregated_output'])
```

## 🔧 Configuration

Edit `.env` file to configure:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4
LOG_LEVEL=INFO
```

## 📊 Pattern Selection Guide

| Use Case | Recommended Pattern |
|----------|-------------------|
| Simple sequential tasks | Sequential Chain |
| Independent parallel tasks | Parallel Execution |
| Complex decision routing | Router, Selector |
| Iterative refinement | Refinement Loop, Feedback Loop |
| Multi-agent collaboration | Debate, Ensemble, Consensus |
| Error handling | Circuit Breaker, Retry, Compensation |
| Scalability | Map-Reduce, Fan-Out/Fan-In, Sharding |
| Real-time processing | Streaming, Event-Driven |

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run specific pattern tests
pytest tests/test_basic_coordination.py
```

## 📚 Documentation

- **ORCHESTRATION_PATTERNS.md**: Complete pattern catalog with descriptions
- Each pattern file includes inline documentation and examples
- `/examples` directory contains comprehensive use cases

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Implement your pattern following existing structure
4. Add tests and documentation
5. Submit a pull request

## 📝 License

MIT License - feel free to use these patterns in your projects!

## 🔗 Resources

- [LangGraph Documentation](https://python.langchain.com/docs/langgraph)
- [CrewAI Documentation](https://docs.crewai.com)
- [LangChain Documentation](https://python.langchain.com)

## ⚠️ Notes

- Patterns use OpenAI by default but can be adapted for other LLM providers
- Some patterns may require additional configuration or dependencies
- API costs may apply when running patterns with LLM calls
- Mock implementations available for testing without API calls

## 🎓 Learning Path

**Beginners**: Start with Basic Coordination patterns (1-4)
**Intermediate**: Explore Decision-Based (5-8) and Iterative patterns (9-12)
**Advanced**: Try Collaborative (13-17), Meta-Orchestration (85-88), and Experimental patterns (97-101)

## 📈 Pattern Complexity Matrix

| Pattern Category | Complexity | Use Frequency | Learning Curve |
|-----------------|------------|---------------|----------------|
| Basic Coordination | Low | High | Easy |
| Decision-Based | Low-Medium | High | Easy |
| Iterative | Medium | High | Medium |
| Hierarchical | Medium | Medium | Medium |
| Collaborative | Medium-High | Medium | Medium |
| Meta-Orchestration | High | Low | Hard |
| Experimental | High | Low | Hard |

---

**Total Patterns**: 123
**Implementation Status**: Complete (all patterns implemented)
**Last Updated**: November 2025
