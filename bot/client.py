import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

class BinanceClient:
    def __init__(self):
        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API_KEY and API_SECRET must be set in .env file")

        self.client = Client(api_key, api_secret)
        self.client.API_URL = "https://testnet.binance.vision/api"

    def create_order(self, **params):
        return self.client.create_order(**params)
