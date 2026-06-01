from typing import Optional, Protocol, runtime_checkable
from uuid import UUID

from ..domain.entities import User


@runtime_checkable
class UserRepository(Protocol):
    def get_user_by_id(self, user_id: UUID) -> Optional[User]:
        ...

    def create_user(self, user: User) -> User:
        ... 

    def update_user(self, user: User) -> User:
        ...

    def delete_user(self, user_id: UUID) -> None:
        ...