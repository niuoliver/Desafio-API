# Teste isolado do comportamento da API externa.

from fastapi import HTTPException
import requests
import pprint

'''

INSTRUÇÕES GERAIS: 
 - compile o programa para visuzalizar a o retorno da API externa.
 
  
'''


def consumoAPI():
    url = r"https://testedefensoriapr.pythonanywhere.com/precos"
    '''Json fornecida pela API externa:
    [
        {"id": 1, "nome": "Triângulo", "tipo": 2, "valor_m2": 2.66},
        {"id": 2, "nome": "Círculo", "tipo": 3, "valor_m2": 1.7}, 
        {"id": 3, "nome": "Retângulo", "tipo": 4, "valor_m2": 4.13}
    ]
    '''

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


testeAPI = consumoAPI()
print("\nReposta da API externa:\n")
pprint.pprint(testeAPI)
