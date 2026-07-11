# Binance Futures Testnet Trading Bot

## Objective
A Python CLI application to place BUY and SELL Market and Limit orders on Binance Futures Testnet.

## Features
- Market Order
- Limit Order
- BUY / SELL
- Input Validation
- Logging
- Exception Handling
- CLI Interface

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file:

```
API_KEY=your_api_key
API_SECRET=your_api_secret
```

## Run

```bash
python cli.py
```

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── .env
├── requirements.txt
└── README.md
```

## Notes

This project is designed for Binance Futures Testnet.