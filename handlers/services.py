from database.db import SessionLocal
from database.models import Service



def register_services(bot):


    @bot.message_handler(
        func=lambda message:
        message.text == "💎 Услуги"
    )
    def show_services(message):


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
                "💅 Услуг пока нет"
            )

            return



        text = "💎 Наши услуги:\n\n"



        for service in services:


            hours = service.duration // 60

            minutes = service.duration % 60


            if hours > 0:

                duration = f"{hours} ч"

            else:

                duration = f"{minutes} мин"



            text += (
                f"💅 {service.name}\n"
                f"💰 {service.price}₽\n"
                f"⏱ {duration}\n\n"
            )



        bot.send_message(
            message.chat.id,
            text
        )