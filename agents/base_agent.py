
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from dataclasses import dataclass

@dataclass
class AgentResponse:
    content: str
    confidence: float
    source: str
    is_final: bool = False

class BaseAgent(ABC):
    def __init__(self, name: str, description: str, domain: str):
        self.name = name
        self.description = description
        self.domain = domain
    
    @abstractmethod
    def can_handle(self, query: str) -> float:
        pass
    
    @abstractmethod
    def process(self, query: str, context: Optional[Dict[str, Any]] = None) -> AgentResponse:
        pass
    
    def get_info(self) -> Dict[str, str]:
        return {
            "name": self.name,
            "description": self.description,
            "domain": self.domain
        }
