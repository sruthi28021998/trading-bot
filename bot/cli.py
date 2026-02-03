import argparse
import os
from dotenv import load_dotenv
from bot.client import BinanceTestnetClient
from bot.validators import validate_order_params
from bot.logging_config import setup_logging

load_dotenv()

def main():
    setup_logging()
    parser = argparse.ArgumentParser(description="Binance Futures Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--qty", type=float, required=True)
    parser.add_argument("--price", type=float)
    
    args = parser.parse_args()
    validate_order_params(args.symbol, args.side, args.type, args.qty, args.price)

    client = BinanceTestnetClient(os.getenv("BINANCE_API_KEY"), os.getenv("BINANCE_API_SECRET"))

    try:
        res = client.place_order(args.symbol, args.side, args.type, args.qty, args.price)
        print(f"✅ Success! Order ID: {res['orderId']} | Status: {res['status']}")
    except Exception as e:
        print(f"💥 Failed: {e}")

if __name__ == "__main__":
    main()