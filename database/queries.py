from database.db import SessionLocal
from database.models import Booking


def get_bookings():

    session = SessionLocal()

    bookings = session.query(
        Booking
    ).all()

    session.close()

    return bookings