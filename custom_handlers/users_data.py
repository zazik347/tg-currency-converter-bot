from aiogram import F, Router
import api.general_reguest
import json_one.curses_json
from state.users_state import FSMRequestForm
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

change_money = Router()

@change_money.message(FSMRequestForm.change_currency)
async def change_currency(message: Message, state: FSMContext):
    if message.text.isdigit():
        await state.update_data(count=message.text)
        data = await state.get_data()
        input_data = str(data["choose_currency"])
        response = api.general_reguest.request('GET', input_data)
        cur_officialRate = json_one.curses_json.get_money(response)
        if input_data == "RUB":
            cur_officialRate = cur_officialRate / 100
        result = cur_officialRate * int(message.text)
        await message.answer(f'За {data["count"]} {input_data}, за получите {result:.2f} беллоруcских рублей')
    else:
        await message.answer("Введите пожалуйсто число")
    await state.clear()
