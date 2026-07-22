from telebot import types


def booking_actions(id):

    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(
            "✅ Выполнено",
            callback_data=f"done_{id}"
        )
    )

    keyboard.add(
        types.InlineKeyboardButton(
            "❌ Отменить",
            callback_data=f"cancel_{id}"
        )
    )

    return keyboard