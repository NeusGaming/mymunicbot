from database.db import SessionLocal
from database.models import Service



def get_services():

    session = SessionLocal()

    services = session.query(
        Service
    ).filter(
        Service.active == "yes"
    ).all()

    session.close()

    return services



def add_service(
    name,
    price,
    duration
):

    session = SessionLocal()


    service = Service(
        name=name,
        price=price,
        duration=duration,
        active="yes"
    )


    session.add(service)

    session.commit()

    session.close()



def delete_service(service_id):

    session = SessionLocal()


    service = session.query(
        Service
    ).filter(
        Service.id == service_id
    ).first()


    if service:

        service.active = "no"

        session.commit()


    session.close()



def update_price(
    service_id,
    price
):

    session = SessionLocal()


    service = session.query(
        Service
    ).filter(
        Service.id == service_id
    ).first()


    if service:

        service.price = price

        session.commit()


    session.close()