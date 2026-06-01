
from typing import Optional

from typing_extensions import Protocol

from models.user import User


class UserRepository(Protocol):
    def get_user_by_id(self, user_id: str) -> Optional[User]:
        ...

    def create_user(self, user: User) -> User:
        ...

    def update_user(self, user: User) -> User:
        ...

    def delete_user(self, user_id: str) -> None:
        ...