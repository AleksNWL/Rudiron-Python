from typing import Any

import httpx


class YandexAuthService:
    _token_url = "https://oauth.yandex.ru/token"
    _userinfo_url = "https://login.yandex.ru/info"

    async def exchange_code(
        self,
        *,
        code: str,
        client_id: str,
        client_secret: str,
    ) -> tuple[int, dict[str, Any]]:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.post(
                self._token_url,
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                data={
                    "grant_type": "authorization_code",
                    "code": code,
                    "client_id": client_id,
                    "client_secret": client_secret,
                },
            )

        data = response.json()
        return response.status_code, data

    async def get_user_info(self, token: str) -> dict[str, Any] | None:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(
                self._userinfo_url,
                headers={"Authorization": f"OAuth {token}"},
            )

        if response.status_code != 200:
            return None
        return response.json()

    def build_avatar_url(self, avatar_id: str | None) -> str | None:
        if not avatar_id:
            return None
        return f"https://avatars.yandex.net/get-yapic/{avatar_id}/islands-200"
