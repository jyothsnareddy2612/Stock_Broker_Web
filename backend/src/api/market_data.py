from fastapi import APIRouter, Query

from src.handlers.market_data import handle_funds, handle_ohlc, handle_quote, handle_snapshot

router = APIRouter(prefix="/market-data", tags=["market-data"])


@router.get("/quote")
async def quote(symbol: str = Query(..., min_length=1)) -> dict[str, object]:
    return handle_quote(symbol)


@router.get("/ohlc")
async def ohlc(
    symbol: str = Query(..., min_length=1),
    period: str = Query("1mo"),
    interval: str = Query("1d"),
) -> dict[str, object]:
    return handle_ohlc(symbol, period=period, interval=interval)


@router.get("/funds")
async def funds() -> dict[str, object]:
    return handle_funds()


@router.get("/snapshot")
async def snapshot(
    symbol: str = Query(..., min_length=1),
    period: str = Query("1mo"),
    interval: str = Query("1d"),
) -> dict[str, object]:
    return handle_snapshot(symbol, period=period, interval=interval)
