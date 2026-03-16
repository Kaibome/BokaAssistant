from __future__ import annotations

from typing import Any, Dict, Optional, List

from app.services.agents.base import BaseAgent
from app.services.router import route_agent


class MainAgent(BaseAgent):
    def __init__(
        self,
        name: str,
        description: str,
        llm_client,
        legal_agent: BaseAgent,
        travel_agent: BaseAgent,
    ) -> None:
        super().__init__(name, description, llm_client)
        self.legal_agent = legal_agent
        self.travel_agent = travel_agent

    async def handle(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        target = route_agent(query)
        if target == "legal":
            return await self.legal_agent.handle(query, context)
        if target == "travel":
            return await self.travel_agent.handle(query, context)

        # default: simple friendly chat
        messages: List[Dict[str, str]] = [
            {
                "role": "system",
                "content": (
                    "你是一名友好的日常聊天助手，"
                    "用简洁、自然的中文回答用户问题，可以适当主动引导话题。"
                ),
            },
            {"role": "user", "content": query},
        ]
        return await self.llm_client.chat(messages)

