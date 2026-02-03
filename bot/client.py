from binance.client import Client
from binance.exceptions import BinanceAPIException
import logging

class BinanceTestnetClient:
    def __init__(self, api_key, api_secret):
       
        self.client = Client(api_key, api_secret, testnet=True)
        self.logger = logging.getLogger("trading_bot")

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity
            }
            if order_type.upper() == "LIMIT":
                params.update({"price": str(price), "timeInForce": "GTC"})

            self.logger.info(f"Request: {params}")
            response = self.client.futures_create_order(**params)
            self.logger.info(f"Response: {response}")
            return response
        except BinanceAPIException as e:
            self.logger.error(f"API Error: {e.message}")
            raise e