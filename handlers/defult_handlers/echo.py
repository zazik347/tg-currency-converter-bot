from aiogram import Router
from aiogram.types import Message
echo_router = Router()
# Этот хэндлер будет реагировать на любые сообщения пользователя,
# не предусмотренные логикой работы бота
@echo_router.message()
async def send_echo(message: Message):
    await message.answer(f'Я не понял! {message.text}')
