from uuid import UUID

from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession

from models.todo import Todo, utcnow


async def list_todos(session: AsyncSession) -> list[Todo]:
    todos = await session.exec(select(Todo).order_by(col(Todo.created_date)))
    return list(todos.all())


async def get_todo(session: AsyncSession, todo_id: UUID) -> Todo | None:
    return await session.get(Todo, todo_id)


async def create_todo(session: AsyncSession, name: str, is_done: bool = False) -> Todo:
    todo = Todo(name=name, is_done=is_done)
    session.add(todo)
    await session.commit()
    await session.refresh(todo)
    return todo


async def update_todo(
    session: AsyncSession,
    todo_id: UUID,
    *,
    name: str | None = None,
    is_done: bool | None = None,
) -> Todo | None:
    todo = await session.get(Todo, todo_id)
    if todo is None:
        return None
    if name is not None:
        todo.name = name
    if is_done is not None:
        todo.is_done = is_done
    todo.updated_date = utcnow()
    session.add(todo)
    await session.commit()
    await session.refresh(todo)
    return todo


async def toggle_todo(session: AsyncSession, todo_id: UUID) -> Todo | None:
    todo = await session.get(Todo, todo_id)
    if todo is None:
        return None
    todo.is_done = not todo.is_done
    todo.updated_date = utcnow()
    session.add(todo)
    await session.commit()
    await session.refresh(todo)
    return todo


async def delete_todo(session: AsyncSession, todo_id: UUID) -> bool:
    todo = await session.get(Todo, todo_id)
    if todo is None:
        return False
    await session.delete(todo)
    await session.commit()
    return True
