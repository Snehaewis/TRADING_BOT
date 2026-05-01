# Binance Futures Testnet Trading Bot

## 📌 Overview

This is a Python-based CLI trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## 🚀 Features

* Place MARKET orders
* Place LIMIT orders
* Supports BUY and SELL
* CLI-based input using Click
* Logging of requests and responses
* Error handling and validation

## 🛠️ Tech Stack

* Python 3.x
* python-binance
* click
* python-dotenv

## ⚙️ Setup Instructions

### 1. Clone repository

```bash
git clone <your-repo-link>
cd trading_bot
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add API keys

Create a `.env` file:

```
API_KEY=your_key
API_SECRET=your_secret
```

## ▶️ Usage

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.001 --price 80000
```

## 📄 Logs

Logs are stored in:

```
logs/app.log
```

## ⚠️ Assumptions

* Uses Binance Futures Testnet (USDT-M)
* No leverage configuration included
* Price validation based on market conditions

## ✅ Output

Displays:

* Order ID
* Status
* Executed Quantity

## 📌 Notes

Designed with modular architecture for scalability and future enhancements like strategy integration and risk management.
