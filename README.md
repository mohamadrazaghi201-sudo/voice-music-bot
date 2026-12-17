# voice-music-bot
Telegram Voice Music Bot

import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! 🎵 به ربات Voice Music Pro خوش آمدی."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "دستورات ربات:\n"
        "/start - شروع\n"
        "/help - راهنما\n"
        "به‌زودی پخش موسیقی فعال می‌شود! 🎧"
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
