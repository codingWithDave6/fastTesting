from datetime import datetime
from uuid import UUID, uuid4

from ..domain.entities import User
from ..domain.protocols import UserRepository


class UserService:
    def __init__(self, repository: UserRepository):
        self._repository = repository

    def create_user(self, email: str, name: str, identification: int) -> User:
        """Crea un usuario. Los parámetros DEBEN llamarse email y name."""
        if self._repository.get_by_email(email):
            raise ValueError(f"User with email {email} already exists")

        user = User(
            id=uuid4(),
            email=email,
            name=name,
            identification=identification,
            created_at=datetime.now()
        )
        
        self._repository.create_user(user)
        return user

    def get_user(self, user_id: UUID) -> User:
        # Retrieve user from the repository
        return self._repository.get_user_by_id(user_id)

    def update_user(self, user_id: UUID, user_data: User) -> User:
        # Validate user data
        if not user_data.name or not user_data.email:
            raise ValueError("Name and email are required")

        # Update user in the repository
        return self._repository.update(user_id, user_data)

    def delete_user(self, user_id: UUID):
        # Delete user from the repository
        return self._repository.delete(user_id)
    
    def get_all_users(self) -> list[User]:
        # This method would require an implementation in the repository to fetch all users
        return self._repository.get_all_users()