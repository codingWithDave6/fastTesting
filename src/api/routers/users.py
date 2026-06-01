from uuid import UUID

from src.domain.entities import User
from src.application.dto import UserRequestDTO, UserResponseDTO
from fastapi import APIRouter, Depends, HTTPException, status

from src.application.services import UserService
from src.infraestructure.dependencies import get_user_service


router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "",
    response_model=UserResponseDTO,
    status_code=status.HTTP_201_CREATED,
)
async def create_user(
    request: UserRequestDTO,
    service: UserService = Depends(get_user_service),  # <-- inyectado
) -> UserResponseDTO:
    try:
        user = service.create_user(
            email=request.email,
            name=request.name,
            identification=request.identification,
        )        
        return UserResponseDTO(
            id=user.id,
            email=user.email,
            name=user.name,
            identification=user.identification,
            created_at=user.created_at,
        )    
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))



@router.get("/allusers", response_model=list[UserResponseDTO])
async def get_all_users(
    service: UserService = Depends(get_user_service),
) -> list[User]:
    users = service.get_all_users()
    return [(user) for user in users]


@router.get("/{user_id}", response_model=UserResponseDTO)
async def get_user(
    user_id: UUID,
    service: UserService = Depends(get_user_service),
) -> UserResponseDTO:
    user = service.get_user(user_id)  # si agregaste este método
    if not user:

        raise HTTPException(status_code=404, detail="Not found")
    return UserResponseDTO.model_validate(user)


