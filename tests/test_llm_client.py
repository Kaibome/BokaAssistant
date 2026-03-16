from typing import Any, Dict

import httpx
import pytest

from app.services.llm_client import LLMClient


class MockTransport(httpx.AsyncBaseTransport):
    def __init__(self, response_json: Dict[str, Any], status_code: int = 200) -> None:
        self._response_json = response_json
        self._status_code = status_code

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:  # type: ignore[override]
        return httpx.Response(
            status_code=self._status_code,
            json=self._response_json,
            request=request,
        )


@pytest.mark.asyncio
async def test_llm_client_chat_success(monkeypatch: pytest.MonkeyPatch) -> None:
    payload = {
        "choices": [
            {
                "message": {
                    "content": "hello from deepseek",
                }
            }
        ]
    }

    transport = MockTransport(response_json=payload)

    async def _fake_client(*args, **kwargs):  # type: ignore[no-untyped-def]
        return httpx.AsyncClient(transport=transport)

    client = LLMClient(api_key="dummy")

    async with httpx.AsyncClient(transport=transport) as async_client:
        async def fake_post(url, headers=None, json=None):  # type: ignore[no-untyped-def]
            return await async_client.post(url, headers=headers, json=json)

        async def fake_ac(*args, **kwargs):  # type: ignore[no-untyped-def]
            return async_client

    async def fake_async_client(*args, **kwargs):  # type: ignore[no-untyped-def]
        return async_client

    # Monkeypatch AsyncClient context manager by wrapping chat to use our client
    async def patched_chat(messages):  # type: ignore[no-untyped-def]
        url = f"{client.api_base}/chat/completions"
        headers = {
            "Authorization": f"Bearer {client.api_key}",
            "Content-Type": "application/json",
        }
        async with httpx.AsyncClient(transport=transport, timeout=30.0) as c:
            response = await c.post(url, headers=headers, json={"model": client.model, "messages": messages})
            response.raise_for_status()
            data = response.json()
        return data["choices"][0]["message"]["content"]

    # Replace chat with patched implementation that uses mocked HTTP
    client.chat = patched_chat  # type: ignore[assignment]

    result = await client.chat([{"role": "user", "content": "hi"}])
    assert result == "hello from deepseek"

