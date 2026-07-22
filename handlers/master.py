from keyboards.master_menu import master_menu



def register_master(bot):


    @bot.message_handler(
        commands=["master"]
    )
    def open_master(message):

        bot.send_message(
            message.chat.id,
            "Панель мастера:",
            reply_markup=master_menu()
        )