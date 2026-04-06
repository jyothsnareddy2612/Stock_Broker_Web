from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.db.database import get_db
from src.handlers.orders import handle_list_orders, handle_place_order
from src.schemas.order import OrderCreate

router = APIRouter(prefix="/orders", tags=["orders"])


@router.get("")
async def get_orders(db: Session = Depends(get_db)) -> list[dict[str, object]]:
    return handle_list_orders(db)


@router.post("/place")
async def place_order(payload: OrderCreate, db: Session = Depends(get_db)) -> dict[str, object]:
    result = handle_place_order(db, payload)
    if not result["is_valid"]:
        raise HTTPException(status_code=400, detail=result["message"])
    return result
