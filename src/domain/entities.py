from dataclasses import dataclass
import datetime
import uuid



@dataclass
class User:
    """Entidad de dominio pura. No depende de frameworks."""
    id: uuid.UUID
    name: str
    email: str
    identification: int
    created_at: datetime