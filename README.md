# 🪙 Telegram Currency Converter Bot

Простой и удобный Telegram-бот для конвертации валют с использованием `aiogram 3`, FSM и инлайн-клавиатур.

## 🚀 Функционал
- Выбор валюты из списка (USD, EUR, RUB и др.)
- Конвертация суммы в выбранную валюту
- Удобные инлайн-кнопки с динамическим обновлением
- FSM для управления состоянием пользователя
- Хранение данных в SQLite

## 📸 Скриншот (пример)
> *Вставьте скриншот диалога с ботом (можно позже)*

## 🛠 Технологии
- Python 3.10+
- [aiogram 3](https://docs.aiogram.dev) — асинхронный фреймворк для Telegram
- SQLite — локальная база данных
- FSM (Finite State Machine) — управление состояниями
- Inline Keyboard — интерактивные кнопки

## 📦 Установка и запуск

1. Клонируйте репозиторий:
bash
   git clone https://github.com/zazik347/tg-currency-converter-bot.git
   cd tg-currency-converter-bot
2. Создайте виртуальное окружение и установите зависимости:
bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # или
   venv\Scripts\activate     # Windows

   pip install -r requirements.txt
3. Создайте `.env` файл в корне и добавьте токен бота:
env
   BOT_TOKEN=ваш_токен_от_BotFather
4. Запустите бота:
bash
   python main.py

## 📄 Лицензия
Проект открытый — можете использовать и дорабатывать.
