import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        crypto = requests.get(
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
        ).json()

        btc = crypto["bitcoin"]["usd"]
        eth = crypto["ethereum"]["usd"]

        msg = f"""
📊 Live Market

₿ Bitcoin: ${btc:,}
♦️ Ethereum: ${eth:,}

⚠️ Gold, Silver and Brent Oil will be added later.
"""
        await update.message.reply_text(msg)

    except Exception as e:
        await update.message.reply_text(str(e))

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("price", price))

print("Bot started...")
app.run_polling()
