from decimal import Decimal
from .utils import validate_symbol, validate_quantity, validate_price, ALLOWED_SIDES, logger

def place_limit(client, symbol: str, side: str, quantity: Decimal, price: Decimal, time_in_force: str = "GTC", reduce_only: bool = False):
    symbol = validate_symbol(symbol)
    if side not in ALLOWED_SIDES:
        raise ValueError("side must be BUY or SELL")
    p = float(price)
    qty = float(quantity)
    try:
        logger.info(f"Placing LIMIT order: {side} {symbol} {qty} @ {p}")
        res = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce=time_in_force,
            price=str(p),
            quantity=str(qty),
            reduceOnly=reduce_only
        )
        logger.debug("limit_order", {"symbol": symbol, "side": side, "qty": qty, "price": p, "response": res})
        return res
    except Exception as e:
        logger.error("limit_order_failed", {"error": str(e)})
        raise
