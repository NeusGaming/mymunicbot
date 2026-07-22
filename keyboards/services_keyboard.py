from telebot import types


def services_keyboard(services):

    keyboard = types.InlineKeyboardMarkup()


    for service in services:

        keyboard.add(
            types.InlineKeyboardButton(
                f"{service.name} - {service.price}₽",
                callback_data=f"service_{service.id}"
            )
        )


    return keyboard