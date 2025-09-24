from __future__ import annotations
from datetime import datetime
from enum import Enum

from sqlalchemy import Integer, String, Text, Date, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.db.base import Base


class PendenciaTipo(str, Enum):
    MATERIAL = "MATERIAL"
    PRAZO = "PRAZO"
    OUTRO = "OUTRO"


class PendenciaPrioridade(str, Enum):
    BAIXA = "BAIXA"
    MEDIA = "MEDIA"
    ALTA = "ALTA"


class PendenciaStatus(str, Enum):
    ABERTA = "ABERTA"
    EM_ANDAMENTO = "EM_ANDAMENTO"
    FECHADA = "FECHADA"


class Pendencia(Base):
    __tablename__ = "pendencias"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    obra_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("obras.id", ondelete="CASCADE"), index=True, nullable=False
    )

    titulo: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    descricao: Mapped[str | None] = mapped_column(Text, nullable=True)

    tipo: Mapped[str] = mapped_column(String(20), default=PendenciaTipo.OUTRO.value, nullable=False, index=True)
    prioridade: Mapped[str] = mapped_column(String(10), default=PendenciaPrioridade.MEDIA.value, nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(20), default=PendenciaStatus.ABERTA.value, nullable=False, index=True)

    dt_limite: Mapped[Date | None] = mapped_column(Date, nullable=True, index=True)

    responsavel_user_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("users.id"), nullable=True, index=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )
