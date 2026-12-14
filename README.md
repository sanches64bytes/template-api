# Modelo de API com FastAPI

Modelo de projeto em Python para iniciar APIs com FastAPI. A estrutura já separa rotas, validação de dados, regras de negócio e acesso ao banco de dados. O arquivo `app/main.py` está vazio e serve como ponto de partida para a primeira rota.

## Configuração

Você precisa do [uv](https://docs.astral.sh/uv/getting-started/installation/) e do Python 3.14, versão indicada em `.python-version`. Na raiz do repositório, execute:

```bash
uv sync
```

O `uv` cria o ambiente virtual em `.venv`, instala as dependências do `pyproject.toml` e atualiza o `uv.lock` se necessário. Se o Python 3.14 ainda não estiver disponível, o `uv` pode instalá-lo automaticamente.

## Primeira rota

Adicione este exemplo a [`app/main.py`](app/main.py):

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
```

Inicie o servidor de desenvolvimento com recarga automática:

```bash
uv run --with uvicorn uvicorn app.main:app --reload
```

O `--with uvicorn` disponibiliza o servidor para essa execução. Depois de iniciá-lo, abra [a documentação interativa](http://127.0.0.1:8000/docs) ou consulte a rota em outro terminal:

```bash
curl http://127.0.0.1:8000/health
```

A resposta esperada é `{"status":"ok"}`.

## Estrutura do projeto

| Caminho | Responsabilidade |
| --- | --- |
| `app/main.py` | Criar a instância do FastAPI e registrar as rotas. |
| `app/routers/` | Definir os endpoints da API. |
| `app/schemas/` | Definir os dados recebidos e retornados pelas rotas. |
| `app/services/` | Implementar as regras de negócio. |
| `app/repositories/` | Implementar as operações de acesso aos dados. |
| `app/models/` | Representar as entidades persistidas. |
| `pyproject.toml` | Declarar os metadados e as dependências do projeto. |
| `uv.lock` | Registrar as versões resolvidas das dependências. |

A pasta `.vscode/` contém configurações opcionais do editor para ocultar arquivos e pastas auxiliares no explorador.
