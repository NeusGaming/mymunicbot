from database.db import SessionLocal
from database.models import Booking



selected_dates = {}



def register_calendar(bot):


    @bot.callback_query_handler(
        func=lambda call:
        call.data.startswith("date_")
    )
    def choose_date(call):


        date = call.data.split("_")[1]


        selected_dates[
            call.message.chat.id
        ] = date


        keyboard = bot.types.InlineKeyboardMarkup()


        times = [
            "10:00",
            "11:00",
            "12:00",
            "14:00",
            "15:00",
            "16:00",
            "17:00"
        ]


        session = SessionLocal()


        busy = session.query(
            Booking
        ).filter(
            Booking.date == date,
            Booking.status == "active"
        ).all()


        session.close()



        busy_times = []


        for item in busy:

            busy_times.append(
                item.time
            )



        for time in times:


            if time not in busy_times:


                keyboard.add(
                    bot.types.InlineKeyboardButton(
                        time,
                        callback_data=f"time_{time}"
                    )
                )



        bot.send_message(
            call.message.chat.id,
            "🕒 Выберите время:",
            reply_markup=keyboard
        )