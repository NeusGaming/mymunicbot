from telebot import types


def cancel_button(booking_id):

    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(
            "❌ Отменить запись",
            callback_data=f"cancel_booking_{booking_id}"
        )
    )

    return keyboard