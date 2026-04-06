from src.schemas.order import RiskOrderRequest
from src.services.risk_service import validate_order


def handle_place_order(payload: RiskOrderRequest) -> dict[str, object]:
    return validate_order(payload.user_id, payload.order_amount)
