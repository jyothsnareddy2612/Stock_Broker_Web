from pydantic import BaseModel, Field


class FundsAddRequest(BaseModel):
    user_id: str = Field(min_length=1)
    amount: float = Field(gt=0)
