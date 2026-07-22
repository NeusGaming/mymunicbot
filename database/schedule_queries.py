from database.db import SessionLocal
from database.models import Schedule



def get_schedule():


    session = SessionLocal()


    data = session.query(
        Schedule
    ).all()


    session.close()


    return data




def add_schedule(
    day,
    start,
    end
):

    session = SessionLocal()


    item = Schedule(

        day=day,

        start_time=start,

        end_time=end

    )


    session.add(item)

    session.commit()


    session.close()