from telebot import types



def client_menu():

    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )


    keyboard.add(
        types.KeyboardButton("📅 Записаться"),
        types.KeyboardButton("📌 Мои записи")
    )


    keyboard.add(
        types.KeyboardButton("💎 Услуги"),
        types.KeyboardButton("📸 Работы")
    )


    keyboard.add(
        types.KeyboardButton("☎️ Контакты")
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