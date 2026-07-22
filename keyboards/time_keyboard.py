from telebot import types


def time_menu(times):

    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )


    for time in times:

        keyboard.add(
            types.KeyboardButton(time)
        )


    return keyboard