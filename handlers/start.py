from config import MASTER_ID
from keyboards.master_keyboard import master_menu
from keyboards.client_keyboard import client_menu


def register_start(bot):

    @bot.message_handler(commands=["start"])
    def start(message):

        user_id = message.from_user.id

        if user_id == MASTER_ID:

            bot.send_message(
                message.chat.id,
                "👑 Вы вошли как мастер",
                reply_markup=master_menu()
            )

        else:

            bot.send_message(
                message.chat.id,
                "💅 Добро пожаловать!",
                reply_markup=client_menu()
            )