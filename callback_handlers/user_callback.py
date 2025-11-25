from aiogram import F, Router
from aiogram.filters import state, StateFilter
from aiogram.types import Message, CallbackQuery, callback_query
from config_data.config import bot
from state.users_state import FSMRequestForm
from aiogram.fsm.context import FSMContext
import keyboards.iline.currency_selection as kb
main_choice_router = Router()

@main_choice_router.callback_query(StateFilter(FSMRequestForm.choose_money), F.data.in_("EUR|RUB|USD|BYN"))
async def choose_currency(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.update_data(choose_currency=callback.data)
    await state.set_state(FSMRequestForm.change_currency)
    await callback.message.answer("Введите сумму для обмена:")


@main_choice_router.callback_query(StateFilter(FSMRequestForm.choose_money_from_convert), F.data.in_("EUR|RUB|USD"))
async def choose_money(callback: CallbackQuery, state: FSMContext):
    await state.update_data(choose_currency_from_convert=callback.data)
    list_money = ["EUR", "RUB", "USD"]
    if callback.data == "EUR":
        list_money.remove("EUR")
    elif callback.data == "RUB":
        list_money.remove("RUB")
    elif callback.data == "USD":
        list_money.remove("USD")
    await callback.message.answer('Выберите валюту в которую необходимо поменять',
                                  reply_markup=await kb.inline_list(list_money))
    await callback.answer()
    await state.set_state(FSMRequestForm.choose_money_to_convert)


@main_choice_router.callback_query(FSMRequestForm.choose_money_to_convert)
async def amount(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.answer("Введите сумму для обмена:")
    await state.update_data(money_to_convert=callback.data)
    await state.set_state(FSMRequestForm.rezult_convert)


