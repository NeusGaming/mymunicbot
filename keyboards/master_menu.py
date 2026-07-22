from telebot import types



def master_menu():

    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )


    keyboard.add(
        "📅 Записи",
        "💅 Услуги"
    )


    keyboard.add(
        "📊 Статистика",
        "⚙️ Настройки"
    )


    return keyboard



def back_button():

    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )


    keyboard.add(
        types.KeyboardButton("⬅️ Назад")
    )


    return keyboard