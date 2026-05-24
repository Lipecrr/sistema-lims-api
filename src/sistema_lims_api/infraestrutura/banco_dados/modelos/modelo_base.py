"""
Classe base para todos os modelos ORM.
"""

from datetime import datetime
from sqlalchemy import Column, DateTime
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Classe base para todos os modelos ORM."""
    pass


class ModeloBase(Base):
    """Classe abstrata com campos de auditoria."""

    __abstract__ = True

    criado_em = Column(DateTime, nullable=False, default=datetime.now)
    alterado_em = Column(DateTime, nullable=True, onupdate=datetime.now)
