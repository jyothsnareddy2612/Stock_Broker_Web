from fastapi import APIRouter

from src.handlers.risk import handle_place_order
from src.schemas.order import RiskOrderRequest

router = APIRouter(prefix="/risk-management", tags=["risk-management"])


@router.post("/placeOrder")
async def place_order(payload: RiskOrderRequest) -> dict[str, object]:
    return handle_place_order(payload)
