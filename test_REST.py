from fastapi.testclient import TestClient
from main import app

'''

INSTRUÇÕES GERAIS: 
 - inicie o servidor com "uvicorn main:app --reload" na raiz do projeto.
 - execute os testes com "pytest -v" na raiz do projeto.
 
  
'''

cliente = TestClient(app)


# teste da rota principal
def test_home():

    resposta = cliente.get("/")

    assert resposta.status_code == 200

    assert resposta.json() == {
        "menssagem": "API está online. Acesse /docs para ver a documentação."
    }


# testa rota de consumo da API externa
def test_consumo():

    resposta = cliente.get("/info-tapetes")

    assert resposta.status_code == 200

    dados = resposta.json()

    assert len(dados) > 0
