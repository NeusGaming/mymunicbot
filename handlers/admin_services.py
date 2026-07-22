from telebot import types

from database.db import SessionLocal
from database.models import Service

from keyboards.master_menu import master_menu


admin_data = {}



def register_admin_services(bot):


    @bot.message_handler(
        func=lambda message: message.text == "💅 Услуги"
    )
    def menu(message):

        keyboard = types.ReplyKeyboardMarkup(
            resize_keyboard=True
        )

        keyboard.add(
            "➕ Добавить услугу"
        )

        keyboard.add(
            "📋 Список услуг"
        )

        keyboard.add(
            "✏️ Изменить цену"
        )

        keyboard.add(
            "🗑 Удалить услугу"
        )

        keyboard.add(
            "⬅️ Назад"
        )


        bot.send_message(
            message.chat.id,
            "💅 Управление услугами",
            reply_markup=keyboard
        )



    @bot.message_handler(
        func=lambda message: message.text == "⬅️ Назад"
    )
    def back(message):

        admin_data.pop(
            message.chat.id,
            None
        )


        bot.send_message(
            message.chat.id,
            "Главное меню",
            reply_markup=master_menu()
        )



    # =====================
    # ДОБАВЛЕНИЕ
    # =====================


    @bot.message_handler(
        func=lambda message:
        message.text == "➕ Добавить услугу"
    )
    def add_start(message):

        admin_data[
            message.chat.id
        ] = {
            "step":"name"
        }


        bot.send_message(
            message.chat.id,
            "Введите название услуги:"
        )



    @bot.message_handler(
        func=lambda message:
        message.chat.id in admin_data
        and
        admin_data[message.chat.id].get("step")
    )
    def add_process(message):


        data = admin_data[
            message.chat.id
        ]


        if data["step"] == "name":


            data["name"] = message.text

            data["step"] = "price"


            bot.send_message(
                message.chat.id,
                "Введите цену:"
            )

            return



        if data["step"] == "price":


            data["price"] = int(
                message.text
            )

            data["step"] = "duration"


            bot.send_message(
                message.chat.id,
                "Введите длительность в минутах:"
            )

            return



        if data["step"] == "duration":


            session = SessionLocal()


            service = Service(

                name=data["name"],

                price=data["price"],

                duration=int(message.text),

                active="yes"

            )


            session.add(service)

            session.commit()

            session.close()


            admin_data.pop(
                message.chat.id
            )


            bot.send_message(
                message.chat.id,
                "✅ Услуга добавлена",
                reply_markup=master_menu()
            )



    # =====================
    # СПИСОК
    # =====================


    @bot.message_handler(
        func=lambda message:
        message.text == "📋 Список услуг"
    )
    def list_services(message):


        session = SessionLocal()


        services = session.query(
            Service
        ).all()


        session.close()



        if not services:

            bot.send_message(
                message.chat.id,
                "❌ Услуг нет"
            )

            return



        text = "💅 Услуги:\n\n"


        for s in services:

            text += (
                f"💅 {s.name}\n"
                f"💰 {s.price}₽\n"
                f"⏱ {s.duration} минут\n\n"
            )


        bot.send_message(
            message.chat.id,
            text
        )



    # =====================
    # УДАЛЕНИЕ
    # =====================


    @bot.message_handler(
        func=lambda message:
        message.text == "🗑 Удалить услугу"
    )
    def delete_start(message):


        session = SessionLocal()


        services = session.query(
            Service
        ).all()


        session.close()


        keyboard = types.ReplyKeyboardMarkup(
            resize_keyboard=True
        )


        for s in services:

            keyboard.add(
                "❌ " + s.name
            )


        admin_data[
            message.chat.id
        ] = {
            "action":"delete"
        }


        bot.send_message(
            message.chat.id,
            "Выберите услугу:",
            reply_markup=keyboard
        )



    @bot.message_handler(
        func=lambda message:
        message.chat.id in admin_data
        and
        admin_data[message.chat.id].get("action")=="delete"
    )
    def delete_process(message):


        name = message.text.replace(
            "❌ ",
            ""
        )


        session = SessionLocal()


        service = session.query(
            Service
        ).filter(
            Service.name == name
        ).first()



        if service:

            session.delete(service)

            session.commit()



        session.close()


        admin_data.pop(
            message.chat.id
        )


        bot.send_message(
            message.chat.id,
            "✅ Услуга удалена",
            reply_markup=master_menu()
        )



    # =====================
    # ИЗМЕНЕНИЕ ЦЕНЫ
    # =====================


    @bot.message_handler(
        func=lambda message:
        message.text == "✏️ Изменить цену"
    )
    def price_start(message):


        session = SessionLocal()


        services = session.query(
            Service
        ).all()


        session.close()


        keyboard = types.ReplyKeyboardMarkup(
            resize_keyboard=True
        )


        for s in services:

            keyboard.add(
                "✏️ " + s.name
            )


        admin_data[
            message.chat.id
        ] = {
            "action":"choose_price"
        }


        bot.send_message(
            message.chat.id,
            "Выберите услугу:",
            reply_markup=keyboard
        )



    @bot.message_handler(
        func=lambda message:
        message.chat.id in admin_data
        and
        admin_data[message.chat.id].get("action")=="choose_price"
    )
    def choose_price(message):


        name = message.text.replace(
            "✏️ ",
            ""
        )


        admin_data[
            message.chat.id
        ] = {

            "action":"new_price",

            "name":name

        }


        bot.send_message(
            message.chat.id,
            "Введите новую цену:"
        )



    @bot.message_handler(
        func=lambda message:
        message.chat.id in admin_data
        and
        admin_data[message.chat.id].get("action")=="new_price"
    )
    def save_price(message):


        name = admin_data[
            message.chat.id
        ]["name"]


        session = SessionLocal()


        service = session.query(
            Service
        ).filter(
            Service.name == name
        ).first()


        if service:

            service.price = int(
                message.text
            )

            session.commit()


        session.close()


        admin_data.pop(
            message.chat.id
        )


        bot.send_message(
            message.chat.id,
            "✅ Цена изменена",
            reply_markup=master_menu()
        )