from typing import Annotated

from fastapi import APIRouter, Depends, Header
from fastapi.responses import JSONResponse

from app.api.dependencies import get_authenticate_user_use_case
from app.schemas.user import UserRead
from app.use_cases.auth.authenticate_user import AuthenticateUserUseCase

router = APIRouter(prefix="/user", tags=["user"])


@router.get("", response_model=UserRead, response_model_by_alias=True)
async def get_user(
    use_case: Annotated[
        AuthenticateUserUseCase,
        Depends(get_authenticate_user_use_case),
    ],
    authorization: Annotated[str | None, Header()] = None,
) -> UserRead | JSONResponse:
    if not authorization or not authorization.startswith("Bearer "):
        return JSONResponse({"error": "Not authenticated"}, status_code=401)

    user = await use_case.execute(authorization.removeprefix("Bearer ").strip())
    if not user:
        return JSONResponse({"error": "Not authenticated"}, status_code=401)

    return UserRead.model_validate(user)
