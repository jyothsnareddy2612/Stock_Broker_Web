from src.core.config import get_settings
from src.services.webhook_service import forward_registration, register_exchange_webhook, trigger_first_webhook

settings = get_settings()


async def handle_exchange_connector_registration() -> dict[str, object]:
    return await forward_registration(settings.exchange_connector_webhook_url)


def handle_stock_exchange_registration(url: str) -> dict[str, str]:
    return register_exchange_webhook(url)


async def handle_trigger_event() -> dict[str, object]:
    return await trigger_first_webhook()
