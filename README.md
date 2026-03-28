# Binance Futures Testnet Bot

A small CLI tool (+ optional web UI) to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).
Built with `python-binance`, keeps things minimal and straightforward.

## Setup

1. Clone the repo and install dependencies:

```bash
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and fill in your testnet API keys:

```bash
cp .env.example .env
```

You can get testnet keys from [https://testnet.binancefuture.com](https://testnet.binancefuture.com).

## Usage

### CLI — Market order

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### CLI — Limit order

```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 50000
```

The output looks something like:

```
✅ Order placed successfully!
   Symbol:    BTCUSDT
   Side:      BUY
   Type:      MARKET
   Order ID:  123456789
   Status:    FILLED
   Executed Qty: 0.01
```

### Web UI

There's also a lightweight web interface if you prefer clicking over typing:

```bash
python -m bot.app
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. You'll get a dark-themed form where you can pick BUY/SELL, MARKET/LIMIT, enter a symbol and quantity, and place orders with a single click.

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py         # Binance client wrapper
    orders.py         # Order creation logic
    validators.py     # Input validation
    logging_config.py # Logging setup
    cli.py            # CLI entry point
    app.py            # Flask web UI
  templates/
    index.html        # Web UI template
  static/
    style.css         # Web UI styles
  requirements.txt
  .env.example
  logs/app.log        # Created automatically on first run
```

## Assumptions

- You're using Binance Futures **Testnet**, not the real thing. Don't use real keys here.
- Only MARKET and LIMIT orders are supported (no STOP_LOSS, etc.).
- The bot doesn't track positions or do any strategy stuff — it just places orders.
- Quantity and price formats depend on the trading pair; Binance will reject invalid precision.

## Logs

All activity gets logged to `logs/app.log`. It records order requests, API responses, and any errors.
Nothing fancy, just enough to debug if something goes wrong.

