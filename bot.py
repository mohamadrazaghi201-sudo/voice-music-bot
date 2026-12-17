
import os
import logging
import threading

from flask import Flask, jsonify
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("BOT_TOKEN")
PORT = int(os.getenv("PORT", "8080"))

if not TOKEN:
    raise ValueError("BOT_TOKEN تنظیم نشده است")

web_app = Flask(__name__)
bot_running = False


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! 🎵 به Voice Music Pro خوش آمدی.\n"
        "برای درخواست آهنگ بنویس:\n"
        "پخش شادمهر"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "برای درخواست آهنگ بنویس:\nپخش نام خواننده یا آهنگ"
    )


async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text.strip()

    if message.startswith("پخش "):
        song = message[4:].strip()

        if not song:
            await update.message.reply_text("اسم آهنگ را هم بنویس 🎵")
            return

        await update.message.reply_text(
            f"درخواست آهنگ «{song}» دریافت شد. 🎧\n"
            "موتور پخش ویس‌چت هنوز نصب و راه‌اندازی نشده است."
        )


async def bot_started(application):
    global bot_running
    bot_running = True
    logger.info("Bot started")


def run_bot():
    global bot_running
    try:
        app = Application.builder().token(TOKEN).post_init(bot_started).build()
        app.add_handler(CommandHandler("start", start))
        app.add_handler(CommandHandler("help", help_command))
        app.add_handler(
            MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler)
        )
        app.run_polling(stop_signals=None)
    except Exception:
        logger.exception("Bot failed")
    finally:
        bot_running = False


@web_app.route("/")
def index():
    return jsonify({"service": "Voice Music Pro", "status": "running"})


@web_app.route("/health")
def health():
    return jsonify({"status": "healthy", "bot_running": bot_running})


if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    web_app.run(host="0.0.0.0", port=PORT)
