## database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# * SQLALCHEMY_DATABASE_URL is the connection string for the database
# * If we want to change the database, we just need to change this
# * string and the rest of the code will work without any changes
SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,

    # * This is SQLite specific
    connect_args={"check_same_thread": False},
)

# * SessionLocal is a factory for creating new database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass


# * Dependency for getting a database session
# * We use a generator function that yields a database session and
# * then closes it after the request is done. This ensures that we
# * do not have any open database sessions that are not being used.
def get_db():
    with SessionLocal() as db:
        yield db
