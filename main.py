from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

# replace YOUR_BOT_TOKEN with the token you got from BotFather
TOKEN = "8224574166:AAHra2sNmUyjCrZVdF5fABLJso3vA_VtzSQ"

# folder link for "Join All" (Replace with your actual folder invite link)
JOIN_ALL_URL = "https://t.me/addlist/QdTdp35J9-I5ODRk"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # path to your banner image
    photo_path = "download.png"
    
    keyboard = [
        [InlineKeyboardButton("💼 Services", url="https://t.me/+hrrYLJjAs9piYmNh")],
        [InlineKeyboardButton("⭐ Reviews", url="https://t.me/+qT2c4Sktguo2OGUx")],
        [InlineKeyboardButton("⌚ Watches", url="https://t.me/+dOHZBGJ6JRg2ZjFh")],
        [InlineKeyboardButton("🚀 JOIN ALL CHANNELS 🚀", url=JOIN_ALL_URL)]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = (
        "<b>Welcome to SCORVIONE Gateway</b> 👋\n\n"
        "<i>Use your crypto to get access to the luxury you deserve.</i>\n\n"
        "Select an option below to explore our services, read reviews, or browse our exclusive collection.\n\n"
        "<b>Click 'JOIN ALL' to add all our channels to your Telegram folder!</b>"
    )

    if os.path.exists(photo_path):
        await update.message.reply_photo(
            photo=open(photo_path, 'rb'),
            caption=welcome_text,
            reply_markup=reply_markup,
            parse_mode='HTML'
        )
    else:
        await update.message.reply_text(
            text=welcome_text,
            reply_markup=reply_markup,
            parse_mode='HTML'
        )

if __name__ == "__main__":
    from keep_alive import keep_alive
    keep_alive()
    
    print("Bot starting...")
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("Bot is running. Press Ctrl+C to stop.")
    app.run_polling()
