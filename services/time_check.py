from datetime import datetime


def is_future(date, time):

    booking = datetime.strptime(
        f"{date} {time}",
        "%d.%m.%Y %H:%M"
    )

    return booking > datetime.now()