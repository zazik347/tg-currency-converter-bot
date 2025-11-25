from dataclasses import dataclass
from environs import Env
from aiogram import F, Router, Bot

@dataclass
class TgBot:
    token: str            # Токен для доступа к телеграм-боту


@dataclass
class Config:
    tg_bot: TgBot

# Создаем функцию, которая будет читать файл .env и возвращать
# экземпляр класса Config с заполненными полями token
def load_config(path: str | None = None) -> Config:
    env = Env()
    env.read_env(path)
    return Config(tg_bot=TgBot(
                    token=env('BOT_TOKEN'),
    ))

config: Config = load_config()
bot = Bot(token=config.tg_bot.token)
