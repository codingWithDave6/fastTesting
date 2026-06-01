from fastapi import Depends

from ..application.services import UserService
from ..domain.protocols import UserRepository
from ..infraestructure.repositories.in_memory import InMemoryUserRepository


_in_memory_repo_instance: InMemoryUserRepository | None = None

def _get_repo_instance() -> InMemoryUserRepository:
    global _in_memory_repo_instance
    if _in_memory_repo_instance is None:
        _in_memory_repo_instance = InMemoryUserRepository()
    return _in_memory_repo_instance


# ─── Factorías para FastAPI Depends ───
def get_user_repository() -> UserRepository:
    """Factory: resuelve la implementación concreta del repositorio."""
    return _get_repo_instance()


def get_user_service(
    repository: UserRepository = Depends(get_user_repository)
) -> UserService:
    """Factory: compone el servicio con sus dependencias inyectadas."""
    return UserService(repository=repository)