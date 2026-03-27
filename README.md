# 📈 Alpha Vantage Python Client — Free Stock Market Data

A lightweight Python wrapper for the Alpha Vantage API. Get real-time stock prices, historical data, technical indicators, and fundamental data — all for free.

## Why Alpha Vantage?

| Feature | Alpha Vantage (Free) | Yahoo Finance | Bloomberg Terminal |
|---------|---------------------|---------------|-------------------|
| Real-time prices | ✅ | ✅ (delayed) | ✅ |
| Technical indicators | ✅ 50+ built-in | ❌ | ✅ |
| Fundamental data | ✅ | Limited | ✅ |
| Rate limit | 25/day (free) | Unofficial | Unlimited |
| Price | **$0** | **$0** | **$24,000/yr** |

## Quick Start

```bash
pip install requests pandas matplotlib
```

```python
from alpha_vantage_client import AlphaVantageClient

client = AlphaVantageClient("YOUR_FREE_API_KEY")

# Get current price
price = client.get_price("AAPL")
print(f"Apple: ${price['price']:.2f} ({price['change_percent']})")

# Get 90-day history
df = client.get_daily("AAPL", days=90)
print(df.tail())

# Technical indicators
rsi = client.get_rsi("AAPL")
print(f"RSI: {rsi:.1f}")
```

## Get Your Free API Key

1. Go to [alphavantage.co](https://www.alphavantage.co/support/#api-key)
2. Enter your email
3. Get your key instantly (no credit card)

## Features

### Real-Time Quotes
```python
quote = client.get_price("MSFT")
# Returns: symbol, price, change, change_percent, volume, latest_trading_day
```

### Historical Data
```python
# Daily prices (last 100 days)
df = client.get_daily("AAPL", days=100)

# Weekly prices
df = client.get_weekly("AAPL")

# Monthly prices  
df = client.get_monthly("AAPL")
```

### Technical Indicators
```python
rsi = client.get_rsi("AAPL", period=14)       # Relative Strength Index
sma = client.get_sma("AAPL", period=50)       # Simple Moving Average
ema = client.get_ema("AAPL", period=20)       # Exponential Moving Average
macd = client.get_macd("AAPL")                # MACD
bbands = client.get_bbands("AAPL", period=20) # Bollinger Bands
```

### Fundamental Data
```python
earnings = client.get_earnings("AAPL")        # Quarterly earnings
overview = client.get_company_overview("AAPL") # Company fundamentals
balance = client.get_balance_sheet("AAPL")     # Balance sheet
income = client.get_income_statement("AAPL")   # Income statement
```

### Portfolio Tracker
```python
portfolio = {"AAPL": 10, "MSFT": 5, "GOOGL": 3}
total = client.portfolio_value(portfolio)
print(f"Portfolio: ${total:,.2f}")
```

## Full Tutorial

Read the complete tutorial on [Dev.to](https://dev.to/spinov001) with charts, alerts, and a complete dashboard.

## Related Projects

- [SEC EDGAR API Python](https://github.com/Spinov001/sec-edgar-api-python) — Free SEC filing data
- [FRED API Python](https://github.com/Spinov001/fred-api-python) — 800K+ economic datasets
- [Awesome Financial APIs](https://github.com/Spinov001/awesome-financial-apis) — Curated list of free financial APIs
- [Awesome Scraping APIs](https://github.com/Spinov001/awesome-scraping-apis) — APIs that replace web scraping

## Author

Built by [Spinov001](https://github.com/Spinov001) | [Portfolio](https://spinov001.github.io) | [Dev.to](https://dev.to/spinov001)



---

## Author

Built by Alex Spinov — production-grade web scrapers and data tools.

- [88+ scrapers on Apify](https://apify.com/knotless_cadence) | Email: **spinov001@gmail.com**

## License

MIT
