from fastapi import APIRouter

from models.user import User
from repositories.user_repository import UserRepository
from services.user_service import UserService


router = APIRouter(prefix="/users", tags=["users"])

_user_repository = UserRepository()
_user_service = UserService(_user_repository)

@router.post("/createUser", response_model=User, status_code=201)
def create_user(user: User):
    return _user_service.create_user(user)