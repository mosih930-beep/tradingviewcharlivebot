import os
import requests

TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

crypto = requests.get(
    "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
).json()

btc = crypto["bitcoin"]["usd"]
eth = crypto["ethereum"]["usd"]

msg = f"""
📊 Live Market Update

₿ Bitcoin: ${btc:,}
♦️ Ethereum: ${eth:,}

⚠️ Gold, Silver and Brent Oil will be added later.
"""

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

requests.post(
    url,
    json={
        "chat_id": CHAT_ID,
        "text": msg
    }
)

print("Message sent.")
