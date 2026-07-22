from database.db import SessionLocal
from database.models import User


def find_user(tg_id):

    session = SessionLocal()

    user = session.query(
        User
    ).filter(
        User.telegram_id == tg_id
    ).first()

    session.close()

    return user



def save_user(
        tg_id,
        name,
        phone
):

    session = SessionLocal()

    user = User(
        telegram_id=tg_id,
        name=name,
        phone=phone
    )

    session.add(user)
    session.commit()

    session.close()