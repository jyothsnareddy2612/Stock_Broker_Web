from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.db.database import get_db
from src.handlers.watchlists import handle_add_stock, handle_create_watchlist, handle_list_watchlists
from src.schemas.watchlist import WatchlistAddStock, WatchlistCreate

router = APIRouter(prefix="/watchlists", tags=["watchlists"])


@router.get("/get")
async def get_watchlists(db: Session = Depends(get_db)) -> list[dict[str, object]]:
    return handle_list_watchlists(db)


@router.post("/add")
async def add_watchlist(payload: WatchlistCreate, db: Session = Depends(get_db)) -> dict[str, object]:
    return handle_create_watchlist(db, payload)


@router.post("/addStock")
async def add_stock(payload: WatchlistAddStock, db: Session = Depends(get_db)) -> dict[str, object]:
    item = handle_add_stock(db, payload)
    if item is None:
        raise HTTPException(status_code=404, detail="Watchlist not found")
    return item
