import asyncio
from typing import Any, Dict, List

import pytest

from app.services.agents.legal_agent import LegalAgent
from app.services.agents.main_agent import MainAgent
from app.services.agents.travel_agent import TravelAgent


class FakeLLMClient:
    def __init__(self) -> None:
        self.last_messages: List[Dict[str, str]] | None = None

    async def chat(self, messages: List[Dict[str, str]]) -> str:  # type: ignore[override]
        self.last_messages = messages
        # Return different content depending on system prompt for easier assertions
        system_content = messages[0]["content"]
        if "法律咨询助手" in system_content:
            return "法律回答"
        if "旅游与美食推荐专家" in system_content:
            return "旅游回答"
        return "闲聊回答"


@pytest.mark.asyncio
async def test_legal_agent_uses_legal_prompt() -> None:
    client = FakeLLMClient()
    agent = LegalAgent(name="legal", description="", llm_client=client)  # type: ignore[arg-type]

    result = await agent.handle("劳动合同纠纷怎么处理？")

    assert result == "法律回答"
    assert client.last_messages is not None
    assert "法律咨询助手" in client.last_messages[0]["content"]


@pytest.mark.asyncio
async def test_travel_agent_uses_travel_prompt() -> None:
    client = FakeLLMClient()
    agent = TravelAgent(name="travel", description="", llm_client=client)  # type: ignore[arg-type]

    result = await agent.handle("去成都旅游有哪些必打卡景点？")

    assert result == "旅游回答"
    assert client.last_messages is not None
    assert "旅游与美食推荐专家" in client.last_messages[0]["content"]


@pytest.mark.asyncio
async def test_main_agent_routes_to_legal_or_travel_or_chat() -> None:
    client = FakeLLMClient()
    legal_agent = LegalAgent(name="legal", description="", llm_client=client)  # type: ignore[arg-type]
    travel_agent = TravelAgent(name="travel", description="", llm_client=client)  # type: ignore[arg-type]
    main_agent = MainAgent(
        name="main",
        description="",
        llm_client=client,  # type: ignore[arg-type]
        legal_agent=legal_agent,
        travel_agent=travel_agent,
    )

    legal_result = await main_agent.handle("我想咨询一下劳动合同问题")
    assert legal_result == "法律回答"

    travel_result = await main_agent.handle("去成都旅游有哪些必打卡景点？")
    assert travel_result == "旅游回答"

    chat_result = await main_agent.handle("今天天气不错，陪我聊聊天")
    assert chat_result == "闲聊回答"

