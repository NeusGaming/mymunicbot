from telebot import types



def service_control(service_id):

    keyboard = types.InlineKeyboardMarkup()


    keyboard.add(
        types.InlineKeyboardButton(
            "✏️ Цена",
            callback_data=f"edit_{service_id}"
        ),

        types.InlineKeyboardButton(
            "🗑 Удалить",
            callback_data=f"delete_{service_id}"
        )
    )


    return keyboard



def add_service_button():

    keyboard = types.InlineKeyboardMarkup()


    keyboard.add(
        types.InlineKeyboardButton(
            "➕ Добавить услугу",
            callback_data="add_service"
        )
    )


    return keyboard