from typing import Literal
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from app.core.config import settings
from sqlalchemy import text
from app.db.base import engine

# --- Import rotas --- 
from app.api.v1 import auth as auth_router
from app.api.v1 import obras as obras_router
from app.api.v1 import users as users_router
from app.api.v1 import obras as obras_router

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)


# --- Response Models ---
class HealthOut(BaseModel):
    status: Literal["ok"]

# --- Handlers ---
class DomainError(Exception):
    def __init__(self, code: str, message: str, http_status: int = 422):
        self.code = code
        self.message = message
        self.http_status = http_status

@app.exception_handler(DomainError)
async def handle_domain_error(_request: Request, exc: DomainError):
    return JSONResponse(
        status_code=exc.http_status,
        content={"error": {"code": exc.code, "message": exc.message}},
    )

app.include_router(auth_router.router)
app.include_router(users_router.router)
app.include_router(obras_router.router)

# --- Rotas ---
@app.get("/health", response_model=HealthOut)
def health():
    return {"status": "ok"}

@app.get("/")
def root():
    return {"message": "API do Gestor de Obras está no ar!"}

@app.get("/db-ping", response_model=HealthOut)
def db_ping():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    return {"status": "ok"}


