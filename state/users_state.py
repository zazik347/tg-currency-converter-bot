from aiogram.filters.state import State, StatesGroup

class FSMRequestForm(StatesGroup):
    """
        Состояния для ввода данных пользователя.
        Экземпляры класса State - возможные состояния, в которых будет находиться бот при заполнении данных.
        Состояния диалога для получения:
        command:            команда которую ввел пользователь
        main_choice:        колбэк меню выбора
        usd:                состояние выбора баксов
        rub:                состояние выбора рублей
        eur:                состояние выбора эуро
        waiting_for_command:состояние ожидания команды

    """
    waiting_for_admin = State()
    command = State()
    main_choice = State()
    waiting_for_command = State()
    get_text = State()
    confirm = State()
    send_message = State()
    change_currency = State()
    choose_money = State()
    choose_money_to_convert = State()
    choose_money_from_convert = State()
    change_currency_to_convert = State()
    input_money_convert = State()
    rezult_convert = State()

