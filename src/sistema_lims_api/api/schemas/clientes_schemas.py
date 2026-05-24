"""
Schemas Pydantic para clientes.
"""

from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field


class ClienteCriarRequest(BaseModel):
    razao_social: str = Field(..., min_length=3, max_length=255)
    nome_fantasia: str = Field(..., min_length=3, max_length=255)
    cnpj_cpf: str = Field(..., max_length=20)
    inscricao_estadual: str = Field(..., max_length=50)
    segmento: str = Field(..., max_length=50)
    cep: str = Field(..., max_length=10)
    logradouro: str = Field(..., max_length=255)
    numero: str = Field(..., max_length=20)
    cidade: str = Field(..., max_length=100)
    estado: str = Field(..., max_length=50)
    telefone: str = Field(..., max_length=20)
    email_faturamento: str = Field(..., max_length=100)
    gerente_conta: str = Field(..., max_length=100)
    condicao_pagamento: str = Field(..., max_length=50)
    limite_credito: str = Field(..., max_length=20)
    observacoes: str | None = Field(None, max_length=1000)


class ClienteAlterarRequest(BaseModel):
    nome_fantasia: str = Field(..., min_length=3, max_length=255)
    telefone: str = Field(..., max_length=20)
    email_faturamento: str = Field(..., max_length=100)
    condicao_pagamento: str = Field(..., max_length=50)
    observacoes: str | None = Field(None, max_length=1000)


class ClienteResponse(BaseModel):
    id: UUID
    logo: str | None
    nome_empresa_nome_pf: str
    razao_social: str
    nome_fantasia: str
    cnpj_cpf: str
    inscricao_estadual: str
    segmento: str
    cep: str
    logradouro: str
    numero: str
    cidade: str
    estado: str
    telefone: str
    email_faturamento: str
    gerente_conta: str
    condicao_pagamento: str
    limite_credito: str
    observacoes: str | None
    contratos_ativos: int
    contato_principal: str
    status: str
    criado_em: datetime
    alterado_em: datetime | None
