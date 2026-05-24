"""
Ponto de entrada principal da aplicação

Este módulo é o entry point para rodar a aplicação com uvicorn.

Uso: 
    uvicorn sistema_lims_api.principal:app --reload
Ou para produção:
    uvicorn sistema_lims_api.principal:app --host 0.0.0.0 --port 8000
"""


from sistema_lims_api.api.app import app


__all__ = ["app"]

