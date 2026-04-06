from typing import Any

import httpx


async def post_json(url: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.post(url, json=payload)
    response.raise_for_status()
    return response.json()
