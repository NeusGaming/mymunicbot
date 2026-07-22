from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String

from database.db import engine



class Base(DeclarativeBase):
    pass



class User(Base):

    __tablename__ = "users"


    id = Column(
        Integer,
        primary_key=True
    )


    telegram_id = Column(
        Integer,
        unique=True
    )


    username = Column(
        String,
        nullable=True
    )


    name = Column(
        String
    )


    phone = Column(
        String
    )



class Service(Base):

    __tablename__ = "services"


    id = Column(
        Integer,
        primary_key=True
    )


    name = Column(
        String
    )


    price = Column(
        Integer
    )


    duration = Column(
        Integer,
        default=60
    )


    description = Column(
        String,
        nullable=True
    )


    photo = Column(
        String,
        nullable=True
    )


    active = Column(
        String,
        default="yes"
    )



class Booking(Base):

    __tablename__ = "bookings"


    id = Column(
        Integer,
        primary_key=True
    )


    telegram_id = Column(
        Integer
    )


    username = Column(
        String,
        nullable=True
    )


    client_name = Column(
        String
    )


    phone = Column(
        String
    )


    service = Column(
        String
    )


    price = Column(
        Integer
    )


    date = Column(
        String
    )


    time = Column(
        String
    )


    status = Column(
        String,
        default="active"
    )



Base.metadata.create_all(engine)