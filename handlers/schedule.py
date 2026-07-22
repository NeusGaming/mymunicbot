from database.schedule_queries import (
    get_schedule,
    add_schedule
)



def register_schedule(bot):


    waiting_day = {}
    waiting_start = {}
    waiting_end = {}



    @bot.message_handler(
        func=lambda message:
        message.text == "🕒 Расписание"
    )
    def show_schedule(message):


        data = get_schedule()


        if not data:

            bot.send_message(
                message.chat.id,
                "🕒 Расписание пустое\n\n"
                "Введите день недели"
            )


            waiting_day[
                message.chat.id
            ] = True


            return



        text = "🕒 Расписание:\n\n"


        for item in data:

            text += (
                f"{item.day}\n"
                f"{item.start_time} - "
                f"{item.end_time}\n\n"
            )


        bot.send_message(
            message.chat.id,
            text
        )



    @bot.message_handler(
        func=lambda message:
        message.chat.id in waiting_day
    )
    def get_day(message):


        waiting_day.pop(
            message.chat.id
        )


        waiting_start[
            message.chat.id
        ] = message.text


        bot.send_message(
            message.chat.id,
            "Введите начало работы\n"
            "Например: 09:00"
        )



    @bot.message_handler(
        func=lambda message:
        message.chat.id in waiting_start
    )
    def get_start(message):


        start = message.text


        waiting_start.pop(
            message.chat.id
        )


        waiting_end[
            message.chat.id
        ] = start


        bot.send_message(
            message.chat.id,
            "Введите конец работы\n"
            "Например: 18:00"
        )



    @bot.message_handler(
        func=lambda message:
        message.chat.id in waiting_end
    )
    def get_end(message):


        start = waiting_end.pop(
            message.chat.id
        )


        day = "Понедельник"


        add_schedule(
            day,
            start,
            message.text
        )


        bot.send_message(
            message.chat.id,
            "✅ Расписание сохранено"
        )