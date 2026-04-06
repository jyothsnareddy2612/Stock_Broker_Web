from src.schemas.funds import FundsAddRequest
from src.services.risk_service import add_funds, get_funds


def handle_get_funds(user_id: str) -> dict[str, object]:
    return get_funds(user_id)


def handle_add_funds(payload: FundsAddRequest) -> dict[str, object]:
    return add_funds(payload.user_id, payload.amount)
