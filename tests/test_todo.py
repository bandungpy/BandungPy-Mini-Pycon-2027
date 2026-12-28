from uuid import uuid4

from httpx import AsyncClient
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from models.todo import Todo


async def find_todo_by_name(session: AsyncSession, name: str) -> Todo:
    todos = await session.exec(select(Todo).where(Todo.name == name))
    return todos.one()


async def all_todos(session: AsyncSession) -> list[Todo]:
    todos = await session.exec(select(Todo))
    return list(todos.all())


async def test_todo_page_renders(client: AsyncClient) -> None:
    response = await client.get("/todo")

    assert response.status_code == 200
    assert "<title>Todo — Full Stack Python</title>" in response.text
    assert 'hx-post="/todo/add"' in response.text
    assert 'id="todo-list"' in response.text
    assert "No todos yet. Add one above!" in response.text


async def test_todo_add(client: AsyncClient, session: AsyncSession) -> None:
    response = await client.post("/todo/add", data={"name": "Buy milk"})

    assert response.status_code == 200
    assert "Buy milk" in response.text
    todo = await find_todo_by_name(session, "Buy milk")
    assert f'hx-post="/todo/{todo.id}/toggle"' in response.text
    assert not todo.is_done
    assert todo.created_date is not None
    assert todo.updated_date is not None


async def test_todo_add_strips_whitespace(
    client: AsyncClient, session: AsyncSession
) -> None:
    response = await client.post("/todo/add", data={"name": "  Buy milk  "})

    assert response.status_code == 200
    assert "Buy milk" in response.text
    todo = await find_todo_by_name(session, "Buy milk")
    assert todo.name == "Buy milk"


async def test_todo_add_empty_name_is_noop(
    client: AsyncClient, session: AsyncSession
) -> None:
    response = await client.post("/todo/add", data={"name": "   "})

    assert response.status_code == 200
    assert "No todos yet. Add one above!" in response.text
    assert await all_todos(session) == []


async def test_todo_toggle(client: AsyncClient, session: AsyncSession) -> None:
    await client.post("/todo/add", data={"name": "Buy milk"})
    todo = await find_todo_by_name(session, "Buy milk")
    assert not todo.is_done

    response = await client.post(f"/todo/{todo.id}/toggle")
    toggled = await find_todo_by_name(session, "Buy milk")

    assert response.status_code == 200
    assert toggled.is_done
    assert "todo-item-done" in response.text


async def test_todo_toggle_twice_marks_it_undone(
    client: AsyncClient, session: AsyncSession
) -> None:
    await client.post("/todo/add", data={"name": "Buy milk"})
    todo = await find_todo_by_name(session, "Buy milk")

    await client.post(f"/todo/{todo.id}/toggle")
    response = await client.post(f"/todo/{todo.id}/toggle")
    toggled = await find_todo_by_name(session, "Buy milk")

    assert response.status_code == 200
    assert not toggled.is_done


async def test_todo_delete(client: AsyncClient, session: AsyncSession) -> None:
    await client.post("/todo/add", data={"name": "Buy milk"})
    todo = await find_todo_by_name(session, "Buy milk")

    response = await client.post(f"/todo/{todo.id}/delete")

    assert response.status_code == 200
    assert "Buy milk" not in response.text
    assert await all_todos(session) == []


async def test_todo_toggle_unknown_id_still_renders_list(client: AsyncClient) -> None:
    response = await client.post(f"/todo/{uuid4()}/toggle")

    assert response.status_code == 200
    assert "No todos yet. Add one above!" in response.text
