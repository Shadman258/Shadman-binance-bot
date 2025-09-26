import time
from decimal import Decimal
from . import logger

# Simple TWAP: splits quantity into N slices executed every interval seconds
def place_twap(client, symbol, side, total_qty: Decimal, slices: int, interval: int = 5):
    slice_qty = float(total_qty / slices)
    for i in range(slices):
        try:
            res = client.futures_create_order(symbol=symbol, side=side, type="MARKET", quantity=slice_qty)
            logger.info(f"TWAP slice {i+1}/{slices} executed", {"response": res})
            time.sleep(interval)
        except Exception as e:
            logger.error("twap_failed", {"error": str(e)})
            raise
