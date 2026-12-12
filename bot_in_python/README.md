# 🤖 Telegram Bot & Cloudflare Worker (`bot_in_python`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

این بخش شامل اسکریپت‌های ربات تلگرام با کتابخانه `pyTelegramBotAPI` (`telebot`) و پایگاه‌داده `SQLite` و همچنین یک نمونه کد Cloudflare Worker به زبان JavaScript برای مدیریت آلبوم‌های رسانه‌ای و پیش‌نویس‌ها در تلگرام است.

### فایل‌ها
- `bot1.py`: ربات تلگرام با منوی دکمه‌ای (`ReplyKeyboardMarkup` و `InlineKeyboardMarkup`) و اتصال به SQLite.
- `bot4.py`: خواندن توکن ربات از متغیر محیطی `BOT_TOKEN`.
- `config.example.py`: فایل نمونه برای تنظیم `API_token` (فایل واقعی `config.py` در `.gitignore` قرار دارد).
- `New Text Document.js`: اسکریپت Cloudflare Worker برای مدیریت `media_group`، ذخیره پیش‌نویس و تایید/لغو پیام‌ها.

### پیش‌نیازها و اجرا
```bash
pip install pyTelegramBotAPI
# تنظیم توکن در متغیر محیطی یا کپی کردن config.example.py به config.py
set BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
python bot1.py
```

---

## 📌 English Description

This section contains Telegram bot scripts built with `pyTelegramBotAPI` (`telebot`) and `SQLite`, plus a Cloudflare Worker JavaScript snippet for handling Telegram media groups and message drafts.

### Files
- `bot1.py`: Telegram bot featuring `ReplyKeyboardMarkup`, `InlineKeyboardMarkup`, and SQLite integration.
- `bot4.py`: Reads the bot token from the `BOT_TOKEN` environment variable.
- `config.example.py`: Template configuration file for `API_token` (`config.py` is excluded via `.gitignore`).
- `New Text Document.js`: Cloudflare Worker script for aggregating media groups, storing drafts, and handling callback confirmations.

### Setup & Run
```bash
pip install pyTelegramBotAPI
# Set BOT_TOKEN or copy config.example.py to config.py
export BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
python bot1.py
```
