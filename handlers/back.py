from keyboards.client_menu import client_menu
from keyboards.master_menu import master_menu

from config import MASTER_ID



def register_back(bot):


    @bot.message_handler(
        func=lambda message: message.text == "⬅️ Назад"
    )
    def back_handler(message):

        chat_id = message.chat.id


        # очищаем ожидающие действия
        bot.clear_step_handler_by_chat_id(
            chat_id
        )


        # если мастер
        if chat_id == MASTER_ID:

            bot.send_message(
                chat_id,
                "⚙️ Меню мастера:",
                reply_markup=master_menu()
            )


        # если клиент
        else:

            bot.send_message(
                chat_id,
                "🏠 Главное меню:",
                reply_markup=client_menu()
            )