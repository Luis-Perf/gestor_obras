from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.base import get_db
from app.db.models.users import User, UserRole
from app.core.security import get_password_hash, verify_password, create_access_token
from app.domain.schemas.users import UserCreate, TokenOut
from app.domain.schemas.auth import LoginIn      


router = APIRouter(prefix="/auth", tags=["auth"])

# 1) Rota de criação de usuários
@router.post("/create-user")
def create_initial_user(payload: UserCreate, db: Session = Depends(get_db)):
    # verifica se já existe alguém com esse email
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Usuário já existe")

    user = User(
        nome=payload.nome,
        email=payload.email,
        senha_hash=get_password_hash(payload.senha),
        role=payload.role.value,
        ativo=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id": user.id, "email": user.email, "role": user.role}

# 2) rota de login
@router.post("/login", response_model=TokenOut)
def login(payload: LoginIn, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.senha, user.senha_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciais inválidas")
    token = create_access_token(subject=user.email, role=user.role)
    return {"access_token": token, "token_type": "bearer"}

