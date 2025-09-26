import argparse, json, sys
from .utils import validate_quantity, validate_price, logger
from .market_orders import place_market
from .limit_orders import place_limit
from .advanced.twap import place_twap
try:
    from binance.client import Client
except Exception:
    Client = None

def create_client(api_key, api_secret, testnet=True):
    if Client is None:
        raise RuntimeError("python-binance not installed")
    client = Client(api_key, api_secret)
    if testnet:
        client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    return client

def build_parser():
    p = argparse.ArgumentParser("basic_bot")
    sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("market")
    m.add_argument("--symbol", required=True)
    m.add_argument("--side", required=True)
    m.add_argument("--quantity", required=True)

    l = sub.add_parser("limit")
    l.add_argument("--symbol", required=True)
    l.add_argument("--side", required=True)
    l.add_argument("--quantity", required=True)
    l.add_argument("--price", required=True)

    t = sub.add_parser("twap")
    t.add_argument("--symbol", required=True)
    t.add_argument("--side", required=True)
    t.add_argument("--quantity", required=True)
    t.add_argument("--slices", type=int, default=2)
    t.add_argument("--interval", type=int, default=5)
    return p

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    # For demo: require env vars for keys
    import os
    api_key = os.environ.get("BINANCE_API_KEY")
    api_secret = os.environ.get("BINANCE_API_SECRET")
    if not api_key or not api_secret:
        print("Missing API keys", file=sys.stderr)
        sys.exit(1)

    client = create_client(api_key, api_secret, testnet=True)

    if args.cmd == "market":
        qty = validate_quantity(args.quantity)
        resp = place_market(client, args.symbol, args.side.upper(), qty)
        print(json.dumps(resp, indent=2))
    elif args.cmd == "limit":
        qty = validate_quantity(args.quantity)
        price = validate_price(args.price)
        resp = place_limit(client, args.symbol, args.side.upper(), qty, price)
        print(json.dumps(resp, indent=2))
    elif args.cmd == "twap":
        qty = validate_quantity(args.quantity)
        place_twap(client, args.symbol, args.side.upper(), qty, args.slices, args.interval)

if __name__ == "__main__":
    main()
