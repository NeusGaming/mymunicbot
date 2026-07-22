from database.db import SessionLocal
from database.models import Booking

from services.time_check import is_future
from keyboards.client_actions import cancel_button



def register_client(bot):


    @bot.message_handler(
        func=lambda message:
        message.text == "📌 Мои записи"
    )
    def my_bookings(message):


        session = SessionLocal()


        bookings = session.query(
            Booking
        ).filter(
            Booking.user_id == message.chat.id
        ).all()


        session.close()


        active = []


        for booking in bookings:


            if booking.status == "active":


                try:

                    if is_future(
                        booking.date,
                        booking.time
                    ):

                        active.append(
                            booking
                        )

                except:

                    active.append(
                        booking
                    )



        if not active:


            bot.send_message(
                message.chat.id,
                "📋 Активных записей нет"
            )

            return



        for booking in active:


            text = (

                "📌 Ваша запись\n\n"

                f"💅 {booking.service_name}\n"

                f"💰 {booking.price}₽\n"

                f"📅 {booking.date}\n"

                f"🕒 {booking.time}"

            )


            bot.send_message(
                message.chat.id,
                text,
                reply_markup=
                cancel_button(
                    booking.id
                )
            )




    @bot.callback_query_handler(
        func=lambda call:
        call.data.startswith(
            "cancel_booking_"
        )
    )
    def cancel_booking(call):


        booking_id = int(
            call.data.split("_")[2]
        )


        session = SessionLocal()


        booking = session.query(
            Booking
        ).filter(
            Booking.id == booking_id
        ).first()



        if booking:

            booking.status = "cancelled"

            session.commit()



        session.close()



        bot.answer_callback_query(
            call.id,
            "Запись отменена"
        )


        bot.edit_message_text(
            "❌ Запись отменена",
            call.message.chat.id,
            call.message.id
        )