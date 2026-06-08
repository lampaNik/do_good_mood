# DoGoodMoodTgBot

DoGoodMoodTgBot is a small Telegram bot that helps lift the user's mood with warm messages, simple conversation flows, and a way to send thanks or feedback to the author.

## Features

- `/start` shows the command list and a short welcome message.
- `/help` sends supportive text and accepts one free-form reply from the user.
- `/introduce` starts a short introduction dialog.
- `/up_my_mood` sends a random mood-lifting phrase from a local JSON file.
- `/thanks` forwards the user's message to the configured author chat.
- Bot command usage is logged to a local SQLite database without storing Telegram IDs or free-form user messages.

## Tech Stack

- Python 3.12
- python-telegram-bot
- python-dotenv
- SQLAlchemy
- SQLite

## Project Structure

```text
.
├── db_using/              # SQLite initialization and log writes
├── configuration/         # App settings, bot speech settings, and long speech files
│   └── speech/            # Long bot replies in Markdown files
├── handlers/              # Telegram command and conversation handlers
├── utils/                 # Shared helpers
├── main.py                # Bot entry point
├── requirements.txt       # Runtime dependencies
└── .env.example           # Environment variable template
```

## Local Run

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env` from the example and fill in your values:

```bash
cp .env.example .env
```

Required variables:

- `API_TOKEN` - Telegram bot token from BotFather.
- `ENDPOINT_ID` - chat ID where `/thanks` messages are forwarded.

Start the bot:

```bash
python main.py
```

The SQLite database is created automatically at `db_using/up_mood.db` on first run.

Runtime settings such as database and environment variable names are stored in `configuration/app_settings.json`.
Short bot replies and mood phrases are stored in `configuration/bot_speech_settings.json`.
Long bot replies are stored as Markdown files in `configuration/speech/` and linked from `bot_speech_settings.json`.

## Notes

Local secrets, virtual environments, IDE files, caches, and the SQLite database are intentionally ignored by git.
