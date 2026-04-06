from sqlalchemy.orm import Session

from src.schemas.watchlist import WatchlistAddStock, WatchlistCreate
from src.services.watchlist_service import add_stock_to_watchlist, create_watchlist, list_watchlists


def handle_list_watchlists(db: Session) -> list[dict[str, object]]:
    items = list_watchlists(db)
    return [{"id": item.id, "title": item.title, "stocks": [stock.symbol for stock in item.stocks]} for item in items]


def handle_create_watchlist(db: Session, payload: WatchlistCreate) -> dict[str, object]:
    item = create_watchlist(db, payload)
    return {"id": item.id, "title": item.title, "stocks": [stock.symbol for stock in item.stocks]}


def handle_add_stock(db: Session, payload: WatchlistAddStock) -> dict[str, object] | None:
    item = add_stock_to_watchlist(db, payload)
    if item is None:
        return None
    return {"id": item.id, "title": item.title, "stocks": [stock.symbol for stock in item.stocks]}
