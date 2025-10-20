from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

class AgentBase(ABC):
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        # Accept Optional[...] and normalize to an empty dict
        self.config: Dict[str, Any] = config or {}

    @abstractmethod
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run the agent logic and return a structured JSON-like dict.
        """
        pass

