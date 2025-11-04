"""
Example 1: Content Creation Pipeline
Demonstrates Sequential Chain + Feedback Loop + Validation patterns
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ContentState(TypedDict):
    """State for content creation workflow."""
    topic: str
    outline: str
    draft: str
    reviewed_draft: str
    final_content: str
    validation_passed: bool
    iteration_count: int


def create_outline(state: ContentState) -> ContentState:
    """Generate content outline."""
    llm = ChatOpenAI()
    prompt = f"Create a detailed outline for an article about: {state['topic']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["outline"] = str(response.content)
    print(f"\n✓ Outline created")
    return state


def write_draft(state: ContentState) -> ContentState:
    """Write initial draft based on outline."""
    llm = ChatOpenAI()
    prompt = f"Write a detailed article based on this outline:\n{state['outline']}"
    response = llm.invoke([HumanMessage(content=prompt)])
    state["draft"] = str(response.content)
    print(f"\n✓ Draft written")
    return state


def review_draft(state: ContentState) -> ContentState:
    """Review and provide feedback on draft."""
    llm = ChatOpenAI()
    prompt = f"""Review this article and provide specific feedback on:
    1. Clarity and coherence
    2. Completeness
    3. Accuracy
    4. Engagement
    
    Article:
    {state['draft']}
    
    Provide: rating (1-10) and specific improvements needed."""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    review_text = str(response.content)
    
    # Simple validation: check if rating is > 7
    state["validation_passed"] = "8" in review_text or "9" in review_text or "10" in review_text
    state["reviewed_draft"] = review_text
    print(f"\n✓ Review completed - Passed: {state['validation_passed']}")
    return state


def refine_content(state: ContentState) -> ContentState:
    """Refine content based on feedback."""
    if state["validation_passed"]:
        state["final_content"] = state["draft"]
        print(f"\n✓ Content approved!")
        return state
    
    state["iteration_count"] = state.get("iteration_count", 0) + 1
    
    if state["iteration_count"] >= 3:
        state["final_content"] = state["draft"]
        state["validation_passed"] = True
        print(f"\n✓ Maximum iterations reached, using current draft")
        return state
    
    llm = ChatOpenAI()
    prompt = f"""Improve this article based on the review feedback:
    
    Original Article:
    {state['draft']}
    
    Review Feedback:
    {state['reviewed_draft']}
    
    Provide an improved version addressing all concerns."""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    state["draft"] = str(response.content)
    print(f"\n✓ Content refined (iteration {state['iteration_count']})")
    return state


def should_refine(state: ContentState) -> str:
    """Decide whether to refine or finalize."""
    if state.get("validation_passed", False):
        return "finalize"
    return "refine"


def finalize_content(state: ContentState) -> ContentState:
    """Finalize content for publication."""
    state["final_content"] = state["draft"]
    print(f"\n✓ Content finalized!")
    return state


def create_content_pipeline():
    """Create content creation workflow combining multiple patterns."""
    workflow = StateGraph(ContentState)
    
    # Add nodes
    workflow.add_node("outline", create_outline)
    workflow.add_node("draft", write_draft)
    workflow.add_node("review", review_draft)
    workflow.add_node("refine", refine_content)
    workflow.add_node("finalize", finalize_content)
    
    # Sequential flow with feedback loop
    workflow.set_entry_point("outline")
    workflow.add_edge("outline", "draft")
    workflow.add_edge("draft", "review")
    
    # Conditional routing for refinement loop
    workflow.add_conditional_edges(
        "review",
        should_refine,
        {
            "refine": "refine",
            "finalize": "finalize"
        }
    )
    
    # Refinement loop back to review
    workflow.add_edge("refine", "review")
    workflow.add_edge("finalize", END)
    
    return workflow.compile()


def run_content_creation(topic: str):
    """Run the content creation pipeline."""
    print(f"\n{'='*60}")
    print(f"Content Creation Pipeline: {topic}")
    print(f"{'='*60}")
    
    workflow = create_content_pipeline()
    
    initial_state = {
        "topic": topic,
        "outline": "",
        "draft": "",
        "reviewed_draft": "",
        "final_content": "",
        "validation_passed": False,
        "iteration_count": 0
    }
    
    result = workflow.invoke(initial_state)
    
    return result


if __name__ == "__main__":
    # Example usage
    topic = "The Impact of AI on Software Development"
    result = run_content_creation(topic)
    
    print(f"\n\n{'='*60}")
    print("FINAL CONTENT")
    print(f"{'='*60}")
    print(result["final_content"][:500] + "...")
    print(f"\nIterations needed: {result['iteration_count']}")
