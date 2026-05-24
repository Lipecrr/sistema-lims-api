"""
Modelo ORM para colaboradores.
"""

from sqlalchemy import Boolean, Column, String
from sistema_lims_api.infraestrutura.banco_dados.modelos.modelo_base import ModeloBase


class ModeloColaborador(ModeloBase):
    __tablename__ = 'colaboradores'

    id = Column(String(36), primary_key=True, nullable=False)
    nome = Column(String(255), nullable=False)
    cargo = Column(String(100), nullable=False)
    departamento = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False, default='Ativo')
    cpf = Column(String(14), nullable=False)
    email = Column(String(100), nullable=False)
    telefone = Column(String(20), nullable=True)
    matricula = Column(String(50), nullable=False)
    permissao = Column(String(50), nullable=False)
    senha_temporaria = Column(String(100), nullable=True)
    enviar_email = Column(Boolean, nullable=False, default=True)
