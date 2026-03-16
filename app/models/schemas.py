from typing import Optional

from pydantic import BaseModel


class ChatRequest(BaseModel):
    query: str
    city: Optional[str] = None


class ChatResponse(BaseModel):
    answer: str
    agent: str

