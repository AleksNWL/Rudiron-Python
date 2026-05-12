from typing import Annotated

from fastapi import APIRouter, Depends, Header
from fastapi.responses import JSONResponse

from app.api.dependencies import (
    AppSettings,
    get_exchange_yandex_code_use_case,
    get_sync_user_use_case,
)
from app.schemas.auth import UserSyncRequest, YandexCodeExchangeRequest
from app.schemas.user import UserRead
from app.use_cases.auth.exchange_yandex_code import ExchangeYandexCodeUseCase
from app.use_cases.auth.sync_user import SyncUserUseCase
from app.use_cases.exceptions import UseCaseError

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/yandex")
async def exchange_yandex_code(
    body: YandexCodeExchangeRequest,
    use_case: Annotated[
        ExchangeYandexCodeUseCase,
        Depends(get_exchange_yandex_code_use_case),
    ],
) -> JSONResponse:
    try:
        data = await use_case.execute(body.code)
        return JSONResponse(data)
    except UseCaseError as error:
        content = {"error": error.message}
        if error.details is not None:
            content["details"] = error.details
        return JSONResponse(content=content, status_code=error.status_code)


@router.post("/sync", response_model=UserRead, response_model_by_alias=True)
async def sync_user(
    body: UserSyncRequest,
    settings: AppSettings,
    use_case: Annotated[SyncUserUseCase, Depends(get_sync_user_use_case)],
    x_sync_secret: Annotated[str | None, Header()] = None,
) -> UserRead | JSONResponse:
    if settings.sync_secret and x_sync_secret != settings.sync_secret:
        return JSONResponse({"error": "Unauthorized"}, status_code=401)

    try:
        user = await use_case.execute(
            yandex_id=body.yandex_id,
            email=body.email,
            display_name=body.display_name,
            avatar_url=body.avatar_url,
        )
        return UserRead.model_validate(user)
    except UseCaseError as error:
        return JSONResponse({"error": error.message}, status_code=error.status_code)
