# IMPLEMENTÇÃO DE REST API QUE REALIZA REQUESTS EM UMA API EXTERNA.
from fastapi import FastAPI, HTTPException
from datetime import date
from typing import Optional
import requests

'''
INSTRUÇÕES GERAIS: 
 - inicie o servidor com "uvicorn main:app --reload" na raiz do projeto.
 - acesse o link "" para visualizar a home page da API.
 - acesso o link "/docs" para visualizar a documentação da API. 
'''


# Função auxiliar que retorna data atual.
def dataAtual():
    return date.today()


# Função auxilair que consome API externa e retorna a resposta obtida.
def consomeAPI():
    url = r"https://testedefensoriapr.pythonanywhere.com/precos"

    # condicionais para tratamento de erros:
    try:
        resposta = requests.get(url)

        # dispara menságem de erro automaticamente se o status code for 400 ou 500.
        resposta.raise_for_status()

        # em caso de status code 200, deu certo. Retorna contúdo da API em formato JSon.
        return resposta.json()

    # Caso um erro do tipo HTTPError acontecer, caputara o erro e salva todas as informações na variável "erro".
    except requests.exceptions.HTTPError as erro:
        # retorno com erros 404 ou 500:
        raise HTTPException(
            status_code=erro.response.status_code,
            detail=f"Erro retornado pela API extena: {erro}"
        )
    except requests.exceptions.RequestException:
        # API externa fora do ar.
        raise HTTPException(
            status_code=503,
            detail="Não foi possível conectar com a API."
        )


# Implementação da API Rest.
app = FastAPI(
    title="API-Desafio.",
    description="Consumindo dados de uma API externa e adicionando data atual.",
    version="1.0.0."
)


# Rotas da API:
@app.get("/")
def home_page():
    return {"menssagem": "API está online. Acesse /docs para ver a documentação."}


@app.get("/info-tapetes")
def consumirAPI(data_param: Optional[date] = None):
    if data_param == None:
        data_param = dataAtual()

    return {
        "Data de acesso": data_param,
        "Resposta da API": consomeAPI()
    }
