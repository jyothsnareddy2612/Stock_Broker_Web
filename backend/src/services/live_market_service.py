import asyncio
from contextlib import suppress

from fastapi import WebSocket, WebSocketDisconnect

from src.services.market_data_service import get_market_snapshot
from src.services.websocket_manager import manager


async def stream_market_data(symbol: str, websocket: WebSocket) -> None:
    await manager.connect(symbol, websocket)
    try:
        while True:
            snapshot = get_market_snapshot(symbol, period="5d", interval="1d")
            await websocket.send_json(snapshot)
            await asyncio.sleep(5)
    except WebSocketDisconnect:
        manager.disconnect(symbol, websocket)
    except Exception:
        with suppress(Exception):
            await websocket.close()
        manager.disconnect(symbol, websocket)
