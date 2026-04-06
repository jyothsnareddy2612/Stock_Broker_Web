from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import Float, Integer, String, select
from sqlalchemy.orm import Mapped, Session, mapped_column

from src.db.database import Base
from src.schemas.order import OrderCreate
from src.services.risk_service import validate_order


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    order_id: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    user_id: Mapped[str] = mapped_column(String(64), index=True)
    symbol: Mapped[str] = mapped_column(String(32), index=True)
    side: Mapped[str] = mapped_column(String(10))
    quantity: Mapped[int] = mapped_column(Integer)
    price: Mapped[float] = mapped_column(Float)
    order_amount: Mapped[float] = mapped_column(Float)
    status: Mapped[str] = mapped_column(String(32), default="PLACED")
    created_at: Mapped[str] = mapped_column(String(64))


def list_orders(db: Session) -> list[Order]:
    return db.execute(select(Order).order_by(Order.id.desc())).scalars().all()


def create_order(db: Session, payload: OrderCreate) -> dict[str, object]:
    order_amount = payload.quantity * payload.price
    validation = validate_order(payload.user_id, order_amount)
    if not validation["is_valid"]:
        return {
            "is_valid": False,
            "message": validation["message"],
        }

    order = Order(
        order_id=f"ORD-{uuid4().hex[:10].upper()}",
        user_id=payload.user_id,
        symbol=payload.symbol.upper(),
        side=payload.side.upper(),
        quantity=payload.quantity,
        price=payload.price,
        order_amount=order_amount,
        status="PLACED",
        created_at=datetime.now(timezone.utc).isoformat(),
    )
    db.add(order)
    db.commit()
    db.refresh(order)

    return {
        "is_valid": True,
        "message": "Order placed successfully",
        "order": {
            "id": order.id,
            "order_id": order.order_id,
            "user_id": order.user_id,
            "symbol": order.symbol,
            "side": order.side,
            "quantity": order.quantity,
            "price": order.price,
            "order_amount": order.order_amount,
            "status": order.status,
        },
    }
