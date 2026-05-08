# Binance Futures Testnet Trading Bot

A simplified CLI-based Python trading bot that places orders on the Binance Futures Testnet (USDT-M).

## Features
- Place **MARKET**, **LIMIT**, and **STOP_MARKET** orders.
- Supports both **BUY** and **SELL** sides.
- Enhanced CLI user experience with input validation using `click`.
- Structured application design separating API client, order logic, validation, and CLI layers.
- Comprehensive rotating file logging system for API requests, responses, and errors.

## Project Structure
```text
C:\Code\primetradeai_py\
│
├── bot/
│   ├── __init__.py
│   ├── client.py        # Binance client wrapper pointing to Testnet
│   ├── orders.py        # Order placement logic
│   ├── validators.py    # CLI input validators
│   └── logging_config.py# Rotating file logging configuration
│
├── cli.py               # CLI entry point using Click
├── requirements.txt     # Dependencies
├── .env.example         # Template for environment variables
└── README.md            # This documentation
```

## Setup Instructions

1. **Clone or Extract the Repository:**
   Navigate to the project root directory.

2. **Create a Virtual Environment (Optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Credentials:**
   - Register and activate a [Binance Futures Testnet](https://testnet.binancefuture.com/) account.
   - Generate API credentials.
   - Copy `.env.example` to `.env`.
   - Open `.env` and fill in your Testnet API Key and Secret:
     ```env
     BINANCE_TESTNET_API_KEY=your_api_key_here
     BINANCE_TESTNET_API_SECRET=your_api_secret_here
     ```

## How to Run Examples

Use the CLI script `cli.py` to place orders. You can use the `--help` flag for more information:
```bash
python cli.py trade --help
```

### 1. Place a Market Order
Buy 0.01 BTCUSDT at the current market price:
```bash
python cli.py trade --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### 2. Place a Limit Order
Sell 0.05 ETHUSDT at a specific limit price (e.g., 3000):
```bash
python cli.py trade --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.05 --price 3000
```

### 3. Place a Stop Market Order (Bonus Feature)
Buy 0.01 BTCUSDT when the price reaches a specific stop price (e.g., 65000):
```bash
python cli.py trade --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.01 --price 65000
```

## Logs

Logs are automatically stored in the `logs/trading_bot.log` file within the project directory. The logger uses a rotating file handler that keeps the log size manageable (max 5MB, up to 2 backups). Check the log file for detailed request payloads, API responses, and any errors encountered during order execution.
