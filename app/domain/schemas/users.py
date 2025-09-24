from enum import Enum
from pydantic import BaseModel, EmailStr, Field

# Enum para as roles
class UserRole(str, Enum):
    ENGENHEIRO = "ENGENHEIRO"
    SUPRIMENTOS = "SUPRIMENTOS"

# Corpo da requisição para criar o primeiro usuário
class UserCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=120)
    email: EmailStr
    senha: str = Field(min_length=6, max_length=128)
    role: UserRole

# Resposta do back para o front sobre o usuário
class UserOut(BaseModel):
    id: int
    nome: str
    email: EmailStr
    role: str
    class Config:
        from_attributes = True

# Resposta do login
class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

