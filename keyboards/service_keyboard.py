from telebot import types
from database.services import SERVICES


def service_menu():

    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    for service in SERVICES:
        keyboard.add(
            types.KeyboardButton(service)
        )

    return keyboard