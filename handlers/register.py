from database.users import find_user, save_user


waiting_name = {}
waiting_phone = {}



def register_registration(bot):


    @bot.message_handler(commands=["start"])
    def start(message):

        user = find_user(
            message.chat.id
        )


        if user:

            return


        waiting_name[
            message.chat.id
        ] = True


        bot.send_message(
            message.chat.id,
            "👋 Как вас зовут?"
        )



    @bot.message_handler(
        func=lambda m:
        m.chat.id in waiting_name
    )
    def get_name(message):

        waiting_name.pop(
            message.chat.id
        )


        waiting_phone[
            message.chat.id
        ] = message.text


        bot.send_message(
            message.chat.id,
            "📞 Напишите номер телефона"
        )



    @bot.message_handler(
        func=lambda m:
        m.chat.id in waiting_phone
    )
    def get_phone(message):

        name = waiting_phone.pop(
            message.chat.id
        )


        save_user(
            message.chat.id,
            name,
            message.text
        )


        bot.send_message(
            message.chat.id,
            "✅ Регистрация завершена!"
        )