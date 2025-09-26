# Binance Futures CLI Bot

## Setup
- Install dependencies: `pip install python-binance`
- Set API keys as environment variables:
  ```bash
  export BINANCE_API_KEY=yourkey
  export BINANCE_API_SECRET=yoursecret
  ```

## Usage
```bash
python -m src.main market --symbol BTCUSDT --side BUY --quantity 0.001
python -m src.main limit --symbol BTCUSDT --side SELL --quantity 0.001 --price 60000
python -m src.main twap --symbol BTCUSDT --side BUY --quantity 0.002 --slices 2 --interval 10
```
