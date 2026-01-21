#!/usr/bin/env python3
"""Singapore Weather Telegram Bot.

This repo was originally run on Replit. For Render, we run the Telegram bot in
polling mode **and** expose a tiny HTTP server on ``/`` so Render's web service
health checks pass.

Start command on Render: ``python main.py``
"""

from __future__ import annotations

import os
import threading

from flask import Flask


# ---- Render health check web server ---------------------------------------

app = Flask(__name__)


@app.get("/")
def home():
    return "OK"  # simple health check


def _run_web() -> None:
    """Run a small web server for Render health checks."""
    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)


def keep_alive() -> None:
    """Start the web server in a background thread."""
    threading.Thread(target=_run_web, daemon=True).start()


import logging
import asyncio
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters
from telegram import BotCommand
from src.config import BOT_TOKEN
from src.bot_handlers import (start_handler, help_handler, weather_handler,
                          rainfall_handler, wind_speed_handler,
                          wind_direction_handler, wind_handler,
                          stations_handler, error_handler, menu_handler,
                          callback_query_handler)

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Main function to run the bot"""
    logger.info("Starting Singapore Weather Bot...")

    # Validate bot token
    if not BOT_TOKEN or BOT_TOKEN.strip() == "":
        logger.error(
            "Bot token is missing or empty. Please set the TELEGRAM_BOT_TOKEN environment variable."
        )
        raise ValueError("Bot token is required to run the bot")

    # Create application
    application = Application.builder().token(BOT_TOKEN).build()

    # Add command handlers
    application.add_handler(CommandHandler("start", start_handler))
    application.add_handler(CommandHandler("help", help_handler))
    application.add_handler(CommandHandler("menu", menu_handler))
    application.add_handler(CommandHandler("weather", weather_handler))
    application.add_handler(CommandHandler("rainfall", rainfall_handler))
    application.add_handler(CommandHandler("windspeed", wind_speed_handler))
    application.add_handler(
        CommandHandler("winddirection", wind_direction_handler))
    application.add_handler(CommandHandler("wind", wind_handler))
    application.add_handler(CommandHandler("stations", stations_handler))

    # Add callback query handler for menu buttons
    application.add_handler(CallbackQueryHandler(callback_query_handler))

    # Add error handler
    application.add_error_handler(error_handler)

    # Add message handler for unknown commands
    application.add_handler(MessageHandler(filters.COMMAND, help_handler))

    logger.info("Bot handlers registered successfully")

    # Run the bot
    logger.info("Bot is running and polling for updates...")
    keep_alive()  # Restart health check server for published app
    application.run_polling(allowed_updates=["message", "callback_query"])


if __name__ == '__main__':
    main()
