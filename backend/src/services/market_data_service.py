from datetime import date
from typing import Any

from src.clients.yfinance_client import get_ticker


def _safe_float(value: Any) -> float | None:
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def normalize_symbol(symbol: str) -> str:
    cleaned = symbol.strip().upper()
    if "." in cleaned or "=" in cleaned or "^" in cleaned:
        return cleaned

    if cleaned in {"TCS", "INFY", "RELIANCE", "HDFCBANK", "ICICIBANK", "SBIN", "WIPRO", "LT"}:
        return f"{cleaned}.NS"

    return cleaned


def _get_history_for_symbol(symbol: str, period: str = "5d", interval: str = "1d"):
    candidates = [normalize_symbol(symbol)]
    base = symbol.strip().upper()
    if "." not in base:
        candidates.extend([f"{base}.NS", f"{base}.BO"])

    seen: set[str] = set()
    for candidate in candidates:
        if candidate in seen:
            continue
        seen.add(candidate)
        ticker = get_ticker(candidate)
        try:
            history = ticker.history(
                period=period,
                interval=interval,
                auto_adjust=False,
                timeout=8,
            )
        except Exception:
            continue
        if not history.empty:
            return candidate, ticker, history

    fallback = normalize_symbol(symbol)
    return fallback, get_ticker(fallback), None


def get_quote(symbol: str) -> dict[str, object]:
    resolved_symbol, ticker, history = _get_history_for_symbol(symbol)
    try:
        info = ticker.fast_info
    except Exception:
        info = {}
    if history is not None and not history.empty:
        latest_close = float(history["Close"].iloc[-1])
        latest_high = float(history["High"].iloc[-1])
        latest_low = float(history["Low"].iloc[-1])
    else:
        latest_close = _safe_float(info.get("lastPrice"))
        latest_high = _safe_float(info.get("dayHigh"))
        latest_low = _safe_float(info.get("dayLow"))

    return {
        "symbol": resolved_symbol,
        "last_price": latest_close,
        "day_high": latest_high,
        "day_low": latest_low,
        "previous_close": _safe_float(info.get("previousClose")),
        "currency": info.get("currency"),
        "has_data": latest_close is not None,
    }


def get_market_snapshot(symbol: str, period: str = "1mo", interval: str = "1d") -> dict[str, object]:
    resolved_symbol, ticker, history = _get_history_for_symbol(symbol, period=period, interval=interval)
    try:
        info = ticker.fast_info
    except Exception:
        info = {}

    candles: list[list[object]] = []
    latest_close = None
    latest_high = None
    latest_low = None

    if history is not None and not history.empty:
        for timestamp, row in history.iterrows():
            candles.append(
                [
                    timestamp.isoformat(),
                    float(row["Open"]),
                    float(row["High"]),
                    float(row["Low"]),
                    float(row["Close"]),
                    int(row["Volume"]),
                ]
            )
        latest_close = float(history["Close"].iloc[-1])
        latest_high = float(history["High"].iloc[-1])
        latest_low = float(history["Low"].iloc[-1])
    else:
        latest_close = _safe_float(info.get("lastPrice"))
        latest_high = _safe_float(info.get("dayHigh"))
        latest_low = _safe_float(info.get("dayLow"))

    return {
        "quote": {
            "symbol": resolved_symbol,
            "last_price": latest_close,
            "day_high": latest_high,
            "day_low": latest_low,
            "previous_close": _safe_float(info.get("previousClose")),
            "currency": info.get("currency"),
            "has_data": latest_close is not None,
        },
        "ohlc": {
            "symbol": resolved_symbol,
            "period": period,
            "interval": interval,
            "candles": candles,
        },
    }


def get_ohlc(symbol: str, period: str = "1mo", interval: str = "1d") -> dict[str, object]:
    resolved_symbol, _, history = _get_history_for_symbol(symbol, period=period, interval=interval)
    if history is None or history.empty:
        return {"symbol": resolved_symbol, "period": period, "interval": interval, "candles": []}

    candles: list[list[object]] = []
    for timestamp, row in history.iterrows():
        candles.append(
            [
                timestamp.isoformat(),
                float(row["Open"]),
                float(row["High"]),
                float(row["Low"]),
                float(row["Close"]),
                int(row["Volume"]),
            ]
        )
    return {"symbol": resolved_symbol, "period": period, "interval": interval, "candles": candles}


def get_funds_placeholder() -> dict[str, object]:
    return {
        "message": "Upstox is not configured, so this is a development placeholder.",
        "as_of": date.today().isoformat(),
        "cash_balance": 0.0,
        "buying_power": 0.0,
    }
