from fastapi import APIRouter, HTTPException
import httpx

from src.handlers.webhooks import (
    handle_exchange_connector_registration,
    handle_stock_exchange_registration,
    handle_trigger_event,
)
from src.schemas.webhook import WebhookRegistration

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


@router.post("/exchange-connector/register")
async def register_from_connector() -> dict[str, object]:
    try:
        return await handle_exchange_connector_registration()
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=500, detail=f"Webhook registration failed: {exc}") from exc


@router.post("/stock-exchange/register")
async def register_on_exchange(payload: WebhookRegistration) -> dict[str, str]:
    return handle_stock_exchange_registration(str(payload.url))


@router.post("/stock-exchange/trigger-event")
async def trigger_exchange_event() -> dict[str, object]:
    result = await handle_trigger_event()
    if result.get("message") == "No webhook URL registered":
        raise HTTPException(status_code=400, detail=result["message"])
    return result


@router.post("/receive")
async def receive_webhook() -> dict[str, str]:
    return {"message": "Webhook URL is triggered"}
