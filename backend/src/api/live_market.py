from fastapi import APIRouter, WebSocket

from src.services.live_market_service import stream_market_data

router = APIRouter(prefix="/live-market", tags=["live-market"])


@router.websocket("/ws/{symbol}")
async def live_market_socket(websocket: WebSocket, symbol: str) -> None:
    await stream_market_data(symbol, websocket)
