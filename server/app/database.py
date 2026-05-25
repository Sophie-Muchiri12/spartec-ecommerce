from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import get_settings

settings = get_settings()

'''
Setting up database connection to mysql database using sqlalchemy
so sqlalchemy is an Object Relational Mapping tool ORM - Used to map objects into tables
we have the engines used for the database connection
we have the sessionmaker used for the database session
we have the base class used for the database models
we have the get_db function used for the database session

whats the Base class exactly used for? it is used to define the base class for the database models


'''

engine = create_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass
# why have we defined the base class as an empty class?

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
