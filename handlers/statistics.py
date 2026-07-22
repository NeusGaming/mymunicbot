def register_statistics(bot):


    @bot.message_handler(
        func=lambda message:
        message.text == "📊 Статистика"
    )
    def stats(message):


        bot.send_message(
            message.chat.id,

            "📊 Статистика\n\n"
            "Всего клиентов: 0\n"
            "Доход: 0₽"
        )