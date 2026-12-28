import asyncio
import os
from collections.abc import AsyncIterator, Iterator
from pathlib import Path
from typing import Any

import pytest
from alembic import command
from alembic.config import Config
from httpx import ASGITransport, AsyncClient
from sqlalchemy import Connection, create_engine, event
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession

import models  # noqa: F401  (import registers table metadata)
from core.database import get_session
from main import app

ALEMBIC_INI = Path(__file__).resolve().parent.parent / "alembic.ini"


@pytest.fixture(scope="session")
def engine(tmp_path_factory: pytest.TempPathFactory) -> Iterator[AsyncEngine]:
    db_url = f"sqlite:///{tmp_path_factory.mktemp('db')}/test.db"

    # migrations/env.py reads this when running the migrations below.
    os.environ["DATABASE_URL"] = db_url

    # alembic is sync, so run the migrations with a sync engine
    # before handing out an async engine for the app/tests.
    sync_engine = create_engine(db_url)
    command.upgrade(Config(str(ALEMBIC_INI)), "head")
    sync_engine.dispose()

    async_engine = create_async_engine(
        db_url.replace("sqlite:///", "sqlite+aiosqlite:///"),
        # for postgresql test database, set DATABASE_URL to
        # postgresql+psycopg://... and remove the .replace above:
        # async_engine = create_async_engine(db_url)
    )

    if db_url.startswith("sqlite"):
        # pysqlite doesn't emit BEGIN for DDL/DML by default, which makes the
        # outermost SAVEPOINT commit instead of nesting in the test transaction.
        def _disable_sqlite_implicit_transactions(
            dbapi_connection: Any, _connection_record: Any
        ) -> None:
            dbapi_connection.isolation_level = None

        def _emit_sqlite_begin(conn: Connection) -> None:
            conn.exec_driver_sql("BEGIN")

        event.listens_for(async_engine.sync_engine, "connect")(
            _disable_sqlite_implicit_transactions
        )
        event.listens_for(async_engine.sync_engine, "begin")(_emit_sqlite_begin)

    try:
        yield async_engine
    finally:
        asyncio.run(async_engine.dispose())


@pytest.fixture
async def session(engine: AsyncEngine) -> AsyncIterator[AsyncSession]:
    connection = await engine.connect()
    outer_tx = await connection.begin()

    # Every commit() inside the test/app maps to a SAVEPOINT, not a real COMMIT.
    session = AsyncSession(
        bind=connection,
        join_transaction_mode="create_savepoint",
    )

    try:
        yield session
    finally:
        await session.close()
        if outer_tx.is_active:
            await outer_tx.rollback()
        await connection.close()


@pytest.fixture
async def client(session: AsyncSession) -> AsyncIterator[AsyncClient]:
    async def override_get_session() -> AsyncIterator[AsyncSession]:
        yield session

    app.dependency_overrides[get_session] = override_get_session
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        yield client
    app.dependency_overrides.clear()
