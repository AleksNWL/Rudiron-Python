from typing import Any

from app.entities.workflow import Workflow
from app.repositories.workflow_repository import WorkflowRepository
from app.use_cases.exceptions import UseCaseError


class UpdateWorkflowUseCase:
    def __init__(self, workflow_repository: WorkflowRepository) -> None:
        self._workflow_repository = workflow_repository

    async def execute(
        self,
        *,
        workflow_id: str,
        user_id: str,
        name: str | None,
        description: str | None,
        blocks: list[dict[str, Any]] | None,
        transform: dict[str, Any] | None,
        liked: bool | None,
        show_tour: bool | None,
        provided_fields: set[str],
    ) -> Workflow:
        existing_workflow = await self._workflow_repository.get_by_id_and_user_id(
            workflow_id=workflow_id,
            user_id=user_id,
        )
        if not existing_workflow:
            raise UseCaseError("Workflow not found", 404)

        values: dict[str, Any] = {}
        if "name" in provided_fields:
            trimmed_name = name.strip() if isinstance(name, str) else ""
            if not trimmed_name:
                raise UseCaseError("name must be a non-empty string", 400)
            values["name"] = trimmed_name

        if "description" in provided_fields:
            values["description"] = description or None
        if "blocks" in provided_fields:
            values["blocks"] = blocks
        if "transform" in provided_fields:
            values["transform"] = transform
        if "liked" in provided_fields:
            if not isinstance(liked, bool):
                raise UseCaseError("liked must be a boolean", 400)
            values["liked"] = liked
        if "show_tour" in provided_fields:
            if not isinstance(show_tour, bool):
                raise UseCaseError("showTour must be a boolean", 400)
            values["show_tour"] = show_tour

        workflow = await self._workflow_repository.update_by_id(
            workflow_id=workflow_id,
            values=values,
        )
        if not workflow:
            raise UseCaseError("Workflow not found", 404)
        return workflow
