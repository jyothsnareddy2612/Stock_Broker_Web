from typing import Any

from src.clients.webhook_client import post_json

registered_webhooks: list[str] = []


def register_exchange_webhook(url: str) -> dict[str, str]:
    registered_webhooks.append(url)
    return {"message": "Webhook registered successfully"}


async def forward_registration(target_url: str) -> dict[str, Any]:
    return await post_json("http://localhost:8000/api/webhooks/stock-exchange/register", {"url": target_url})


async def trigger_first_webhook() -> dict[str, Any]:
    if not registered_webhooks:
        return {"message": "No webhook URL registered"}

    return await post_json(registered_webhooks[0])
