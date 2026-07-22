from telebot import types

from database.db import SessionLocal
from database.models import Booking



def register_master_bookings(bot):


    # ==========================
    # СПИСОК ЗАПИСЕЙ МАСТЕРА
    # ==========================

    @bot.message_handler(
        func=lambda message:
        message.text == "📅 Записи"
    )
    def show_bookings(message):


        session = SessionLocal()


        bookings = session.query(
            Booking
        ).filter(
            Booking.status == "active"
        ).order_by(
            Booking.date,
            Booking.time
        ).all()


        session.close()



        if not bookings:

            bot.send_message(
                message.chat.id,
                "📅 Активных записей нет"
            )

            return



        current_date = None


        for booking in bookings:



            if booking.date != current_date:

                bot.send_message(
                    message.chat.id,
                    f"📅 {booking.date}"
                )

                current_date = booking.date



            username = booking.username



            text = (
                f"🕒 {booking.time}\n\n"

                f"👤 @{username}\n"

                f"☎️ {booking.phone}\n\n"

                f"💅 {booking.service}\n"

                f"💰 {booking.price}₽"
            )



            keyboard = types.InlineKeyboardMarkup()



            if username != "нет":

                keyboard.add(
                    types.InlineKeyboardButton(
                        "💬 Написать клиенту",
                        url=f"https://t.me/{username}"
                    )
                )



            keyboard.add(
                types.InlineKeyboardButton(
                    "❌ Отменить",
                    callback_data=f"cancel_master_{booking.id}"
                )
            )



            bot.send_message(
                message.chat.id,
                text,
                reply_markup=keyboard
            )



    # ==========================
    # ОТМЕНА ЗАПИСИ МАСТЕРОМ
    # ==========================


    @bot.callback_query_handler(
        func=lambda call:
        call.data.startswith(
            "cancel_master_"
        )
    )
    def cancel_master_booking(call):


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



            try:

                bot.send_message(
                    booking.telegram_id,

                    "❌ Ваша запись отменена мастером\n\n"

                    f"💅 {booking.service}\n"

                    f"📅 {booking.date}\n"

                    f"🕒 {booking.time}"

                )

            except:

                pass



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