from typing import Annotated

from fastapi import Depends, Header, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings, get_settings
from app.database.session import get_db_session
from app.entities.user import User
from app.repositories.user_repository import UserRepository
from app.repositories.workflow_repository import WorkflowRepository
from app.services.id_service import IdService
from app.services.yandex_auth_service import YandexAuthService
from app.use_cases.auth.authenticate_user import AuthenticateUserUseCase
from app.use_cases.auth.exchange_yandex_code import ExchangeYandexCodeUseCase
from app.use_cases.auth.sync_user import SyncUserUseCase
from app.use_cases.workflows.create_workflow import CreateWorkflowUseCase
from app.use_cases.workflows.delete_workflow import DeleteWorkflowUseCase
from app.use_cases.workflows.get_workflow import GetWorkflowUseCase
from app.use_cases.workflows.list_workflows import ListWorkflowsUseCase
from app.use_cases.workflows.patch_workflow import PatchWorkflowUseCase
from app.use_cases.workflows.update_workflow import UpdateWorkflowUseCase

DbSession = Annotated[AsyncSession, Depends(get_db_session)]
AppSettings = Annotated[Settings, Depends(get_settings)]


def get_id_service() -> IdService:
    return IdService()


def get_yandex_auth_service() -> YandexAuthService:
    return YandexAuthService()


def get_user_repository(session: DbSession) -> UserRepository:
    return UserRepository(session)


def get_workflow_repository(session: DbSession) -> WorkflowRepository:
    return WorkflowRepository(session)


def get_exchange_yandex_code_use_case(
    settings: AppSettings,
    yandex_auth_service: Annotated[YandexAuthService, Depends(get_yandex_auth_service)],
) -> ExchangeYandexCodeUseCase:
    return ExchangeYandexCodeUseCase(
        settings=settings,
        yandex_auth_service=yandex_auth_service,
    )


def get_sync_user_use_case(
    user_repository: Annotated[UserRepository, Depends(get_user_repository)],
    id_service: Annotated[IdService, Depends(get_id_service)],
) -> SyncUserUseCase:
    return SyncUserUseCase(
        user_repository=user_repository,
        id_service=id_service,
    )


def get_authenticate_user_use_case(
    user_repository: Annotated[UserRepository, Depends(get_user_repository)],
    yandex_auth_service: Annotated[YandexAuthService, Depends(get_yandex_auth_service)],
    id_service: Annotated[IdService, Depends(get_id_service)],
) -> AuthenticateUserUseCase:
    return AuthenticateUserUseCase(
        user_repository=user_repository,
        yandex_auth_service=yandex_auth_service,
        id_service=id_service,
    )


async def get_current_user(
    use_case: Annotated[
        AuthenticateUserUseCase,
        Depends(get_authenticate_user_use_case),
    ],
    authorization: Annotated[str | None, Header()] = None,
) -> User:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Unauthorized")

    user = await use_case.execute(authorization.removeprefix("Bearer ").strip())
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def get_list_workflows_use_case(
    workflow_repository: Annotated[WorkflowRepository, Depends(get_workflow_repository)],
) -> ListWorkflowsUseCase:
    return ListWorkflowsUseCase(workflow_repository)


def get_create_workflow_use_case(
    workflow_repository: Annotated[WorkflowRepository, Depends(get_workflow_repository)],
    id_service: Annotated[IdService, Depends(get_id_service)],
) -> CreateWorkflowUseCase:
    return CreateWorkflowUseCase(
        workflow_repository=workflow_repository,
        id_service=id_service,
    )


def get_get_workflow_use_case(
    workflow_repository: Annotated[WorkflowRepository, Depends(get_workflow_repository)],
) -> GetWorkflowUseCase:
    return GetWorkflowUseCase(workflow_repository)


def get_update_workflow_use_case(
    workflow_repository: Annotated[WorkflowRepository, Depends(get_workflow_repository)],
) -> UpdateWorkflowUseCase:
    return UpdateWorkflowUseCase(workflow_repository)


def get_patch_workflow_use_case(
    workflow_repository: Annotated[WorkflowRepository, Depends(get_workflow_repository)],
) -> PatchWorkflowUseCase:
    return PatchWorkflowUseCase(workflow_repository)


def get_delete_workflow_use_case(
    workflow_repository: Annotated[WorkflowRepository, Depends(get_workflow_repository)],
) -> DeleteWorkflowUseCase:
    return DeleteWorkflowUseCase(workflow_repository)
