# SgWeatherAlert (Render-ready)

Telegram bot that shows Singapore real-time weather (rainfall, wind speed, wind direction) using data.gov.sg APIs.

## Deploy on Render (recommended)

1. Create a new **Web Service** on Render.
2. Connect this repository / upload the zip.
3. Render will detect `render.yaml` automatically (Blueprint). If not, use:
   - **Build command:** `pip install -r requirements.txt`
   - **Start command:** `python main.py`
4. Add an environment variable:
   - `TELEGRAM_BOT_TOKEN` = your bot token from BotFather

The service exposes `GET /` returning `OK` for health checks, while the bot runs in polling mode.

## Local run

```bash
export TELEGRAM_BOT_TOKEN="..."
python main.py
```

## Notes

- Polling is the simplest deployment model on Render. If you later want a webhook setup, you can convert the bot to webhook mode and point Telegram to your Render URL.
