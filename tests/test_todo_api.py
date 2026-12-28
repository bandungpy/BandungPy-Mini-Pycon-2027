from uuid import uuid4

from httpx import AsyncClient


async def create_todo(client: AsyncClient, name: str = "Buy milk") -> dict:
    response = await client.post("/api/todo/", json={"name": name})
    assert response.status_code == 201
    return response.json()


async def test_api_list_todos_empty(client: AsyncClient) -> None:
    response = await client.get("/api/todo/")

    assert response.status_code == 200
    assert response.json() == []


async def test_api_create_todo(client: AsyncClient) -> None:
    response = await client.post("/api/todo/", json={"name": "  Buy milk  "})

    assert response.status_code == 201
    todo = response.json()
    assert todo["name"] == "Buy milk"
    assert todo["is_done"] is False
    assert todo["id"]
    assert todo["created_date"]
    assert todo["updated_date"]


async def test_api_create_todo_rejects_empty_name(client: AsyncClient) -> None:
    response = await client.post("/api/todo/", json={"name": "   "})

    assert response.status_code == 422


async def test_api_list_todos(client: AsyncClient) -> None:
    await create_todo(client, "Buy milk")
    await create_todo(client, "Write code")

    response = await client.get("/api/todo/")

    assert response.status_code == 200
    assert [todo["name"] for todo in response.json()] == ["Buy milk", "Write code"]


async def test_api_get_todo(client: AsyncClient) -> None:
    todo = await create_todo(client)

    response = await client.get(f"/api/todo/{todo['id']}")

    assert response.status_code == 200
    assert response.json() == todo


async def test_api_get_todo_unknown_id(client: AsyncClient) -> None:
    response = await client.get(f"/api/todo/{uuid4()}")

    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}


async def test_api_update_todo_patch(client: AsyncClient) -> None:
    todo = await create_todo(client)

    response = await client.patch(
        f"/api/todo/{todo['id']}",
        json={"name": "  Buy oat milk  ", "is_done": True},
    )

    assert response.status_code == 200
    updated = response.json()
    assert updated["id"] == todo["id"]
    assert updated["name"] == "Buy oat milk"
    assert updated["is_done"] is True


async def test_api_update_todo_put(client: AsyncClient) -> None:
    todo = await create_todo(client)

    response = await client.put(
        f"/api/todo/{todo['id']}",
        json={"is_done": True},
    )

    assert response.status_code == 200
    assert response.json()["is_done"] is True


async def test_api_update_todo_rejects_empty_name(client: AsyncClient) -> None:
    todo = await create_todo(client)

    response = await client.patch(
        f"/api/todo/{todo['id']}",
        json={"name": "   "},
    )

    assert response.status_code == 422


async def test_api_update_todo_unknown_id(client: AsyncClient) -> None:
    response = await client.patch(
        f"/api/todo/{uuid4()}",
        json={"is_done": True},
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}


async def test_api_delete_todo(client: AsyncClient) -> None:
    todo = await create_todo(client)

    response = await client.delete(f"/api/todo/{todo['id']}")

    assert response.status_code == 204
    assert response.content == b""
    assert (await client.get(f"/api/todo/{todo['id']}")).status_code == 404
    assert (await client.get("/api/todo/")).json() == []


async def test_api_delete_todo_unknown_id(client: AsyncClient) -> None:
    response = await client.delete(f"/api/todo/{uuid4()}")

    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}
