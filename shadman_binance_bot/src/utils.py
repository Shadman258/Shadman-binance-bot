import logging, json, os, sys
from datetime import datetime
from decimal import Decimal

ALLOWED_SIDES = {"BUY", "SELL"}

class JsonFormatter(logging.Formatter):
    def format(self, record):
        base = {
            "ts": datetime.utcfromtimestamp(record.created).isoformat() + "Z",
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "funcName": record.funcName,
            "lineNo": record.lineno,
        }
        if record.exc_info:
            base["exc_info"] = self.formatException(record.exc_info)
        return json.dumps(base)

def setup_logger():
    log_path = os.path.expanduser("~/.trading_bot/bot.log")
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    logger = logging.getLogger("basic_bot")
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:
        fh = logging.FileHandler(log_path)
        fh.setLevel(logging.DEBUG)
        fh.setFormatter(JsonFormatter())
        sh = logging.StreamHandler(sys.stdout)
        sh.setLevel(logging.INFO)
        sh.setFormatter(logging.Formatter("%(message)s"))
        logger.addHandler(fh)
        logger.addHandler(sh)
    return logger

logger = setup_logger()

def validate_symbol(symbol: str) -> str:
    if not symbol:
        raise ValueError("symbol must be a non-empty string like 'BTCUSDT'")
    return symbol.upper()

def validate_quantity(qty: str) -> Decimal:
    d = Decimal(str(qty))
    if d <= 0:
        raise ValueError("quantity must be > 0")
    return d

def validate_price(price: str) -> Decimal:
    p = Decimal(str(price))
    if p <= 0:
        raise ValueError("price must be > 0")
    return p
