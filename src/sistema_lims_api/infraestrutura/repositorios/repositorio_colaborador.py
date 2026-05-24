from uuid import UUID
from sqlalchemy.orm import Session
from sistema_lims_api.infraestrutura.banco_dados.modelos.modelo_colaborador import ModeloColaborador


class RepositorioColaborador:
    def __init__(self, sessao: Session):
        self.sessao = sessao

    def criar(self, colaborador: ModeloColaborador) -> ModeloColaborador:
        self.sessao.add(colaborador)
        self.sessao.commit()
        self.sessao.flush(colaborador)
        return colaborador

    def editar(self, id: UUID, dados: dict) -> bool:
        colaborador = self.sessao.query(ModeloColaborador).filter(ModeloColaborador.id == str(id)).first()
        if not colaborador:
            return False
        for chave, valor in dados.items():
            setattr(colaborador, chave, valor)
        self.sessao.commit()
        return True

    def listar(self) -> list[ModeloColaborador]:
        return self.sessao.query(ModeloColaborador).order_by(ModeloColaborador.nome).all()

    def buscar_por_id(self, id: UUID) -> ModeloColaborador | None:
        return self.sessao.query(ModeloColaborador).filter(ModeloColaborador.id == str(id)).first()

    def remover(self, id: UUID) -> bool:
        colaborador = self.sessao.query(ModeloColaborador).filter(ModeloColaborador.id == str(id)).first()
        if not colaborador:
            return False
        colaborador.status = 'Inativo'
        self.sessao.commit()
        return True
