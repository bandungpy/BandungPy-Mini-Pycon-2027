from datetime import datetime
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, ConfigDict, StringConstraints

TodoName = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1),
]


class TodoCreate(BaseModel):
    name: TodoName
    is_done: bool = False


class TodoUpdate(BaseModel):
    name: TodoName | None = None
    is_done: bool | None = None


class TodoRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    is_done: bool
    created_date: datetime
    updated_date: datetime
