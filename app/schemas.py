from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class TodoBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: str | None = None


class TodoCreate(TodoBase):
    pass


class TodoUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = None
    done: bool | None = None


class TodoOut(TodoBase):
    id: int
    done: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
