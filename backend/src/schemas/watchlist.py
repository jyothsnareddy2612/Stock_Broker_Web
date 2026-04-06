from pydantic import BaseModel, Field


class WatchlistCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)


class WatchlistAddStock(BaseModel):
    watchlist: str = Field(min_length=1)
    stock: str = Field(min_length=1)
