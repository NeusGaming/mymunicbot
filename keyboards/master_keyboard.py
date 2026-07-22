from telebot import types


def master_menu():

    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )


    keyboard.add(
        "📅 Записи",
        "🕒 Расписание"
    )


    keyboard.add(
        "💅 Услуги",
        "📊 Статистика"
    )


    keyboard.add(
        "⚙️ Настройки"
    )


    return keyboard