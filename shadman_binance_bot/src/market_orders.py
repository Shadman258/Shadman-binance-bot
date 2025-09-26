from decimal import Decimal
from .utils import validate_symbol, validate_quantity, ALLOWED_SIDES, logger

def place_market(client, symbol: str, side: str, quantity: Decimal, reduce_only: bool = False):
    symbol = validate_symbol(symbol)
    if side not in ALLOWED_SIDES:
        raise ValueError("side must be BUY or SELL")
    qty = float(quantity)
    try:
        logger.info(f"Placing MARKET order: {side} {symbol} {qty}")
        res = client.futures_create_order(symbol=symbol, side=side, type="MARKET", quantity=qty, reduceOnly=reduce_only)
        logger.debug("market_order", {"symbol": symbol, "side": side, "qty": qty, "response": res})
        return res
    except Exception as e:
        logger.error("market_order_failed", {"error": str(e)})
        raise
