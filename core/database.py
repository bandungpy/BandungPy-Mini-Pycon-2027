from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession

from settings import DATABASE_URL

# the app talks to the database through the async driver (aiosqlite),
# while alembic migrations keep using the sync url from settings
async_database_url = DATABASE_URL.replace("sqlite:///", "sqlite+aiosqlite:///")

# for async postgresql (psycopg 3, already in dependencies), comment the two
# lines above and uncomment below: the same postgresql+psycopg:// url from
# settings works for both the async app and sync alembic migrations
# async_database_url = DATABASE_URL

engine = create_async_engine(async_database_url)

# for postgresql, connection pool tuning is recommended:
# engine = create_async_engine(async_database_url, pool_pre_ping=True, pool_size=5, max_overflow=10)


async def get_session() -> AsyncIterator[AsyncSession]:
    async with AsyncSession(engine) as session:
        yield session
