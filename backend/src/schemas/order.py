from pydantic import BaseModel, Field


class RiskOrderRequest(BaseModel):
    order_id: str = Field(min_length=1)
    user_id: str = Field(min_length=1)
    order_amount: float = Field(gt=0)


class OrderCreate(BaseModel):
    user_id: str = Field(min_length=1)
    symbol: str = Field(min_length=1)
    side: str = Field(min_length=1)
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)


class OrderRead(BaseModel):
    id: int
    order_id: str
    user_id: str
    symbol: str
    side: str
    quantity: int
    price: float
    order_amount: float
    status: str
