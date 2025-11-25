from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

cancel_router = Router()


@cancel_router.message(Command(commands=["cancel"]))
@cancel_router.message(F.text.lower() == "отмена")
async def cmd_cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        text="Действие отменено"
    )
