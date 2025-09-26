Binance Futures Trading Bot (Testnet)

A simplified CLI-based trading bot for Binance USDT-M Futures Testnet, built with Python.
Supports Market and Limit orders with logging, error handling, and a clean modular structure.
Bonus features include OCO and TWAP strategies.

🚀 Features

Place Market and Limit orders (Buy/Sell).

Modular design (market_orders.py, limit_orders.py, advanced/).

Input validation for symbol, quantity, and price.

Structured logging (bot.log) for API calls, executions, and errors.

Works with Binance Futures Testnet: https://testnet.binancefuture.com
.

Bonus: OCO orders and TWAP strategy included.

📂 Project Structure
[project_root]/
│
├── /src/
│   ├── market_orders.py       # Market order logic
│   ├── limit_orders.py        # Limit order logic
│   ├── advanced/
│   │   ├── oco.py             # OCO strategy
│   │   └── twap.py            # TWAP strategy
│   └── main.py                # CLI entry point
│
├── bot.log                    # Logs (API calls, errors, executions)
├── report.pdf                 # Analysis & screenshots
└── README.md                  # This file

⚙️ Installation
# Clone repository
git clone https://github.com/your-username/binance-futures-bot.git
cd binance-futures-bot

# Create virtual environment
python3 -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows

# Install dependencies
pip install -r requirements.txt


Create a config.json file inside project root:

{
  "API_KEY": "your_api_key",
  "API_SECRET": "your_api_secret"
}

▶️ Usage

Run the CLI:

python src/main.py


Example commands inside CLI:

> market BTCUSDT BUY 0.01
> limit BTCUSDT SELL 0.02 27000

📝 Logging

All requests, responses, and errors are logged in bot.log in structured JSON format.

🔒 Safety Disclaimer

This bot is for educational purposes and runs only on the Binance Futures Testnet.
Do not use on a live trading account without full understanding of risks.

📖 Report

See report.pdf for analysis, explanations, and screenshots.
