from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup,
                           KeyboardButton, ReplyKeyboardMarkup)

yes_button = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="ДА", callback_data="yes_admin")],
    [InlineKeyboardButton(text="Нет", callback_data="no_admin")]
])

admin_button = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="ДА", callback_data="yes_add_admin")],
    [InlineKeyboardButton(text="Нет", callback_data="no_add_admin")]
])
