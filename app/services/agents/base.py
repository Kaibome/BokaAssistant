from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from app.services.llm_client import LLMClient


class BaseAgent(ABC):
    def __init__(self, name: str, description: str, llm_client: LLMClient) -> None:
        self.name = name
        self.description = description
        self.llm_client = llm_client

    @abstractmethod
    async def handle(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        raise NotImplementedError

