# Backend API - FastAPI + MongoDB

## Visão Geral

API REST desenvolvida com FastAPI e MongoDB para operações CRUD de itens.

## Arquitetura

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py           # Aplicação principal
│   ├── api/
│   │   └── routes.py     # Endpoints da API
│   ├── core/
│   │   └── config.py     # Configurações
│   ├── db/
│   │   └── mongo.py      # Conexão MongoDB
│   ├── models/
│   │   └── item.py       # Modelos Pydantic
│   └── repositories/
│       └── item_repo.py  # Camada de dados
└── Dockerfile
```

## Tecnologias

- **FastAPI 0.104.1** - Framework web moderno
- **Motor 3.3.1** - Driver MongoDB assíncrono
- **Pydantic 2.5.0** - Validação de dados
- **Uvicorn 0.24.0** - Servidor ASGI

## Endpoints da API

### Items

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/items` | Criar item |
| GET | `/api/items` | Listar itens |
| GET | `/api/items/{id}` | Obter item por ID |
| PUT | `/api/items/{id}` | Atualizar item |
| DELETE | `/api/items/{id}` | Excluir item |

### Health Check

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/health` | Status da aplicação |

## Modelos de Dados

### ItemCreate
```json
{
  "name": "string",
  "description": "string",
  "price": 0.0,
  "in_stock": true
}
```

### ItemUpdate
```json
{
  "name": "string",
  "description": "string", 
  "price": 0.0,
  "in_stock": true
}
```

### ItemDB (Response)
```json
{
  "id": "string",
  "name": "string",
  "description": "string",
  "price": 0.0,
  "in_stock": true
}
```

## Configuração

### Variáveis de Ambiente

```bash
MONGO_HOST=localhost      # Host do MongoDB
MONGO_PORT=27017         # Porta do MongoDB
MONGO_USER=admin         # Usuário do MongoDB
MONGO_PASSWORD=admin     # Senha do MongoDB
MONGO_DB=crud_db         # Nome do banco
```

### CORS

Configurado para aceitar requisições de:
- http://localhost
- http://localhost:8000
- http://127.0.0.1:8000
- http://localhost:8501
- http://127.0.0.1:8501

## Execução Local

### Desenvolvimento
```powershell
# Definir PYTHONPATH
$env:PYTHONPATH = "$PWD/backend"

# Executar com reload
python -m uvicorn app.main:app --app-dir backend --reload --port 8003
```

### Produção
```powershell
python -m uvicorn app.main:app --app-dir backend --host 0.0.0.0 --port 8003
```

## Docker

### Build
```powershell
docker build -t crud-backend:latest -f backend/Dockerfile .
```

### Run
```powershell
docker run -p 8003:8003 \
  -e MONGO_HOST=host.docker.internal \
  crud-backend:latest
```

## Estrutura de Código

### main.py
- Configuração da aplicação FastAPI
- Middleware CORS
- Inclusão de rotas
- Health check endpoint

### routes.py
- Definição de todos os endpoints
- Validação de entrada
- Tratamento de erros HTTP
- Documentação automática

### config.py
- Configurações via Pydantic Settings
- Variáveis de ambiente
- URI de conexão MongoDB

### mongo.py
- Cliente MongoDB assíncrono
- Gerenciamento de conexão
- Função de dependência para injeção

### item_repo.py
- Operações CRUD no MongoDB
- Conversão ObjectId ↔ string
- Validação de IDs
- Paginação

### item.py
- Modelos Pydantic para validação
- Schemas de entrada e saída
- Validações de campo

## Validações

### Nome
- Obrigatório
- Mínimo: 1 caractere
- Máximo: 100 caracteres

### Descrição
- Opcional
- Máximo: 500 caracteres

### Preço
- Obrigatório
- Valor >= 0

### Em Estoque
- Boolean
- Padrão: true

## Tratamento de Erros

| Status | Descrição |
|--------|-----------|
| 200 | Sucesso |
| 201 | Criado |
| 204 | Sem conteúdo (delete) |
| 400 | Dados inválidos |
| 404 | Item não encontrado |
| 422 | Erro de validação |
| 500 | Erro interno |

## Logs e Monitoramento

### Health Check
```bash
curl http://localhost:8003/health
# Response: {"status": "ok"}
```

### Swagger UI
Acesse: http://localhost:8003/docs

### ReDoc
Acesse: http://localhost:8003/redoc

## Testes

### Teste Manual via cURL

```bash
# Criar item
curl -X POST http://localhost:8003/api/items \
  -H "Content-Type: application/json" \
  -d '{"name":"Notebook","price":2500.0,"in_stock":true}'

# Listar itens
curl http://localhost:8003/api/items

# Obter item
curl http://localhost:8003/api/items/{id}

# Atualizar item
curl -X PUT http://localhost:8003/api/items/{id} \
  -H "Content-Type: application/json" \
  -d '{"name":"Notebook Dell","price":2800.0}'

# Excluir item
curl -X DELETE http://localhost:8003/api/items/{id}
```

## Performance

### Conexão MongoDB
- Pool de conexões assíncronas
- Reutilização de cliente
- Timeout configurável

### Paginação
- Parâmetros: `skip` e `limit`
- Padrão: 50 itens por página
- Ordenação por ID decrescente

## Segurança

### Validação
- Pydantic para validação automática
- Sanitização de entrada
- Validação de ObjectId

### CORS
- Configurado para desenvolvimento
- Ajustar para produção

### Variáveis Sensíveis
- Usar variáveis de ambiente
- Não commitar credenciais
- Configurar secrets no K8s