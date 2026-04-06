from sqlalchemy.orm import Session

from src.schemas.order import OrderCreate
from src.services.order_service import create_order, list_orders


def handle_place_order(db: Session, payload: OrderCreate) -> dict[str, object]:
    return create_order(db, payload)


def handle_list_orders(db: Session) -> list[dict[str, object]]:
    orders = list_orders(db)
    return [
        {
            "id": order.id,
            "order_id": order.order_id,
            "user_id": order.user_id,
            "symbol": order.symbol,
            "side": order.side,
            "quantity": order.quantity,
            "price": order.price,
            "order_amount": order.order_amount,
            "status": order.status,
            "created_at": order.created_at,
        }
        for order in orders
    ]
