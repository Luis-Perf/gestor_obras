from enum import Enum
from pydantic import BaseModel, Field, field_validator 

class EtapaObra(str, Enum):
    PRE_OBRA = "PRE_OBRA"
    FUNDACAO = "FUNDACAO"
    ESTRUTURA = "ESTRUTURA"
    ALVENARIA_VEDACAO = "ALVENARIA_VEDACAO"
    COBERTURA = "COBERTURA"
    INSTALACOES = "INSTALACOES"
    ACABAMENTOS = "ACABAMENTOS"
    FINALIZACAO = "FINALIZACAO"

class StatusGeral(str, Enum):
    NAO_INICIADA = "NAO_INICIADA"
    EM_ANDAMENTO = "EM_ANDAMENTO"
    ATRASADA = "ATRASADA"
    PAUSADA = "PAUSADA"
    CONCLUIDA = "CONCLUIDA"
    CANCELADA = "CANCELADA"

class ObraCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=150)
    etapa_atual: EtapaObra = EtapaObra.PRE_OBRA
    foto_uri: str | None = None
    endereco: str | None = None
    bairro: str | None = None
    cep: str | None = None
    condominio: str | None = None
    status_geral: StatusGeral | None = None   
    observacoes: str | None = None

    @field_validator("status_geral", mode="before")
    def _normalize_status(cls, v):
        if v is None:
            return None
        if isinstance(v, str):
            v = v.strip()
            if not v:
                return None
            return v.upper().replace(" ", "_")
        return v

class ObraOut(BaseModel):
    id: int
    nome: str
    etapa_atual: EtapaObra
    foto_uri: str | None = None
    endereco: str | None = None
    bairro: str | None = None
    cep: str | None = None
    condominio: str | None = None
    status_geral: StatusGeral | None = None   
    observacoes: str | None = None
    class Config:
        from_attributes = True

class ObraUpdate(BaseModel):
    nome: str | None = None
    etapa_atual: EtapaObra | None = None
    foto_uri: str | None = None
    endereco: str | None = None
    bairro: str | None = None
    cep: str | None = None
    condominio: str | None = None
    status_geral: StatusGeral | None = None
    observacoes: str | None = None
