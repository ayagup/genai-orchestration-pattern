"""
Pattern 5.1: Debate Pattern (CrewAI Implementation)
Multiple agents argue different perspectives and synthesize views.
"""
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
import os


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
    
    synthesizer = Agent(
        role="Synthesis Expert",
        goal="Synthesize different perspectives into a comprehensive analysis",
        backstory="You are an expert at combining different viewpoints into coherent, balanced conclusions.",
        verbose=True,
        llm=llm
    )
    
    # Create tasks
    optimistic_task = Task(
        description=f"Present the optimistic case for {topic}. Focus on benefits, opportunities, and positive outcomes.",
        agent=optimist,
        expected_output="Detailed optimistic analysis with specific benefits and opportunities"
    )
    
    critical_task = Task(
        description=f"Present the critical analysis of {topic}. Focus on risks, challenges, and potential problems.",
        agent=pessimist,
        expected_output="Detailed critical analysis with specific risks and challenges"
    )
    
    realistic_task = Task(
        description=f"Present the pragmatic view of {topic}. Balance pros and cons with practical recommendations.",
        agent=realist,
        expected_output="Balanced pragmatic analysis with actionable recommendations"
    )
    
    synthesis_task = Task(
        description="""Synthesize the optimistic, critical, and pragmatic perspectives into a comprehensive final analysis.
        Include: 1) Summary of each perspective, 2) Key insights, 3) Balanced recommendations""",
        agent=synthesizer,
        expected_output="Comprehensive synthesis with balanced recommendations",
        context=[optimistic_task, critical_task, realistic_task]
    )
    
    # Create crew
    crew = Crew(
        agents=[optimist, pessimist, realist, synthesizer],
        tasks=[optimistic_task, critical_task, realistic_task, synthesis_task],
        process=Process.sequential,
        verbose=True
    )
    
    return crew


def run_debate(topic: str):
    """Run the debate pattern."""
    print(f"\n{'='*60}")
    print(f"Debate Pattern: {topic}")
    print(f"{'='*60}\n")
    
    crew = create_debate_crew(topic)
    result = crew.kickoff()
    
    return result


if __name__ == "__main__":
    # Example usage
    topic = "Implementing AI in healthcare diagnostics"
    result = run_debate(topic)
    
    print(f"\n\n{'='*60}")
    print("FINAL SYNTHESIS")
    print(f"{'='*60}")
    print(result)
