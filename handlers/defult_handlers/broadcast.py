from aiogram import F, Router, types
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.types import Message
from keyboards.iline.sent_broadcast_mess import sent_mess
from aiogram.fsm.context import FSMContext
from state.users_state import FSMRequestForm
import database.request as rq

broadcast_router = Router()

#Этот хэндлер будет срабатывать на команду "/broadcast"
@broadcast_router.message(Command("broadcast"))
async def broadcast_mess(message: Message, state: FSMContext):
    await state.set_state(FSMRequestForm.get_text)
    await message.answer('Введите текст для рассылки:')


@broadcast_router.message(FSMRequestForm.get_text)
async def sent_message(message: Message, state: FSMContext):
    await state.update_data(text_broadcast=message.md_text)
    data_message = await state.get_data()
    await message.answer(f'Ваш текст: {data_message["text_broadcast"]}', reply_markup=sent_mess)

