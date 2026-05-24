from uuid import UUID, uuid4
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from sistema_lims_api.api.schemas.metodologias_schemas import (
    MetodologiaCriarRequest,
    MetodologiaResponse,
)
from sistema_lims_api.infraestrutura.banco_dados.conexao import obter_sessao
from sistema_lims_api.infraestrutura.banco_dados.modelos.modelo_metodologia import ModeloMetodologia
from sistema_lims_api.infraestrutura.repositorios.repositorio_metodologia import RepositorioMetodologia

router = APIRouter(prefix="/metodologias", tags=["metodologias"])


def _converter_para_response(metodologia: ModeloMetodologia) -> MetodologiaResponse:
    return MetodologiaResponse(
        id=UUID(metodologia.id),
        codigo=metodologia.codigo,
        nome=metodologia.nome,
        norma=metodologia.norma,
        setor=metodologia.setor,
        tempo_estimado_minutos=metodologia.tempo_estimado_minutos,
        criticidade=metodologia.criticidade,
        equipamentos=metodologia.equipamentos,
        reagentes=metodologia.reagentes,
        obsoleto=metodologia.obsoleto,
        criado_em=metodologia.criado_em,
        alterado_em=metodologia.alterado_em,
    )


@router.post("/", response_model=MetodologiaResponse, status_code=status.HTTP_201_CREATED)
def criar_metodologia(
    request: MetodologiaCriarRequest,
    sessao: Session = Depends(obter_sessao),
) -> MetodologiaResponse:
    repositorio = RepositorioMetodologia(sessao)
    metodologia = ModeloMetodologia(
        id=str(uuid4()),
        codigo=request.codigo,
        nome=request.nome,
        norma=request.norma,
        setor=request.setor,
        tempo_estimado_minutos=request.tempo_estimado_minutos,
        criticidade=request.criticidade,
        equipamentos=request.equipamentos,
        reagentes=request.reagentes,
    )
    metodologia = repositorio.criar(metodologia)
    return _converter_para_response(metodologia)


@router.get("/", response_model=list[MetodologiaResponse])
def listar_metodologias(sessao: Session = Depends(obter_sessao)) -> list[MetodologiaResponse]:
    repositorio = RepositorioMetodologia(sessao)
    metodologias = repositorio.listar()
    return [_converter_para_response(metodologia) for metodologia in metodologias]


@router.get("/{metodologia_id}", response_model=MetodologiaResponse)
def obter_metodologia(
    metodologia_id: UUID,
    sessao: Session = Depends(obter_sessao),
) -> MetodologiaResponse:
    repositorio = RepositorioMetodologia(sessao)
    metodologia = repositorio.buscar_por_id(metodologia_id)
    if not metodologia:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Metodologia não encontrada")
    return _converter_para_response(metodologia)


@router.delete("/{metodologia_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_metodologia(
    metodologia_id: UUID,
    sessao: Session = Depends(obter_sessao),
) -> None:
    repositorio = RepositorioMetodologia(sessao)
    if not repositorio.remover(metodologia_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Metodologia não encontrada")
