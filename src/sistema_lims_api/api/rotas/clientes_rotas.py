from uuid import UUID, uuid4
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from sistema_lims_api.api.schemas.clientes_schemas import (
    ClienteCriarRequest,
    ClienteResponse,
    ClienteAlterarRequest,
)
from sistema_lims_api.infraestrutura.banco_dados.conexao import obter_sessao
from sistema_lims_api.infraestrutura.banco_dados.modelos.modelo_cliente import ModeloCliente
from sistema_lims_api.infraestrutura.repositorios.repositorio_cliente import RepositorioCliente

router = APIRouter(prefix="/clientes", tags=["clientes"])


def _converter_para_response(cliente: ModeloCliente) -> ClienteResponse:
    return ClienteResponse(
        id=UUID(cliente.id),
        logo=cliente.logo,
        nome_empresa_nome_pf=cliente.nome_empresa_nome_pf,
        razao_social=cliente.razao_social,
        nome_fantasia=cliente.nome_fantasia,
        cnpj_cpf=cliente.cnpj_cpf,
        inscricao_estadual=cliente.inscricao_estadual,
        segmento=cliente.segmento,
        cep=cliente.cep,
        logradouro=cliente.logradouro,
        numero=cliente.numero,
        cidade=cliente.cidade,
        estado=cliente.estado,
        telefone=cliente.telefone,
        email_faturamento=cliente.email_faturamento,
        gerente_conta=cliente.gerente_conta,
        condicao_pagamento=cliente.condicao_pagamento,
        limite_credito=cliente.limite_credito,
        observacoes=cliente.observacoes,
        contratos_ativos=cliente.contratos_ativos,
        contato_principal=cliente.contato_principal,
        status=cliente.status,
        criado_em=cliente.criado_em,
        alterado_em=cliente.alterado_em,
    )


@router.post("/", response_model=ClienteResponse, status_code=status.HTTP_201_CREATED)
def criar_cliente(
    request: ClienteCriarRequest,
    sessao: Session = Depends(obter_sessao),
) -> ClienteResponse:
    repositorio = RepositorioCliente(sessao)
    cliente = ModeloCliente(
        id=str(uuid4()),
        logo=None,
        nome_empresa_nome_pf=request.nome_fantasia,
        razao_social=request.razao_social,
        nome_fantasia=request.nome_fantasia,
        cnpj_cpf=request.cnpj_cpf,
        inscricao_estadual=request.inscricao_estadual,
        segmento=request.segmento,
        cep=request.cep,
        logradouro=request.logradouro,
        numero=request.numero,
        cidade=request.cidade,
        estado=request.estado,
        telefone=request.telefone,
        email_faturamento=request.email_faturamento,
        gerente_conta=request.gerente_conta,
        condicao_pagamento=request.condicao_pagamento,
        limite_credito=request.limite_credito,
        observacoes=request.observacoes,
        contratos_ativos=0,
        contato_principal=request.gerente_conta,
        status="ATIVO",
    )
    cliente = repositorio.criar(cliente)
    return _converter_para_response(cliente)


@router.get("/", response_model=list[ClienteResponse])
def listar_clientes(sessao: Session = Depends(obter_sessao)) -> list[ClienteResponse]:
    repositorio = RepositorioCliente(sessao)
    clientes = repositorio.listar()
    return [_converter_para_response(cliente) for cliente in clientes]


@router.get("/{cliente_id}", response_model=ClienteResponse)
def obter_cliente(
    cliente_id: UUID,
    sessao: Session = Depends(obter_sessao),
) -> ClienteResponse:
    repositorio = RepositorioCliente(sessao)
    cliente = repositorio.buscar_por_id(cliente_id)
    if not cliente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente não encontrado")
    return _converter_para_response(cliente)


@router.put("/{cliente_id}", response_model=ClienteResponse)
def atualizar_cliente(
    cliente_id: UUID,
    request: ClienteAlterarRequest,
    sessao: Session = Depends(obter_sessao),
) -> ClienteResponse:
    repositorio = RepositorioCliente(sessao)
    sucesso = repositorio.editar(cliente_id, request.model_dump())
    if not sucesso:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente não encontrado")
    cliente = repositorio.buscar_por_id(cliente_id)
    return _converter_para_response(cliente)


@router.delete("/{cliente_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_cliente(cliente_id: UUID, sessao: Session = Depends(obter_sessao)) -> None:
    repositorio = RepositorioCliente(sessao)
    if not repositorio.remover(cliente_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente não encontrado")
