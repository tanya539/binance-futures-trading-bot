import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")


def get_client():
    if not API_KEY or not API_SECRET:
        raise Exception(
            "API Key or Secret not found. Please update your .env file."
        )

    client = Client(API_KEY, API_SECRET)

    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client