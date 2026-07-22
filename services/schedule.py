from database.db import SessionLocal
from database.models import Booking


ALL_TIMES = [
    "10:00",
    "12:00",
    "15:00",
    "18:00"
]


def get_free_times(date):

    session = SessionLocal()

    bookings = session.query(
        Booking
    ).filter(
        Booking.date == date,
        Booking.status == "active"
    ).all()


    busy = []

    for booking in bookings:
        busy.append(
            booking.time
        )


    session.close()


    free = []

    for time in ALL_TIMES:

        if time not in busy:
            free.append(time)


    return free