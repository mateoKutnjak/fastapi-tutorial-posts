## database.py
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

# * SQLALCHEMY_DATABASE_URL is the connection string for the database
# * If we want to change the database, we just need to change this
# * string and the rest of the code will work without any changes

# * +aiosqlite is the async version of sqlite, it allows us to use 
# * async/await with SQLite

SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db"

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    # * This is SQLite specific
    connect_args={"check_same_thread": False},
)

# * AsyncSessionLocal is a factory for creating new database sessions
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

class Base(DeclarativeBase):
    pass


# * Dependency for getting a database session
# * We use a generator function that yields a database session and
# * then closes it after the request is done. This ensures that we
# * do not have any open database sessions that are not being used.
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
