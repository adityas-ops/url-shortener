from src.utils.settings import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase


class Base(DeclarativeBase):
    pass

engine = create_engine(settings.DB_CONNECTION)

localSession = sessionmaker(bind=engine)


def get_db():
    session = localSession()
    try:
        yield session
    finally:
        session.close()