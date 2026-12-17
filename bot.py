
import os
import logging
import threading

from flask import Flask, jsonify
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("BOT_TOKEN")
PORT = int(os.getenv("PORT", "8080"))

if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable is required")

web_app = Flask(__name__)
bot_running = False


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


async def bot_started(application):
    global bot_running
    bot_running = True
    logger.info("Telegram bot started successfully")


async def bot_stopped(application):
    global bot_running
    bot_running = False
    logger.info("Telegram bot stopped")


def run_bot():
    global bot_running

    try:
        telegram_app = (
            Application.builder()
            .token(TOKEN)
            .post_init(bot_started)
            .post_shutdown(bot_stopped)
            .build()
        )

        telegram_app.add_handler(CommandHandler("start", start))
        telegram_app.add_handler(CommandHandler("help", help_command))

        telegram_app.run_polling(stop_signals=None)

    except Exception:
        logger.exception("Telegram bot failed")

    finally:
        bot_running = False


@web_app.route("/")
def index():
    return jsonify({
        "service": "Voice Music Pro",
        "status": "running",
        "bot_running": bot_running
    })


@web_app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "bot_running": bot_running
    })


def main():
    bot_thread = threading.Thread(target=run_bot, daemon=True)
    bot_thread.start()

    logger.info("Starting web server on port %s", PORT)
    web_app.run(host="0.0.0.0", port=PORT, debug=False)


if __name__ == "__main__":
    main()
