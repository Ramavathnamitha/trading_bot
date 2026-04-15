# Binance Futures Testnet Trading Bot

## Overview
This is a Python CLI-based trading bot that places orders on Binance Futures Testnet.

## Features
- Market Orders
- Limit Orders
- Stop-Market Orders (Bonus)
- BUY / SELL support
- Input validation
- Logging of API requests and responses
- Error handling

## Setup

1. Open project in VS Code
2. Install dependencies:
   pip install -r requirements.txt

3. Create `.env` file and add:
   API_KEY=your_api_key
   API_SECRET=your_secret_key

## Run

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

### Stop Market Order
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --price 59000

## Logs
Logs are saved in:
trading_bot.log

## Assumptions
- Binance Testnet account is active
- API keys are valid