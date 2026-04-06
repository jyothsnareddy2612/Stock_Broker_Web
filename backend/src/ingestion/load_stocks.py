from src.services.market_data_service import get_quote


def load_seed_symbols(symbols: list[str]) -> list[dict[str, object]]:
    return [get_quote(symbol) for symbol in symbols]
