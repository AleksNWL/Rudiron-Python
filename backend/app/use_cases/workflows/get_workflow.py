from app.entities.workflow import Workflow
from app.repositories.workflow_repository import WorkflowRepository
from app.use_cases.exceptions import UseCaseError


class GetWorkflowUseCase:
    def __init__(self, workflow_repository: WorkflowRepository) -> None:
        self._workflow_repository = workflow_repository

    async def execute(self, *, workflow_id: str, user_id: str) -> Workflow:
        workflow = await self._workflow_repository.get_by_id_and_user_id(
            workflow_id=workflow_id,
            user_id=user_id,
        )
        if not workflow:
            raise UseCaseError("Workflow not found", 404)
        return workflow
