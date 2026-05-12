from typing import Any

from app.core.config import Settings
from app.services.yandex_auth_service import YandexAuthService
from app.use_cases.exceptions import UseCaseError


class ExchangeYandexCodeUseCase:
    def __init__(
        self,
        *,
        settings: Settings,
        yandex_auth_service: YandexAuthService,
    ) -> None:
        self._settings = settings
        self._yandex_auth_service = yandex_auth_service

    async def execute(self, code: str) -> dict[str, Any]:
        if not self._settings.yandex_client_id or not self._settings.yandex_client_secret:
            raise UseCaseError("Yandex OAuth credentials not configured", 500)

        if not code:
            raise UseCaseError("Authorization code is required", 400)

        status_code, data = await self._yandex_auth_service.exchange_code(
            code=code,
            client_id=self._settings.yandex_client_id,
            client_secret=self._settings.yandex_client_secret,
        )
        if status_code >= 400:
            raise UseCaseError("Failed to exchange code for token", status_code, data)

        if not data.get("access_token"):
            raise UseCaseError("Token not received from Yandex", 400)

        return data
