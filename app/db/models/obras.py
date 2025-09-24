from __future__ import annotations
from datetime import datetime
from enum import Enum                      
from sqlalchemy import String, Text, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from app.db.base import Base

class EtapaObra(str, Enum):             
    PRE_OBRA = "PRE_OBRA"
    FUNDACAO = "FUNDACAO"
    ESTRUTURA = "ESTRUTURA"
    ALVENARIA_VEDACAO = "ALVENARIA_VEDACAO"
    COBERTURA = "COBERTURA"
    INSTALACOES = "INSTALACOES"
    ACABAMENTOS = "ACABAMENTOS"
    FINALIZACAO = "FINALIZACAO"

class Obra(Base):
    __tablename__ = "obras"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(150), nullable=False)

    etapa_atual: Mapped[str] = mapped_column(                 
        String(30),
        default=EtapaObra.PRE_OBRA.value,
        nullable=False,
        index=True,
    )

    foto_uri: Mapped[str | None] = mapped_column(String(300), nullable=True)
    endereco: Mapped[str | None] = mapped_column(String(300), nullable=True)
    bairro: Mapped[str | None] = mapped_column(String(120), nullable=True)
    cep: Mapped[str | None] = mapped_column(String(15), nullable=True)
    condominio: Mapped[str | None] = mapped_column(String(150), nullable=True)
    status_geral: Mapped[str | None] = mapped_column(String(50), nullable=True)
    observacoes: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )
