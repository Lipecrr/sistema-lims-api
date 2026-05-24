from uuid import UUID
from sqlalchemy.orm import Session
from sistema_lims_api.infraestrutura.banco_dados.modelos.modelo_metodologia import ModeloMetodologia


class RepositorioMetodologia:
    def __init__(self, sessao: Session):
        self.sessao = sessao

    def criar(self, metodologia: ModeloMetodologia) -> ModeloMetodologia:
        self.sessao.add(metodologia)
        self.sessao.commit()
        self.sessao.flush(metodologia)
        return metodologia

    def listar(self) -> list[ModeloMetodologia]:
        return self.sessao.query(ModeloMetodologia).order_by(ModeloMetodologia.nome).all()

    def buscar_por_id(self, id: UUID) -> ModeloMetodologia | None:
        return self.sessao.query(ModeloMetodologia).filter(ModeloMetodologia.id == str(id)).first()

    def remover(self, id: UUID) -> bool:
        metodologia = self.sessao.query(ModeloMetodologia).filter(ModeloMetodologia.id == str(id)).first()
        if not metodologia:
            return False
        metodologia.obsoleto = True
        self.sessao.commit()
        return True
