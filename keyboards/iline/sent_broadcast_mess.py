from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup,
                           KeyboardButton, ReplyKeyboardMarkup)

sent_mess = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Отправить сообщение", callback_data="sent_now")],
    [InlineKeyboardButton(text="Отмена", callback_data="cancel")],
])
