# IMPLEMENTÇÃO DE REST API QUE REALIZA REQUESTS EM UMA API EXTERNA.
from fastapi import FastAPI, HTTPException
from datetime import date
import requests


# função auxiliar que retorna data atual.
def dataAtual():
    return date.today()


# função auxilair que consome API externa e retorna a resposta obtida.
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
