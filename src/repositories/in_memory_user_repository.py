
# In memory REPOSITORY should herede from the UserRepository interface and implement its methods

from typing import Optional

from models.user import User


class InMemoryUserRepository:
    def __init__(self):
        self.users = {}

    def get_user_by_id(self, user_id: str) -> Optional[User]:
        return self.users.get(user_id)

    def create_user(self, user: User) -> User:
        self.users[user.id] = user
        return user

    def update_user(self, user: User) -> User:
        if user.id in self.users:
            self.users[user.id] = user
            return user
        else:
            raise ValueError("User not found")

    def delete_user(self, user_id: str) -> None:
        if user_id in self.users:
            del self.users[user_id]
        else:
            raise ValueError("User not found")