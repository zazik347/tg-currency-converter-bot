from aiogram import Bot
import database.request as rq
from config_data.config import Config, load_config

config: Config = load_config()
bot = Bot(token=config.tg_bot.token)

async def broadcast_command(text:str):
    users = await rq.get_user()
    for user in users:
        await bot.send_message(user, text)

