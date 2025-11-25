from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup,
                           KeyboardButton, ReplyKeyboardMarkup)
from aiogram.utils.keyboard import InlineKeyboardBuilder


yes_button = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="USD", callback_data="USD")],
    [InlineKeyboardButton(text="RUB", callback_data="RUB")],
    [InlineKeyboardButton(text="EUR", callback_data="EUR")]
])

yes_button_convert = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="USD", callback_data="USD")],
    [InlineKeyboardButton(text="RUB", callback_data="RUB")],
    [InlineKeyboardButton(text="EUR", callback_data="EUR")]
])



async def inline_list(lst):
    keyboard = InlineKeyboardBuilder()
    for currency in lst:
        keyboard.add(InlineKeyboardButton(text=currency, callback_data=currency))
    return keyboard.adjust().as_markup()
