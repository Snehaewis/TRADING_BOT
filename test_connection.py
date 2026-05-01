from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

client = Client(
    api_key=os.getenv("API_KEY"),
    api_secret=os.getenv("API_SECRET"),
    testnet=True
)

try:
    balance = client.futures_account_balance()
    print("✅ Connected Successfully!")
    print(balance)

except Exception as e:
    print("❌ Error:", e)
