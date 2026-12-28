from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Form, Request, Response
from sqlmodel.ext.asyncio.session import AsyncSession

from core.database import get_session
from core.jinja_template import templates
from repository.todo import create_todo, delete_todo, list_todos, toggle_todo

router = APIRouter()


async def todo_list_response(request: Request, session: AsyncSession) -> Response:
    return templates.TemplateResponse(
        request,
        "partials/todo_list.html",
        {"todos": await list_todos(session)},
    )


@router.get("/todo")
async def todo_page(
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)],
) -> Response:
    return templates.TemplateResponse(
        request,
        "todo.html",
        {"todos": await list_todos(session)},
    )


@router.post("/todo/add")
async def todo_add(
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)],
    name: Annotated[str, Form()],
) -> Response:
    if name.strip():
        await create_todo(session, name.strip())
    return await todo_list_response(request, session)


@router.post("/todo/{todo_id}/toggle")
async def todo_toggle(
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)],
    todo_id: UUID,
) -> Response:
    await toggle_todo(session, todo_id)
    return await todo_list_response(request, session)


@router.post("/todo/{todo_id}/delete")
async def todo_delete(
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)],
    todo_id: UUID,
) -> Response:
    await delete_todo(session, todo_id)
    return await todo_list_response(request, session)
