"""
Schemas Pydantic para colaboradores.
"""

from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field


class ColaboradorCriarRequest(BaseModel):
    nome: str = Field(..., min_length=3, max_length=255)
    cpf: str = Field(..., max_length=14)
    email: str = Field(..., max_length=100)
    telefone: str | None = Field(None, max_length=20)
    cargo: str = Field(..., min_length=3, max_length=100)
    departamento: str = Field(..., min_length=3, max_length=100)
    matricula: str = Field(..., min_length=1, max_length=50)
    permissao: str = Field(..., min_length=3, max_length=50)
    senha_temporaria: str | None = Field(None, max_length=100)
    enviar_email: bool = True


class ColaboradorResponse(BaseModel):
    id: UUID
    nome: str
    cargo: str
    departamento: str
    status: str
    cpf: str
    email: str
    telefone: str | None
    matricula: str
    permissao: str
    enviar_email: bool
    criado_em: datetime
    alterado_em: datetime | None




