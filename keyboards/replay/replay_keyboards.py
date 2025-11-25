from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_choice = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Да")],
    [KeyboardButton(text="Нет")],
    [KeyboardButton(text="Конвертировать валюту")]
], resize_keyboard=True, one_time_keyboard=True,
input_field_placeholder="Сделайте выбор")
