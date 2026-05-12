from datetime import UTC, datetime
from typing import Any

from sqlalchemy import delete, func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.entities.workflow import Workflow


class WorkflowRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def count_by_user_id(self, user_id: str) -> int:
        result = await self._session.execute(
            select(func.count()).select_from(Workflow).where(Workflow.user_id == user_id)
        )
        return int(result.scalar_one())

    async def list_by_user_id(
        self,
        *,
        user_id: str,
        skip: int,
        limit: int,
    ) -> list[Workflow]:
        result = await self._session.execute(
            select(Workflow)
            .where(Workflow.user_id == user_id)
            .order_by(Workflow.updated_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())

    async def get_by_id_and_user_id(self, *, workflow_id: str, user_id: str) -> Workflow | None:
        result = await self._session.execute(
            select(Workflow).where(
                Workflow.id == workflow_id,
                Workflow.user_id == user_id,
            )
        )
        return result.scalar_one_or_none()

    async def create(
        self,
        *,
        workflow_id: str,
        user_id: str,
        name: str,
        description: str | None,
        blocks: list[dict[str, Any]],
        transform: dict[str, Any] | None,
        liked: bool,
        show_tour: bool,
    ) -> Workflow:
        now = datetime.now(UTC).replace(tzinfo=None)
        workflow = Workflow(
            id=workflow_id,
            user_id=user_id,
            name=name,
            description=description,
            blocks=blocks,
            transform=transform,
            liked=liked,
            show_tour=show_tour,
            created_at=now,
            updated_at=now,
        )
        self._session.add(workflow)
        await self._session.commit()
        await self._session.refresh(workflow)
        return workflow

    async def update_by_id(
        self,
        *,
        workflow_id: str,
        values: dict[str, Any],
    ) -> Workflow | None:
        values["updated_at"] = func.now()
        statement = (
            update(Workflow)
            .where(Workflow.id == workflow_id)
            .values(**values)
            .returning(Workflow)
        )
        result = await self._session.execute(statement)
        await self._session.commit()
        return result.scalar_one_or_none()

    async def update_by_id_and_user_id(
        self,
        *,
        workflow_id: str,
        user_id: str,
        values: dict[str, Any],
    ) -> Workflow | None:
        values["updated_at"] = func.now()
        statement = (
            update(Workflow)
            .where(Workflow.id == workflow_id, Workflow.user_id == user_id)
            .values(**values)
            .returning(Workflow)
        )
        result = await self._session.execute(statement)
        await self._session.commit()
        return result.scalar_one_or_none()

    async def delete_by_id(self, workflow_id: str) -> None:
        await self._session.execute(delete(Workflow).where(Workflow.id == workflow_id))
        await self._session.commit()
