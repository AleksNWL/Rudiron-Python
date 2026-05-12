from typing import Any

from app.entities.workflow import Workflow
from app.repositories.workflow_repository import WorkflowRepository
from app.services.id_service import IdService
from app.use_cases.exceptions import UseCaseError


class CreateWorkflowUseCase:
    def __init__(
        self,
        *,
        workflow_repository: WorkflowRepository,
        id_service: IdService,
    ) -> None:
        self._workflow_repository = workflow_repository
        self._id_service = id_service

    async def execute(
        self,
        *,
        user_id: str,
        name: str,
        description: str | None,
        blocks: list[dict[str, Any]] | None,
        transform: dict[str, Any] | None,
        liked: bool | None,
        show_tour: bool | None,
    ) -> Workflow:
        trimmed_name = name.strip() if isinstance(name, str) else ""
        if not trimmed_name:
            raise UseCaseError("name is required and must be a non-empty string", 400)

        return await self._workflow_repository.create(
            workflow_id=self._id_service.create_cuid(),
            user_id=user_id,
            name=trimmed_name,
            description=description or None,
            blocks=blocks or [],
            transform=transform or None,
            liked=liked if liked is not None else False,
            show_tour=bool(show_tour) if show_tour is not None else True,
        )
