from collections import defaultdict

from fastapi import WebSocket


class WebSocketManager:
    def __init__(self) -> None:
        self.connections: dict[str, set[WebSocket]] = defaultdict(set)

    async def connect(self, symbol: str, websocket: WebSocket) -> None:
        await websocket.accept()
        self.connections[symbol].add(websocket)

    def disconnect(self, symbol: str, websocket: WebSocket) -> None:
        if symbol in self.connections:
            self.connections[symbol].discard(websocket)
            if not self.connections[symbol]:
                self.connections.pop(symbol, None)


manager = WebSocketManager()
