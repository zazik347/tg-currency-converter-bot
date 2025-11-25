import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from config_data.config import Config, load_config
from aiogram.fsm.storage.memory import MemoryStorage
from keyboards.main_menu import set_main_menu
from handlers.defult_handlers.start import user_router
from handlers.defult_handlers.help import help_router
from handlers.defult_handlers.echo import echo_router
from custom_handlers.convert_money import convert_money
from handlers.defult_handlers.cancel import cancel_router
from handlers.defult_handlers.broadcast import broadcast_router
from callback_handlers.sent_mess_callback import sent_mess_callback
from callback_handlers.user_callback import main_choice_router
from custom_handlers.users_data import change_money
from database.models import async_main
from handlers.defult_handlers.admin import admin
from callback_handlers.admin_callback import admin_callback
# Инициализируем логгер
logger = logging.getLogger(__name__)

# global bot
# Функция конфигурирования и запуска бота
async def main():
    # Конфигурируем логирование
    logging.basicConfig(
        level=logging.INFO,
        format='%(filename)s:%(lineno)d #%(levelname)-8s '
               '[%(asctime)s] - %(name)s - %(message)s')

    # Выводим в консоль информацию о начале запуска бота
    logger.info('Starting bot')
    # Инициализируем другие объекты (пул соединений с БД, кеш и т.п.)
    await async_main()
    # Загружаем конфиг в переменную config
    config: Config = load_config()

    # Инициализируем объект хранилища
    storage = MemoryStorage()

    # Инициализируем бот и диспетчер
    bot = Bot(token=config.tg_bot.token)
    dp = Dispatcher(storage=storage)

    # Настраиваем главное меню бота
    await set_main_menu(bot)

    # Регистриуем роутеры
    # logger.info('Подключаем роутеры')
    dp.include_router(help_router)
    dp.include_router(user_router)
    dp.include_router(main_choice_router)
    dp.include_router(change_money)
    dp.include_router(convert_money)
    dp.include_router(admin)
    dp.include_router(admin_callback)
    dp.include_router(broadcast_router)
    dp.include_router(sent_mess_callback)
    dp.include_router(cancel_router)
    dp.include_router(echo_router)



    # Пропускаем накопившиеся апдейты и запускаем polling
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exite")
