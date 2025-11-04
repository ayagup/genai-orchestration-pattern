"""
Base utilities for agentic orchestration patterns.
"""
import os
from typing import Any, Dict, List, Optional
from dotenv import load_dotenv
from loguru import logger

# Load environment variables
load_dotenv()

class BaseAgent:
    """Base class for all agents in the orchestration patterns."""
    
    def __init__(self, name: str, role: str = "agent", goal: str = "", backstory: str = ""):
        self.name = name
        self.role = role
        self.goal = goal
        self.backstory = backstory
        
    def execute(self, input_data: Any) -> Any:
        """Execute agent's task. Override in subclasses."""
        raise NotImplementedError("Subclasses must implement execute method")
    
    def __repr__(self):
        return f"{self.__class__.__name__}(name='{self.name}', role='{self.role}')"


class AgentState(Dict):
    """Typed state for agent orchestration."""
    pass


def get_openai_api_key() -> str:
    """Get OpenAI API key from environment."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in environment variables")
    return api_key


def get_model_name() -> str:
    """Get model name from environment."""
    return os.getenv("OPENAI_MODEL", "gpt-4")


def log_agent_action(agent_name: str, action: str, data: Optional[Dict] = None):
    """Log agent actions for observability."""
    log_data = {"agent": agent_name, "action": action}
    if data:
        log_data.update(data)
    logger.info(log_data)


def format_agent_output(agent_name: str, output: Any) -> Dict[str, Any]:
    """Format agent output for consistency."""
    return {
        "agent": agent_name,
        "output": output,
        "status": "success"
    }
