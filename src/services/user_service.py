from models.user import User
from repositories.user_repository import UserRepository


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def create_user(self, user_data: User):
        # Validate user data
        if not user_data.get('username') or not user_data.get('email'):
            raise ValueError("Username and email are required")

        # Create user in the repository
        return self.user_repository.create_user(user_data)

    def get_user(self, user_id):
        # Retrieve user from the repository
        return self.user_repository.get_user_by_id(user_id)

    def update_user(self, user_id, user_data):
        # Validate user data
        if not user_data.get('username') or not user_data.get('email'):
            raise ValueError("Username and email are required")

        # Update user in the repository
        return self.user_repository.update_user(user_id, user_data)

    def delete_user(self, user_id):
        # Delete user from the repository
        return self.user_repository.delete(user_id)