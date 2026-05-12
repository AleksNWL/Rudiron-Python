import math

from app.entities.workflow import Workflow
from app.repositories.workflow_repository import WorkflowRepository
from app.schemas.pagination import PaginationMeta


class ListWorkflowsUseCase:
    def __init__(self, workflow_repository: WorkflowRepository) -> None:
        self._workflow_repository = workflow_repository

    async def execute(
        self,
        *,
        user_id: str,
        page: int,
        limit: int,
    ) -> tuple[list[Workflow], PaginationMeta]:
        skip = (page - 1) * limit
        total = await self._workflow_repository.count_by_user_id(user_id)
        workflows = await self._workflow_repository.list_by_user_id(
            user_id=user_id,
            skip=skip,
            limit=limit,
        )
        total_pages = math.ceil(total / limit) if limit else 0
        return workflows, PaginationMeta(
            page=page,
            limit=limit,
            total=total,
            totalPages=total_pages,
            hasNextPage=page < total_pages,
            hasPrevPage=page > 1,
        )
