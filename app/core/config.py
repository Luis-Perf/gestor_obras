from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    APP_NAME: str = Field(default="Gestor de Obras")
    VERSION: str = Field(default="0.1.0")

    DATABASE_URL: str = Field(
        default="postgresql+psycopg://gestor_user:Ararasqwe2@localhost:5432/gestor_obras"
    )
    JWT_SECRET: str = Field(...,env="JWT_SECRET")     
    JWT_ALGORITHM: str = Field(default="HS256", env="JWT_ALGORITHM") 
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60, env="ACCESS_TOKEN_EXPIRE_MINUTES")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
