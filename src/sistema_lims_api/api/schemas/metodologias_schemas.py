"""
Schemas Pydantic para metodologias.
"""

from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field


class MetodologiaCriarRequest(BaseModel):
    codigo: str = Field(..., min_length=1, max_length=20)
    nome: str = Field(..., min_length=3, max_length=255)
    norma: str = Field(..., min_length=3, max_length=100)
    setor: str = Field(..., min_length=3, max_length=100)
    tempo_estimado_minutos: int = Field(..., ge=1)
    criticidade: str = Field(..., min_length=3, max_length=50)
    equipamentos: list[str] = Field(default_factory=list)
    reagentes: list[str] = Field(default_factory=list)


class MetodologiaResponse(BaseModel):
    id: UUID
    codigo: str
    nome: str
    norma: str
    setor: str
    tempo_estimado_minutos: int
    criticidade: str
    equipamentos: list[str]
    reagentes: list[str]
    obsoleto: bool
    criado_em: datetime
    alterado_em: datetime | None
