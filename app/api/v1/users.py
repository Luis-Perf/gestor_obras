from fastapi import APIRouter, Depends
from app.db.models.users import User
from app.core.security import get_current_user
from app.domain.schemas.users import UserOut

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me", response_model=UserOut)
def me(current: User = Depends(get_current_user)): # Em caso de token inválido, a dependência bloqueia
    return current
