# Trading Bot (Mock Version)

## Note
Due to regional restrictions, Binance Futures Testnet UI was inaccessible (redirecting to demo environment).
Hence, a mock client is implemented to simulate API behavior.

## Features
- Market & Limit Orders
- CLI Input
- Logging
- Validation
- Clean Architecture

## Run

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 70000

## Logs
Check trading_bot.log for request/response logs