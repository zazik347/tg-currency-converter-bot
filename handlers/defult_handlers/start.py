from aiogram import F, Router, types
from aiogram.fsm.state import default_state
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.types import Message
from aiogram.utils import markdown
from aiogram.enums import ParseMode
from handlers.defult_handlers.admin import add_superadmin
from lexicon import LEXICON
from keyboards.replay.replay_keyboards import main_choice as kb
from keyboards.iline.currency_selection import yes_button, yes_button_convert
import database.request as rq
from aiogram.fsm.context import FSMContext
from state.users_state import FSMRequestForm
user_router = Router()

#Этот хэндлер будет срабатывать на команду "/start"
@user_router.message(CommandStart(), StateFilter(default_state))
async def process_start_command(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(text=f'Привет, {markdown.hbold(message.from_user.full_name)}',
                         parse_mode=ParseMode.HTML,
                         reply_markup=kb)
    await message.answer(LEXICON['/start'])
    await rq.set_user(message.from_user.id, message.from_user.first_name, message.from_user.last_name)
    await add_superadmin(message.from_user.id, message.from_user.first_name)

@user_router.message(F.text=="Да")
async def choice_yes(message: Message, state: FSMContext):
    await state.set_state(FSMRequestForm.choose_money)
    await message.answer("Выберите валюту", reply_markup=yes_button)

@user_router.message(F.text=="Нет")
async def choice_no(message: Message):
    await message.answer("ЖАЛЬ")

@user_router.message(F.text=="Конвертировать валюту")
async def choice_convert(message: Message, state: FSMContext):
    await state.set_state(FSMRequestForm.choose_money_from_convert)
    await message.answer("Выберите валюту для конвертации", reply_markup=yes_button_convert)
