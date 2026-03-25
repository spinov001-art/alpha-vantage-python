"""Lightweight Alpha Vantage API client for Python."""
import requests
import pandas as pd


class AlphaVantageClient:
    BASE_URL = "https://www.alphavantage.co/query"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def _request(self, **params):
        params["apikey"] = self.api_key
        resp = requests.get(self.BASE_URL, params=params)
        resp.raise_for_status()
        return resp.json()

    def get_price(self, symbol: str) -> dict:
        data = self._request(function="GLOBAL_QUOTE", symbol=symbol)
        q = data["Global Quote"]
        return {
            "symbol": q["01. symbol"],
            "price": float(q["05. price"]),
            "change": float(q["09. change"]),
            "change_percent": q["10. change percent"],
            "volume": int(q["06. volume"]),
            "latest_trading_day": q["07. latest trading day"],
        }

    def get_daily(self, symbol: str, days: int = 100) -> pd.DataFrame:
        data = self._request(
            function="TIME_SERIES_DAILY", symbol=symbol, outputsize="compact"
        )
        ts = data["Time Series (Daily)"]
        df = pd.DataFrame.from_dict(ts, orient="index")
        df.index = pd.to_datetime(df.index)
        df = df.sort_index()
        df.columns = ["open", "high", "low", "close", "volume"]
        df = df.astype(float)
        return df.tail(days)

    def get_rsi(self, symbol: str, period: int = 14) -> float:
        data = self._request(
            function="RSI", symbol=symbol, interval="daily",
            time_period=period, series_type="close"
        )
        latest = list(data["Technical Analysis: RSI"].items())[0]
        return float(latest[1]["RSI"])

    def get_sma(self, symbol: str, period: int = 50) -> float:
        data = self._request(
            function="SMA", symbol=symbol, interval="daily",
            time_period=period, series_type="close"
        )
        latest = list(data["Technical Analysis: SMA"].items())[0]
        return float(latest[1]["SMA"])

    def get_earnings(self, symbol: str) -> list:
        data = self._request(function="EARNINGS", symbol=symbol)
        return data.get("quarterlyEarnings", [])[:4]

    def get_company_overview(self, symbol: str) -> dict:
        return self._request(function="OVERVIEW", symbol=symbol)

    def portfolio_value(self, holdings: dict) -> float:
        total = 0.0
        for symbol, amount in holdings.items():
            price = self.get_price(symbol)["price"]
            total += price * amount
        return total
