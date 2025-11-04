"""
Pattern 23.1: RAG Pattern - Retrieval-Augmented Generation (CrewAI Implementation)
Retrieve relevant information and generate using retrieved context.
"""
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from langchain.tools import Tool
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter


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
        comprehensive responses that directly address user queries.""",
        verbose=True,
        llm=llm
    )
    
    # Create tasks
    retrieval_task = Task(
        description=f"""Retrieve relevant information for the query: {query}
        Focus on finding the most contextually relevant documents and passages.""",
        agent=retriever,
        expected_output="List of relevant documents and passages with relevance scores"
    )
    
    analysis_task = Task(
        description="""Analyze the retrieved information and extract key insights.
        Identify main themes, important facts, and relevant context.""",
        agent=analyzer,
        expected_output="Structured analysis with key insights and themes",
        context=[retrieval_task]
    )
    
    generation_task = Task(
        description=f"""Generate a comprehensive response to: {query}
        Use the analyzed information to create an accurate, well-sourced answer.""",
        agent=generator,
        expected_output="Comprehensive, well-structured response with citations",
        context=[analysis_task]
    )
    
    # Create crew with sequential process
    crew = Crew(
        agents=[retriever, analyzer, generator],
        tasks=[retrieval_task, analysis_task, generation_task],
        process=Process.sequential,
        verbose=True
    )
    
    return crew


def run_rag(query: str):
    """Run the RAG pattern."""
    print(f"\n{'='*60}")
    print(f"RAG Pattern: {query}")
    print(f"{'='*60}\n")
    
    crew = create_rag_crew(query)
    result = crew.kickoff()
    
    return result


if __name__ == "__main__":
    # Example usage
    query = "What are the best practices for implementing microservices architecture?"
    result = run_rag(query)
    
    print(f"\n\n{'='*60}")
    print("GENERATED RESPONSE")
    print(f"{'='*60}")
    print(result)
