from aiogram import F, Router
from lexicon import LEXICON
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.types.message import Message
help_router = Router()

# Этот хэндлер будет срабатывать на команду "/help"
# и отправлять пользователю сообщение со списком доступных команд в боте
@help_router.message(Command(commands='help'))
async def process_help_command(message: Message):
    await message.answer(LEXICON['/help'])
