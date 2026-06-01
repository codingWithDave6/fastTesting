from uuid import UUID

from src.domain.entities import User


class InMemoryUserRepository:
    def __init__(self):
        self._users: dict[UUID, User] = {}
        self._email_index: dict[str, UUID] = {}  # For O(1) email lookups


    def get_user_by_id(self, user_id: UUID):
        return self._users.get(user_id)
    def get_by_email(self, email: str):
        user_id = self._email_index.get(email)
        if user_id:
            return self._users.get(user_id)
        return None
    def create_user(self, user_data):
        self._users[user_data.id] = user_data
        self._email_index[user_data.email] = user_data.id
        return user_data

    def update_user(self, user_id, user_data):
        if user_id in self._users:
            self._users[user_id] = user_data
            self._email_index[user_data.email] = user_data.id
            return user_data
        return None

    def delete_user(self, user_id):
        return self._users.pop(user_id, None)
    
    def get_all_users(self) -> list[User]:
        return list(self._users.values())