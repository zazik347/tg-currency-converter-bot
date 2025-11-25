from aiogram import F, Router
import api.general_reguest
import json_one.curses_json
from state.users_state import FSMRequestForm
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

convert_money = Router()

@convert_money.message(FSMRequestForm.rezult_convert)
async def convert_rezult(message: Message, state: FSMContext):
    if message.text.isdigit():
        await state.update_data(input_amount=message.text)
        data_rezult = await state.get_data()
        from_currency = str(data_rezult["choose_currency_from_convert"])
        to_currency = str(data_rezult["money_to_convert"])
        amount = data_rezult["input_amount"]
        response_from = api.general_reguest.request('GET', from_currency)
        response_to = api.general_reguest.request('GET', to_currency)
        cur_official_from = json_one.curses_json.get_money(response_from)
        cur_official_to = json_one.curses_json.get_money(response_to)
        if to_currency == "RUB":
            cur_official_to = float(cur_official_to / 100)
        result = float(cur_official_from) * float(amount) / float(cur_official_to)
        await message.answer(f'За {amount} {from_currency}, вы получите {result:.2f} {to_currency}')
    else:
        await message.answer("Введите пожалуйсто число")
    await state.clear()
