from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.entities.user import User


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_yandex_id(self, yandex_id: str) -> User | None:
        result = await self._session.execute(
            select(User).where(User.yandex_id == yandex_id)
        )
        return result.scalar_one_or_none()

    async def upsert_by_yandex_id(
        self,
        *,
        user_id: str,
        yandex_id: str,
        email: str | None,
        display_name: str | None,
        avatar_url: str | None,
    ) -> User:
        statement = (
            insert(User)
            .values(
                id=user_id,
                yandex_id=yandex_id,
                email=email,
                display_name=display_name,
                avatar_url=avatar_url,
                created_at=func.now(),
                updated_at=func.now(),
            )
            .on_conflict_do_update(
                index_elements=[User.yandex_id],
                set_={
                    User.email: email,
                    User.display_name: display_name,
                    User.avatar_url: avatar_url,
                    User.updated_at: func.now(),
                },
            )
            .returning(User)
        )
        result = await self._session.execute(statement)
        await self._session.commit()
        return result.scalar_one()
