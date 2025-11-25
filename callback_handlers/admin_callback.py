from aiogram import F, Router, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
import handlers
from handlers.defult_handlers.admin import process_add_admin, admins
import database.request as rq
from config_data.config import bot


admin_callback = Router()


@admin_callback.callback_query(F.data == 'yes_admin')
async def yes_admin(callback: CallbackQuery, state: FSMContext):
    await callback.answer('Запрос отправлен', show_alert=True)
    user_id = callback.from_user.id
    user_name = callback.from_user.first_name
    await process_add_admin(user_id=user_id, user_name=user_name, status='waiting')


@admin_callback.callback_query(F.data == 'no_admin')
async def yes_admin(callback: CallbackQuery):
    await callback.message.answer('Всего хорошего')


#Обработчик подтверждения добавления администратора
@admin_callback.callback_query(F.data == 'yes_add_admin')
async def confirm_admin(callback: CallbackQuery):
    users_wait_admin = await rq.get_waiting()
    for user in users_wait_admin:
        user_update = await rq.update(user)
        admins.append(user_update.user_id)
        # print(user_update.user_id, user_update.user_name, user_update.status)
        await rq.set_admin(user_update.user_id, user_update.user_name, user_update.status)
        await bot.send_message(user_update.user_id, 'Вы успешно добавлены в качестве администратора')
        await callback.answer()
        await rq.delete(user_update)

@admin_callback.callback_query(F.data == 'no_add_admin')
async def yes_admin(callback: CallbackQuery):
    await callback.answer('Добавление администратора отменено.')
