from src.data.mock_data import (
    mock_company_info,
    mock_historical_data,
    mock_stock_prices,
    mock_user_portfolios,
)


def resolve_stock_price(symbol: str) -> dict[str, object] | None:
    return mock_stock_prices.get(symbol)


def resolve_historical_data(symbol: str, start_date: str, end_date: str) -> list[dict[str, object]]:
    rows = mock_historical_data.get(symbol, [])
    return [row for row in rows if start_date <= row["date"] <= end_date]


def resolve_company_info(symbol: str) -> dict[str, object] | None:
    return mock_company_info.get(symbol)


def resolve_user_portfolio(user_id: str) -> dict[str, object] | None:
    return mock_user_portfolios.get(user_id)
