from datetime import datetime

from database.db import SessionLocal
from database.models import Booking



def update_old_bookings():

    session = SessionLocal()


    bookings = session.query(
        Booking
    ).filter(
        Booking.status == "active"
    ).all()



    now = datetime.now()



    for booking in bookings:

        try:

            booking_datetime = datetime.strptime(
                f"{booking.date} {booking.time}",
                "%d.%m.%Y %H:%M"
            )


            if booking_datetime < now:

                booking.status = "completed"



        except Exception:

            pass



    session.commit()

    session.close()