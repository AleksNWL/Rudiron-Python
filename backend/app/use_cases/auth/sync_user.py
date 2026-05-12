from app.entities.user import User
from app.repositories.user_repository import UserRepository
from app.services.id_service import IdService
from app.use_cases.exceptions import UseCaseError


class SyncUserUseCase:
    def __init__(
        self,
        *,
        user_repository: UserRepository,
        id_service: IdService,
    ) -> None:
        self._user_repository = user_repository
        self._id_service = id_service

    async def execute(
        self,
        *,
        yandex_id: str,
        email: str | None,
        display_name: str | None,
        avatar_url: str | None,
    ) -> User:
        if not yandex_id:
            raise UseCaseError("yandexId is required and must be a string", 400)

        existing_user = await self._user_repository.get_by_yandex_id(yandex_id)
        return await self._user_repository.upsert_by_yandex_id(
            user_id=existing_user.id if existing_user else self._id_service.create_cuid(),
            yandex_id=yandex_id,
            email=email,
            display_name=display_name,
            avatar_url=avatar_url,
        )
