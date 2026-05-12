from app.entities.user import User
from app.repositories.user_repository import UserRepository
from app.services.id_service import IdService
from app.services.yandex_auth_service import YandexAuthService


class AuthenticateUserUseCase:
    def __init__(
        self,
        *,
        user_repository: UserRepository,
        yandex_auth_service: YandexAuthService,
        id_service: IdService,
    ) -> None:
        self._user_repository = user_repository
        self._yandex_auth_service = yandex_auth_service
        self._id_service = id_service

    async def execute(self, token: str) -> User | None:
        user_info = await self._yandex_auth_service.get_user_info(token)
        if not user_info:
            return None

        yandex_id = str(user_info.get("id") or "")
        if not yandex_id:
            return None

        existing_user = await self._user_repository.get_by_yandex_id(yandex_id)
        return await self._user_repository.upsert_by_yandex_id(
            user_id=existing_user.id if existing_user else self._id_service.create_cuid(),
            yandex_id=yandex_id,
            email=user_info.get("default_email"),
            display_name=user_info.get("display_name"),
            avatar_url=self._yandex_auth_service.build_avatar_url(
                user_info.get("default_avatar_id")
            ),
        )
