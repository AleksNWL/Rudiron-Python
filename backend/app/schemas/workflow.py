from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class WorkflowBase(BaseModel):
    name: str
    liked: bool = False
    show_tour: bool = Field(default=True, alias="showTour")
    description: str | None = None
    blocks: list[dict[str, Any]] = Field(default_factory=list)
    transform: dict[str, Any] | None = None


class WorkflowCreateRequest(BaseModel):
    name: str
    description: str | None = None
    blocks: list[dict[str, Any]] | None = None
    transform: dict[str, Any] | None = None
    liked: Any | None = None
    show_tour: Any | None = Field(default=None, alias="showTour")

    model_config = ConfigDict(populate_by_name=True)


class WorkflowUpdate(BaseModel):
    name: str | None = None
    liked: Any | None = None
    show_tour: Any | None = Field(default=None, alias="showTour")
    description: str | None = None
    blocks: list[dict[str, Any]] | None = None
    transform: dict[str, Any] | None = None

    model_config = ConfigDict(populate_by_name=True)


class WorkflowPatchRequest(BaseModel):
    name: str | None = None
    liked: Any | None = None
    show_tour: Any | None = Field(default=None, alias="showTour")

    model_config = ConfigDict(populate_by_name=True)


class WorkflowListItem(BaseModel):
    id: str
    name: str
    description: str | None
    liked: bool
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class WorkflowRead(WorkflowBase):
    id: str
    user_id: str = Field(alias="userId")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)
