"""
Modelo ORM para clientes.
"""

from sqlalchemy import Boolean, Column, Integer, String, Text
from sistema_lims_api.infraestrutura.banco_dados.modelos.modelo_base import ModeloBase


class ModeloCliente(ModeloBase):
    __tablename__ = 'clientes'

    id = Column(String(36), primary_key=True, nullable=False)
    logo = Column(String(255), nullable=True, default='')
    nome_empresa_nome_pf = Column(String(255), nullable=False)
    razao_social = Column(String(255), nullable=False)
    nome_fantasia = Column(String(255), nullable=False)
    cnpj_cpf = Column(String(20), nullable=False)
    inscricao_estadual = Column(String(50), nullable=True)
    segmento = Column(String(50), nullable=False)
    cep = Column(String(10), nullable=False)
    logradouro = Column(String(255), nullable=False)
    numero = Column(String(20), nullable=False)
    cidade = Column(String(100), nullable=False)
    estado = Column(String(50), nullable=False)
    telefone = Column(String(20), nullable=False)
    email_faturamento = Column(String(100), nullable=False)
    gerente_conta = Column(String(100), nullable=False)
    condicao_pagamento = Column(String(50), nullable=False)
    limite_credito = Column(String(20), nullable=False)
    observacoes = Column(Text, nullable=True)
    contratos_ativos = Column(Integer, nullable=False, default=0)
    contato_principal = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False, default='ATIVO')
