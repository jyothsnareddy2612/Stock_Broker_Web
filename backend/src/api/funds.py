from fastapi import APIRouter, Query

from src.handlers.funds import handle_add_funds, handle_get_funds
from src.schemas.funds import FundsAddRequest

router = APIRouter(prefix="/funds", tags=["funds"])


@router.get("")
async def get_user_funds(user_id: str = Query(..., min_length=1)) -> dict[str, object]:
    return handle_get_funds(user_id)


@router.post("/add")
async def add_user_funds(payload: FundsAddRequest) -> dict[str, object]:
    return handle_add_funds(payload)
