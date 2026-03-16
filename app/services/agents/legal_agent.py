from __future__ import annotations

from typing import Any, Dict, Optional, List

from app.services.agents.base import BaseAgent


class LegalAgent(BaseAgent):
    async def handle(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        messages: List[Dict[str, str]] = [
            {
                "role": "system",
                "content": (
                    "你是一名精通中国法律的法律咨询助手，"
                    "需要用通俗易懂的语言解释法律概念。"
                    "你的回答仅供学习交流，不构成正式法律意见或律师服务。"
                ),
            },
            {"role": "user", "content": query},
        ]
        return await self.llm_client.chat(messages)

