from aiogram import F, Router, Bot
from config_data.config import Config, load_config
from lexicon import LEXICON
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.filters.state import State, StatesGroup
from aiogram.types import Message
from keyboards.iline.admin_kb import yes_button, admin_button
from state.users_state import FSMRequestForm
from aiogram.fsm.context import FSMContext
import database.request as rq
from database.models import Admin
admin = Router()

config: Config = load_config()
bot = Bot(token=config.tg_bot.token)

# Список администраторов и суперадминистраторов
admins = [1317173552]  # Замените на ID ваших администраторов
super_admins = [1317173552]  # Замените на ID ваших суперадминистраторов

# Проверка, является ли пользователь администратором или суперадминистратором
def is_admin_or_super_admin(user_id):
    return user_id in admins or user_id in super_admins

@admin.message(Command(commands='admin'))
async def admin_command(message: Message, state: FSMContext):
    if is_admin_or_super_admin(message.from_user.id):
        await rq.set_admin(message.from_user.id, message.from_user.first_name, status='admin')
        await message.answer('Вы вошли как администратора')
    else:
        await message.answer('У вас нет прав администратора.')
        await message.answer(LEXICON['/admin'], reply_markup=yes_button)

async def process_add_admin(user_id, user_name, status):
    if user_id not in admins:
        await rq.set_status(user_id, user_name, status=status)
        super_admins = await rq.get_superadmin()
        for super in super_admins:
            await bot.send_message(super, f'Пользователь {user_name} просит добавить его в качестве администратора?',
                         reply_markup=admin_button)

async def add_superadmin(message: Message, user_name):
    if message == super_admins[0]:
        await rq.set_superadmin(message, user_name, status='superadmin')




