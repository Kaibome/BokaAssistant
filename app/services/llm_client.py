from typing import Any, Dict, List

import httpx

from app.config import settings


class LLMClient:
    """
    Simple async client wrapper for DeepSeek chat API.
    """

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key or settings.deepseek_api_key
        self.api_base = settings.deepseek_api_base.rstrip("/")
        self.model = settings.deepseek_model

    async def chat(self, messages: List[Dict[str, str]]) -> str:
        """
        Call DeepSeek chat completion API and return the assistant content.
        """
        url = f"{self.api_base}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload: Dict[str, Any] = {"model": self.model, "messages": messages}

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()

        # Basic parsing according to common chat completion schema
        try:
            return data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise RuntimeError(f"Unexpected response format from DeepSeek: {data}") from exc

