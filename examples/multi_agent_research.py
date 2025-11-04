"""
Example 2: Multi-Agent Research System
Demonstrates Router + Parallel Execution + Aggregator + RAG patterns
"""
from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


class ResearchState(TypedDict):
    """State for research workflow."""
    query: str
    research_type: str
    technical_research: str
    academic_research: str
    industry_research: str
    aggregated_findings: str
    final_report: str


def classify_research_query(state: ResearchState) -> ResearchState:
    """Classify the type of research needed."""
    llm = ChatOpenAI()
    prompt = f"""Classify this research query into one or more categories:
    - technical (technical implementation, code, architecture)
    - academic (research papers, theories, academic perspectives)
    - industry (market trends, business applications, case studies)
    
    Query: {state['query']}
    
    Respond with comma-separated categories."""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    state["research_type"] = str(response.content).lower()
    print(f"\n✓ Research classified as: {state['research_type']}")
    return state


def technical_researcher(state: ResearchState) -> ResearchState:
    """Conduct technical research."""
    if "technical" not in state["research_type"]:
        state["technical_research"] = "Not applicable"
        return state
    
    llm = ChatOpenAI()
    prompt = f"""Conduct technical research on: {state['query']}
    
    Focus on:
    - Technical implementations
    - Architecture patterns
    - Code examples and best practices
    - Tools and frameworks
    
    Provide detailed technical findings."""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    state["technical_research"] = str(response.content)
    print(f"\n✓ Technical research completed")
    return state


def academic_researcher(state: ResearchState) -> ResearchState:
    """Conduct academic research."""
    if "academic" not in state["research_type"]:
        state["academic_research"] = "Not applicable"
        return state
    
    llm = ChatOpenAI()
    prompt = f"""Conduct academic research on: {state['query']}
    
    Focus on:
    - Theoretical foundations
    - Research papers and studies
    - Academic perspectives
    - Scholarly analysis
    
    Provide detailed academic findings."""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    state["academic_research"] = str(response.content)
    print(f"\n✓ Academic research completed")
    return state


def industry_researcher(state: ResearchState) -> ResearchState:
    """Conduct industry research."""
    if "industry" not in state["research_type"]:
        state["industry_research"] = "Not applicable"
        return state
    
    llm = ChatOpenAI()
    prompt = f"""Conduct industry research on: {state['query']}
    
    Focus on:
    - Market trends and adoption
    - Business applications
    - Case studies and success stories
    - Industry perspectives
    
    Provide detailed industry findings."""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    state["industry_research"] = str(response.content)
    print(f"\n✓ Industry research completed")
    return state


def aggregate_research(state: ResearchState) -> ResearchState:
    """Aggregate findings from all researchers."""
    llm = ChatOpenAI()
    
    findings = []
    if state["technical_research"] != "Not applicable":
        findings.append(f"Technical:\n{state['technical_research']}")
    if state["academic_research"] != "Not applicable":
        findings.append(f"Academic:\n{state['academic_research']}")
    if state["industry_research"] != "Not applicable":
        findings.append(f"Industry:\n{state['industry_research']}")
    
    combined = "\n\n".join(findings)
    
    prompt = f"""Synthesize these research findings into key insights:
    
    {combined}
    
    Provide:
    1. Key findings across all sources
    2. Common themes
    3. Important insights
    4. Conflicting perspectives (if any)"""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    state["aggregated_findings"] = str(response.content)
    print(f"\n✓ Research aggregated")
    return state


def generate_final_report(state: ResearchState) -> ResearchState:
    """Generate comprehensive final report."""
    llm = ChatOpenAI()
    prompt = f"""Create a comprehensive research report for the query: {state['query']}
    
    Based on these synthesized findings:
    {state['aggregated_findings']}
    
    Structure the report with:
    1. Executive Summary
    2. Key Findings
    3. Detailed Analysis
    4. Recommendations
    5. Conclusion"""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    state["final_report"] = str(response.content)
    print(f"\n✓ Final report generated")
    return state


def create_research_system():
    """Create multi-agent research workflow."""
    workflow = StateGraph(ResearchState)
    
    # Add nodes
    workflow.add_node("classifier", classify_research_query)
    workflow.add_node("technical", technical_researcher)
    workflow.add_node("academic", academic_researcher)
    workflow.add_node("industry", industry_researcher)
    workflow.add_node("aggregator", aggregate_research)
    workflow.add_node("reporter", generate_final_report)
    
    # Router to parallel researchers
    workflow.set_entry_point("classifier")
    
    # Parallel research execution
    workflow.add_edge("classifier", "technical")
    workflow.add_edge("classifier", "academic")
    workflow.add_edge("classifier", "industry")
    
    # Aggregate results
    workflow.add_edge("technical", "aggregator")
    workflow.add_edge("academic", "aggregator")
    workflow.add_edge("industry", "aggregator")
    
    # Generate final report
    workflow.add_edge("aggregator", "reporter")
    workflow.add_edge("reporter", END)
    
    return workflow.compile()


def run_research(query: str):
    """Run the multi-agent research system."""
    print(f"\n{'='*60}")
    print(f"Multi-Agent Research System")
    print(f"Query: {query}")
    print(f"{'='*60}")
    
    workflow = create_research_system()
    
    initial_state = {
        "query": query,
        "research_type": "",
        "technical_research": "",
        "academic_research": "",
        "industry_research": "",
        "aggregated_findings": "",
        "final_report": ""
    }
    
    result = workflow.invoke(initial_state)
    
    return result


if __name__ == "__main__":
    # Example usage
    query = "Applications of Large Language Models in healthcare"
    result = run_research(query)
    
    print(f"\n\n{'='*60}")
    print("RESEARCH REPORT")
    print(f"{'='*60}")
    print(result["final_report"])
    
    print(f"\n\nResearch Types Conducted: {result['research_type']}")
