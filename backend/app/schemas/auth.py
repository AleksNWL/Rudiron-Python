from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class YandexCodeExchangeRequest(BaseModel):
    code: str


class YandexTokenResponse(BaseModel):
    access_token: str
    token_type: str | None = None
    expires_in: int | None = None
    refresh_token: str | None = None
    scope: str | None = None

    model_config = ConfigDict(extra="allow")


class UserSyncRequest(BaseModel):
    yandex_id: str = Field(alias="yandexId")
    email: str | None = None
    display_name: str | None = Field(default=None, alias="displayName")
    avatar_url: str | None = Field(default=None, alias="avatarUrl")

    model_config = ConfigDict(populate_by_name=True)


class YandexErrorResponse(BaseModel):
    error: str
    details: dict[str, Any] | None = None
