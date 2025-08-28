import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import requests

# Apna Bot Token yahan dalo
BOT_TOKEN = "8200746727:AAGPCX8C21qapstcdGXwBKptXHHJs5TzqM8"

logging.basicConfig(level=logging.INFO)

# Ye function tab chalega jab koi msg bhejega
async def anime_search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text  # user ka text
    url = f"https://api.jikan.moe/v4/anime?q={query}&limit=1"
    response = requests.get(url).json()

    if "data" in response and response["data"]:
        anime = response["data"][0]
        title = anime["title"]
        url = anime["url"]
        await update.message.reply_text(f"✨ {title}\n🔗 {url}")
    else:
        await update.message.reply_text("❌ Anime nahi mila.")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Har message par ye chalega
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, anime_search))

    app.run_polling()

if name == "main":
    main()
