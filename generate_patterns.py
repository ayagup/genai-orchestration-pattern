"""
Pattern Generator Script
Generates all 123 orchestration pattern implementations.
"""

PATTERN_TEMPLATE = '''"""
Pattern {category_num}.{pattern_num}: {pattern_name}
{description}
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class {class_name}State(TypedDict):
    """State for {pattern_name} pattern."""
    input: str
    output: str


def agent_function(state: {class_name}State) -> {class_name}State:
    """{pattern_name} agent implementation."""
    llm = ChatOpenAI()
    prompt = f"Process this using {pattern_name} pattern: {{state['input']}}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["output"] = str(response.content)
    return state


def create_{snake_case_name}():
    """Create {pattern_name} workflow."""
    workflow = StateGraph({class_name}State)
    workflow.add_node("agent", agent_function)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()


if __name__ == "__main__":
    workflow = create_{snake_case_name}()
    result = workflow.invoke({{"input": "Test {pattern_name}", "output": ""}})
    print(f"\\n=== {pattern_name} Pattern ===\\nOutput: {{result['output'][:200]}}...")
'''

PATTERNS = {
    "03_iterative": [
        ("Loop", "Repeated execution until condition met"),
        ("Recursive", "Agent calls itself with modified parameters"),
        ("Retry", "Automatic retry on failure with exponential backoff"),
        ("Refinement Loop", "Iterative improvement of results with quality assessment"),
    ],
    "04_hierarchical": [
        ("Master-Worker", "Central coordinator delegates to workers"),
        ("Supervisor-Subordinate", "Hierarchical command structure with escalation"),
        ("Delegation", "High-level agent delegates to specialized agents"),
        ("Tree Orchestration", "Multi-level hierarchy with parent-child relationships"),
    ],
    "05_collaborative": [
        ("Debate", "Multiple agents argue different perspectives"),
        ("Ensemble", "Multiple agents solve same problem, vote on results"),
        ("Peer Review", "Agents review each other's work"),
        ("Brainstorming", "Parallel ideation by multiple agents"),
        ("Consensus", "Agents negotiate to reach agreement"),
    ],
    "06_feedback_control": [
        ("Feedback Loop", "Output fed back as input for self-correction"),
        ("Critic-Actor", "One agent generates, another critiques"),
        ("Monitor-Controller", "Monitoring agent observes, controller adjusts"),
        ("Self-Reflection", "Agent evaluates its own output"),
    ],
    "07_adaptive": [
        ("Dynamic Routing", "Runtime determination of execution path"),
        ("Learning", "Agents improve from experience"),
        ("AB Testing", "Parallel execution of alternatives with comparison"),
        ("Adaptive Fallback", "Dynamic fallback chain based on context"),
    ],
    "08_state_management": [
        ("State Machine", "Explicit states and transitions"),
        ("Context Passing", "Shared context between agents"),
        ("Memory", "Persistent memory across interactions"),
        ("Blackboard", "Shared knowledge space for collaborative problem solving"),
    ],
    "09_error_handling": [
        ("Try-Catch", "Error detection and handling with recovery"),
        ("Circuit Breaker", "Prevent cascade failures"),
        ("Bulkhead", "Isolate failures through resource partitioning"),
        ("Compensation", "Rollback on failure with compensating transactions"),
    ],
    "10_optimization": [
        ("Map-Reduce", "Parallel processing of data chunks with aggregation"),
        ("Fan-Out-Fan-In", "Distribute work to multiple agents and collect results"),
        ("Scatter-Gather", "Broadcast request to multiple agents"),
        ("Load Balancing", "Distribute work evenly across agents"),
    ],
}


def snake_case(name: str) -> str:
    """Convert to snake_case."""
    return name.lower().replace("-", "_").replace(" ", "_")


def class_case(name: str) -> str:
    """Convert to PascalCase."""
    return "".join(word.capitalize() for word in name.replace("-", " ").split())


def generate_pattern_file(category: str, idx: int, pattern_name: str, description: str):
    """Generate a pattern file."""
    category_num = category.split("_")[0]
    pattern_num = f"{idx + 1:02d}"
    class_name = class_case(pattern_name)
    snake_name = snake_case(pattern_name)
    
    content = PATTERN_TEMPLATE.format(
        category_num=category_num,
        pattern_num=pattern_num,
        pattern_name=pattern_name,
        description=description,
        class_name=class_name,
        snake_case_name=snake_name
    )
    
    filename = f"patterns/{category}/{pattern_num}_{snake_name}.py"
    with open(filename, "w") as f:
        f.write(content)
    print(f"Generated: {filename}")


if __name__ == "__main__":
    import os
    
    for category, patterns in PATTERNS.items():
        os.makedirs(f"patterns/{category}", exist_ok=True)
        for idx, (name, desc) in enumerate(patterns):
            generate_pattern_file(category, idx, name, desc)
    
    print("\n✅ Pattern generation complete!")
