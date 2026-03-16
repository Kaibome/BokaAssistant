from __future__ import annotations

from typing import Any, Dict, Optional, List

from app.services.agents.base import BaseAgent


class TravelAgent(BaseAgent):
    async def handle(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        messages: List[Dict[str, str]] = [
            {
                "role": "system",
                "content": (
                    "你是一名城市旅游与美食推荐专家。"
                    "根据用户提到的城市，给出 3-5 个必打卡景点与 3-5 个当地特色美食，"
                    "用列表方式整洁输出，适合直接展示在前端。"
                ),
            },
            {"role": "user", "content": query},
        ]
        return await self.llm_client.chat(messages)

