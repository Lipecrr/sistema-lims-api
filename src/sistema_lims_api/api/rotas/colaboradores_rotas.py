from uuid import UUID, uuid4
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from sistema_lims_api.api.schemas.colaboradores_schemas import (
    ColaboradorCriarRequest,
    ColaboradorResponse,
)
from sistema_lims_api.infraestrutura.banco_dados.conexao import obter_sessao
from sistema_lims_api.infraestrutura.banco_dados.modelos.modelo_colaborador import ModeloColaborador
from sistema_lims_api.infraestrutura.repositorios.repositorio_colaborador import RepositorioColaborador

router = APIRouter(prefix="/colaboradores", tags=["colaboradores"])


def _converter_para_response(colaborador: ModeloColaborador) -> ColaboradorResponse:
    return ColaboradorResponse(
        id=UUID(colaborador.id),
        nome=colaborador.nome,
        cargo=colaborador.cargo,
        departamento=colaborador.departamento,
        status=colaborador.status,
        cpf=colaborador.cpf,
        email=colaborador.email,
        telefone=colaborador.telefone,
        matricula=colaborador.matricula,
        permissao=colaborador.permissao,
        enviar_email=colaborador.enviar_email,
        criado_em=colaborador.criado_em,
        alterado_em=colaborador.alterado_em,
    )


@router.post("/", response_model=ColaboradorResponse, status_code=status.HTTP_201_CREATED)
def criar_colaborador(
    request: ColaboradorCriarRequest,
    sessao: Session = Depends(obter_sessao),
) -> ColaboradorResponse:
    repositorio = RepositorioColaborador(sessao)
    colaborador = ModeloColaborador(
        id=str(uuid4()),
        nome=request.nome,
        cargo=request.cargo,
        departamento=request.departamento,
        status="ATIVO",
        cpf=request.cpf,
        email=request.email,
        telefone=request.telefone,
        matricula=request.matricula,
        permissao=request.permissao,
        senha_temporaria=request.senha_temporaria,
        enviar_email=request.enviar_email,
    )
    colaborador = repositorio.criar(colaborador)
    return _converter_para_response(colaborador)


@router.get("/", response_model=list[ColaboradorResponse])
def listar_colaboradores(sessao: Session = Depends(obter_sessao)) -> list[ColaboradorResponse]:
    repositorio = RepositorioColaborador(sessao)
    colaboradores = repositorio.listar()
    return [_converter_para_response(colaborador) for colaborador in colaboradores]


@router.get("/{colaborador_id}", response_model=ColaboradorResponse)
def obter_colaborador(
    colaborador_id: UUID,
    sessao: Session = Depends(obter_sessao),
) -> ColaboradorResponse:
    repositorio = RepositorioColaborador(sessao)
    colaborador = repositorio.buscar_por_id(colaborador_id)
    if not colaborador:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Colaborador não encontrado")
    return _converter_para_response(colaborador)


@router.delete("/{colaborador_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_colaborador(
    colaborador_id: UUID,
    sessao: Session = Depends(obter_sessao),
) -> None:
    repositorio = RepositorioColaborador(sessao)
    if not repositorio.remover(colaborador_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Colaborador não encontrado")
