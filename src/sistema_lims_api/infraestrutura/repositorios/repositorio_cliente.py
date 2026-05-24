from uuid import UUID
from sqlalchemy.orm import Session
from sistema_lims_api.infraestrutura.banco_dados.modelos.modelo_cliente import ModeloCliente


class RepositorioCliente:
    def __init__(self, sessao: Session):
        self.sessao = sessao

    def criar(self, cliente: ModeloCliente) -> ModeloCliente:
        self.sessao.add(cliente)
        self.sessao.commit()
        self.sessao.flush(cliente)
        return cliente

    def editar(self, id: UUID, dados: dict) -> bool:
        cliente = self.sessao.query(ModeloCliente).filter(ModeloCliente.id == str(id)).first()
        if not cliente:
            return False

        for chave, valor in dados.items():
            setattr(cliente, chave, valor)

        self.sessao.commit()
        return True

    def listar(self) -> list[ModeloCliente]:
        return self.sessao.query(ModeloCliente).order_by(ModeloCliente.nome_empresa_nome_pf).all()

    def buscar_por_id(self, id: UUID) -> ModeloCliente | None:
        return self.sessao.query(ModeloCliente).filter(ModeloCliente.id == str(id)).first()

    def remover(self, id: UUID) -> bool:
        cliente = self.sessao.query(ModeloCliente).filter(ModeloCliente.id == str(id)).first()
        if not cliente:
            return False
        cliente.status = 'INATIVO'
        self.sessao.commit()
        return True
