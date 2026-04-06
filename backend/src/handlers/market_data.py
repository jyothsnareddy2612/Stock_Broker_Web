from src.services.market_data_service import get_funds_placeholder, get_market_snapshot, get_ohlc, get_quote


def handle_quote(symbol: str) -> dict[str, object]:
    return get_quote(symbol)


def handle_ohlc(symbol: str, period: str, interval: str) -> dict[str, object]:
    return get_ohlc(symbol, period=period, interval=interval)


def handle_funds() -> dict[str, object]:
    return get_funds_placeholder()


def handle_snapshot(symbol: str, period: str, interval: str) -> dict[str, object]:
    return get_market_snapshot(symbol, period=period, interval=interval)
