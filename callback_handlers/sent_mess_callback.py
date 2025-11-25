from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from custom_handlers.message_to_users import broadcast_command
from state.users_state import FSMRequestForm
import handlers
from handlers.defult_handlers.admin import is_admin_or_super_admin
import database.request as rq

sent_mess_callback = Router()

@sent_mess_callback.callback_query(F.data == 'cancel')
async def cancel_sent(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text('Рассылка отменена')
    await state.clear()
    await callback.answer()

@sent_mess_callback.callback_query(F.data == 'sent_now')
async def start_sent(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    await callback.message.answer('Рассылка началась')
    await state.clear()
    await callback.answer()
    await broadcast_command(data['text_broadcast'])
