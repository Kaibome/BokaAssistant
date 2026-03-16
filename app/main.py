from fastapi import FastAPI

from app.config import settings
from app.models.schemas import ChatRequest, ChatResponse
from app.services.agents.legal_agent import LegalAgent
from app.services.agents.main_agent import MainAgent
from app.services.agents.travel_agent import TravelAgent
from app.services.llm_client import LLMClient
from app.services.router import route_agent

app = FastAPI(title="BokaAssistant Multi-Agent Backend Demo")

llm_client = LLMClient()
legal_agent = LegalAgent(name="legal", description="法律咨询助手", llm_client=llm_client)
travel_agent = TravelAgent(name="travel", description="城市旅游与美食助手", llm_client=llm_client)
main_agent = MainAgent(
    name="main",
    description="主 Agent，负责闲聊与路由",
    llm_client=llm_client,
    legal_agent=legal_agent,
    travel_agent=travel_agent,
)


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "model": settings.deepseek_model}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    answer = await main_agent.handle(request.query, context={"city": request.city})
    agent = route_agent(request.query)
    return ChatResponse(answer=answer, agent=agent)


@app.post("/chat/legal", response_model=ChatResponse)
async def chat_legal(request: ChatRequest) -> ChatResponse:
    answer = await legal_agent.handle(request.query, context={"city": request.city})
    return ChatResponse(answer=answer, agent="legal")


@app.post("/chat/travel", response_model=ChatResponse)
async def chat_travel(request: ChatRequest) -> ChatResponse:
    answer = await travel_agent.handle(request.query, context={"city": request.city})
    return ChatResponse(answer=answer, agent="travel")

