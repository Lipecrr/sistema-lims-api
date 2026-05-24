"""
Modelo ORM para metodologias.
"""

from sqlalchemy import Boolean, Column, Integer, JSON, String
from sistema_lims_api.infraestrutura.banco_dados.modelos.modelo_base import ModeloBase


class ModeloMetodologia(ModeloBase):
    __tablename__ = 'metodologias'

    id = Column(String(36), primary_key=True, nullable=False)
    codigo = Column(String(20), nullable=False, unique=True)
    nome = Column(String(255), nullable=False)
    norma = Column(String(100), nullable=False)
    setor = Column(String(100), nullable=False)
    tempo_estimado_minutos = Column(Integer, nullable=False)
    criticidade = Column(String(20), nullable=False)
    obsoleto = Column(Boolean, nullable=False, default=False)
    equipamentos = Column(JSON, nullable=False, default=list)
    reagentes = Column(JSON, nullable=False, default=list)
