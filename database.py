## database.py
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

from config import settings

engine = create_async_engine(
    settings.database_url,
    echo=True,  # * Log SQL queries for debugging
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
