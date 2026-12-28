from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from fastapi.responses import JSONResponse
from sqlmodel.ext.asyncio.session import AsyncSession

from api.schemas.error import ErrorResponse
from api.schemas.todo import TodoCreate, TodoRead, TodoUpdate
from core.database import get_session
from repository.todo import (
    create_todo,
    delete_todo,
    get_todo,
    list_todos,
    update_todo,
)

router = APIRouter(prefix="/todo", tags=["todo"])

NOT_FOUND_DETAIL = "Todo not found"


def error_response(status_code: int, detail: str) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content=ErrorResponse(detail=detail).model_dump(),
    )


@router.get(
    "/",
    responses={
        200: {"model": list[TodoRead], "description": "Todos retrieved"},
    },
)
async def list_todos_api(
    session: Annotated[AsyncSession, Depends(get_session)],
) -> JSONResponse:
    todos = await list_todos(session)
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=[
            TodoRead.model_validate(todo).model_dump(mode="json") for todo in todos
        ],
    )


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"model": TodoRead, "description": "Todo created"},
    },
)
async def create_todo_api(
    payload: TodoCreate,
    session: Annotated[AsyncSession, Depends(get_session)],
) -> JSONResponse:
    todo = await create_todo(session, payload.name, payload.is_done)
    return JSONResponse(
        status_code=status.HTTP_201_CREATED,
        content=TodoRead.model_validate(todo).model_dump(mode="json"),
    )


@router.get(
    "/{todo_id}",
    responses={
        200: {"model": TodoRead, "description": "Todo retrieved"},
        404: {"model": ErrorResponse, "description": "Todo not found"},
    },
)
async def get_todo_api(
    todo_id: UUID,
    session: Annotated[AsyncSession, Depends(get_session)],
) -> JSONResponse:
    todo = await get_todo(session, todo_id)
    if todo is None:
        return error_response(status.HTTP_404_NOT_FOUND, NOT_FOUND_DETAIL)
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=TodoRead.model_validate(todo).model_dump(mode="json"),
    )


@router.patch(
    "/{todo_id}",
    responses={
        200: {"model": TodoRead, "description": "Todo updated"},
        404: {"model": ErrorResponse, "description": "Todo not found"},
    },
)
@router.put(
    "/{todo_id}",
    responses={
        200: {"model": TodoRead, "description": "Todo updated"},
        404: {"model": ErrorResponse, "description": "Todo not found"},
    },
)
async def update_todo_api(
    todo_id: UUID,
    payload: TodoUpdate,
    session: Annotated[AsyncSession, Depends(get_session)],
) -> JSONResponse:
    todo = await update_todo(
        session,
        todo_id,
        name=payload.name,
        is_done=payload.is_done,
    )
    if todo is None:
        return error_response(status.HTTP_404_NOT_FOUND, NOT_FOUND_DETAIL)
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=TodoRead.model_validate(todo).model_dump(mode="json"),
    )


@router.delete(
    "/{todo_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        204: {"description": "Todo deleted"},
        404: {"model": ErrorResponse, "description": "Todo not found"},
    },
)
async def delete_todo_api(
    todo_id: UUID,
    session: Annotated[AsyncSession, Depends(get_session)],
) -> Response:
    deleted = await delete_todo(session, todo_id)
    if not deleted:
        return error_response(status.HTTP_404_NOT_FOUND, NOT_FOUND_DETAIL)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
