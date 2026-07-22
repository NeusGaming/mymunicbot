from telebot import types

from database.db import SessionLocal
from database.models import Service, Booking

from config import MASTER_ID

from keyboards.client_menu import client_menu


booking_data = {}



def register_booking(bot):


    # =========================
    # КНОПКА ЗАПИСАТЬСЯ
    # =========================

    @bot.message_handler(
        func=lambda message:
        message.text == "📅 Записаться"
    )
    def start_booking(message):

        session = SessionLocal()


        services = session.query(
            Service
        ).filter(
            Service.active == "yes"
        ).all()


        session.close()



        if not services:

            bot.send_message(
                message.chat.id,
                "❌ Пока нет доступных услуг"
            )

            return



        keyboard = types.ReplyKeyboardMarkup(
            resize_keyboard=True
        )


        for service in services:

            keyboard.add(
                service.name
            )


        keyboard.add(
            "⬅️ Назад"
        )



        booking_data[
            message.chat.id
        ] = {}



        bot.send_message(
            message.chat.id,
            "💅 Выберите услугу:",
            reply_markup=keyboard
        )



    # =========================
    # ВЫБОР УСЛУГИ
    # =========================


    @bot.message_handler(
        func=lambda message:
        message.chat.id in booking_data
        and
        "service" not in booking_data[message.chat.id]
    )
    def select_service(message):


        session = SessionLocal()


        service = session.query(
            Service
        ).filter(
            Service.name == message.text
        ).first()


        session.close()



        if not service:

            return



        booking_data[
            message.chat.id
        ] = {

            "service": service.name,

            "price": service.price

        }



        keyboard = types.ReplyKeyboardMarkup(
            resize_keyboard=True
        )


        keyboard.add(
            "25.07.2026",
            "26.07.2026"
        )

        keyboard.add(
            "27.07.2026"
        )



        bot.send_message(
            message.chat.id,
            "📅 Выберите дату:",
            reply_markup=keyboard
        )



    # =========================
    # ВЫБОР ДАТЫ
    # =========================


    @bot.message_handler(
        func=lambda message:
        message.chat.id in booking_data
        and
        "service" in booking_data[message.chat.id]
        and
        "date" not in booking_data[message.chat.id]
    )
    def select_date(message):


        booking_data[
            message.chat.id
        ]["date"] = message.text



        keyboard = types.ReplyKeyboardMarkup(
            resize_keyboard=True
        )


        keyboard.add(
            "10:00",
            "12:00"
        )

        keyboard.add(
            "15:00",
            "18:00"
        )


        bot.send_message(
            message.chat.id,
            "🕒 Выберите время:",
            reply_markup=keyboard
        )



    # =========================
    # ВЫБОР ВРЕМЕНИ
    # =========================


    @bot.message_handler(
        func=lambda message:
        message.chat.id in booking_data
        and
        "date" in booking_data[message.chat.id]
        and
        "time" not in booking_data[message.chat.id]
    )
    def select_time(message):


        booking_data[
            message.chat.id
        ]["time"] = message.text



        keyboard = types.ReplyKeyboardMarkup(
            resize_keyboard=True
        )


        keyboard.add(
            types.KeyboardButton(
                "📱 Отправить номер телефона",
                request_contact=True
            )
        )


        bot.send_message(
            message.chat.id,
            "📱 Отправьте номер телефона:",
            reply_markup=keyboard
        )



    # =========================
    # СОХРАНЕНИЕ
    # =========================


    @bot.message_handler(
        content_types=["contact"]
    )
    def save_booking(message):


        if message.chat.id not in booking_data:

            return



        data = booking_data[
            message.chat.id
        ]


        username = message.from_user.username or "нет"



        session = SessionLocal()



        booking = Booking(

            telegram_id=message.chat.id,

            username=username,

            client_name="",

            phone=message.contact.phone_number,

            service=data["service"],

            price=data["price"],

            date=data["date"],

            time=data["time"],

            status="active"

        )



        session.add(
            booking
        )


        session.commit()


        session.close()



        bot.send_message(
            message.chat.id,
            "✅ Запись создана!",
            reply_markup=client_menu()
        )



        bot.send_message(
            MASTER_ID,

            "🔔 Новая запись!\n\n"

            f"👤 @{username}\n"

            f"☎️ {message.contact.phone_number}\n\n"

            f"💅 {data['service']}\n"

            f"💰 {data['price']}₽\n"

            f"📅 {data['date']}\n"

            f"🕒 {data['time']}"

        )



        booking_data.pop(
            message.chat.id
        )