# Desafio - API REST

## Tecnologias

- Python
- FastAPI
- Requests
- Uvicorn
- httpx
- pytest
---

## Como executar

### Criar ambiente virtual

python -m venv venv

### Ativar ambiente

Windows:
venv\Scripts\activate

Linux/Mac:
source venv/bin/activate

### Instalar dependências

pip install -r requirements.txt

### Rodar aplicação

uvicorn main:app --reload

---
## Testes

Compilar arquivo APIexterna_teste.py
pytest -v na raiz do projeto

## Swagger

http://127.0.0.1:8000/docs

---

## Endpoint

GET info-tapetes/?data_param=aaaa-mm-dd

Parâmetro data_param é opcional. Caso não inserido, ou não inserido corretamente, API retorna data de acesso.
