import secrets
import time


class IdService:
    _alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"

    def create_cuid(self) -> str:
        timestamp = self._to_base36(int(time.time() * 1000))
        random_part = "".join(secrets.choice(self._alphabet) for _ in range(12))
        return f"c{timestamp}{random_part}"

    def _to_base36(self, value: int) -> str:
        if value == 0:
            return "0"

        result = ""
        while value:
            value, index = divmod(value, 36)
            result = self._alphabet[index] + result
        return result
