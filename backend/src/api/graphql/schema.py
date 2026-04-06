import strawberry

from src.api.graphql.resolvers import (
    resolve_company_info,
    resolve_historical_data,
    resolve_stock_price,
    resolve_user_portfolio,
)


@strawberry.type
class StockPrice:
    symbol: str
    price: float
    timestamp: str


@strawberry.type
class HistoricalData:
    date: str
    open: float
    high: float
    low: float
    close: float
    volume: int


@strawberry.type
class CompanyInfo:
    name: str
    sector: str
    ceo: str
    headquarters: str
    description: str


@strawberry.type
class Holding:
    symbol: str
    quantity: int
    average_price: float


@strawberry.type
class UserPortfolio:
    holdings: list[Holding]
    cash_balance: float
    total_value: float


@strawberry.type
class Query:
    @strawberry.field
    def stock_price(self, symbol: str) -> StockPrice | None:
        item = resolve_stock_price(symbol)
        return StockPrice(**item) if item else None

    @strawberry.field
    def historical_data(self, symbol: str, start_date: str, end_date: str) -> list[HistoricalData]:
        return [HistoricalData(**row) for row in resolve_historical_data(symbol, start_date, end_date)]

    @strawberry.field
    def company_info(self, symbol: str) -> CompanyInfo | None:
        item = resolve_company_info(symbol)
        return CompanyInfo(**item) if item else None

    @strawberry.field
    def user_portfolio(self, user_id: str) -> UserPortfolio | None:
        item = resolve_user_portfolio(user_id)
        if not item:
            return None
        return UserPortfolio(
            holdings=[Holding(**holding) for holding in item["holdings"]],
            cash_balance=item["cash_balance"],
            total_value=item["total_value"],
        )


schema = strawberry.Schema(query=Query)
