import yfinance as yf


def get_ticker(symbol: str) -> yf.Ticker:
    return yf.Ticker(symbol)
