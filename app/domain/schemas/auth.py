from pydantic import BaseModel, EmailStr, Field

class LoginIn(BaseModel):
    email: EmailStr
    senha: str = Field(min_length=6, max_length=128)
