# 🤖 FayyadBot — AI Telegram Chatbot

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![python-telegram-bot](https://img.shields.io/badge/python--telegram--bot-20%2B-blue)](https://python-telegram-bot.org/)
[![Model](https://img.shields.io/badge/Model-DialoGPT--medium-orange?logo=huggingface)](https://huggingface.co/microsoft/DialoGPT-medium)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

FayyadBot is an AI-powered Telegram chatbot built with [python-telegram-bot](https://python-telegram-bot.org/) and Microsoft's [DialoGPT](https://huggingface.co/microsoft/DialoGPT-medium). It maintains per-user conversation history, enabling contextual multi-turn dialogue entirely on CPU.

---

## ✨ Features

- 💬 **Conversational AI** — Powered by DialoGPT-medium for natural, context-aware responses
- 🧠 **Per-user memory** — Maintains independent conversation history for each user
- 🔒 **Secure token handling** — Bot token is read from an environment variable, never hard-coded
- ⚡ **Async architecture** — Built on `python-telegram-bot` v20+ with full `asyncio` support
- 🛡️ **Graceful error handling** — Friendly fallback messages on unexpected failures

---

## 📋 Prerequisites

| Requirement | Version |
|---|---|
| Python | 3.10 or higher |
| pip | latest |
| Telegram Bot Token | from [@BotFather](https://t.me/BotFather) |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Mo7amedfayyad/FayyadBot.git
cd FayyadBot
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set your Telegram Bot Token

```bash
# Linux / macOS
export TELEGRAM_BOT_TOKEN="your-bot-token-here"

# Windows (Command Prompt)
set TELEGRAM_BOT_TOKEN=your-bot-token-here

# Windows (PowerShell)
$env:TELEGRAM_BOT_TOKEN="your-bot-token-here"
```

> ⚠️ **Never commit your bot token to version control.**

### 5. Run the bot

```bash
python Homework9.py
```

---

## 🗂️ Project Structure

```
FayyadBot/
├── Homework9.py       # Main bot application
├── requirements.txt   # Python dependencies
├── .gitignore         # Files excluded from version control
└── README.md          # Project documentation
```

---

## 🤖 Bot Commands

| Command | Description |
|---|---|
| `/start` | Start or reset the conversation |
| `/help` | Show available commands |
| _(any text)_ | Chat with the AI |

---

## ⚙️ Configuration

| Environment Variable | Required | Description |
|---|---|---|
| `TELEGRAM_BOT_TOKEN` | ✅ Yes | Your Telegram bot API token |

---

## 🧩 How It Works

1. A user sends a message to the bot on Telegram.
2. The message is tokenized and appended to that user's conversation history.
3. The full history is fed to DialoGPT, which generates a context-aware reply.
4. The reply is decoded and sent back to the user.
5. The bot's reply is also added to history for the next turn.

---

## 📦 Dependencies

- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) — Telegram Bot API wrapper
- [transformers](https://github.com/huggingface/transformers) — Hugging Face Transformers (DialoGPT)
- [torch](https://pytorch.org/) — PyTorch inference backend

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 👤 Author

**Mohamed Fayyad**  
GitHub: [@Mo7amedfayyad](https://github.com/Mo7amedfayyad)
