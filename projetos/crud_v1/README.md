# CRUD V1 - Aplicação Full Stack

## Visão Geral

Aplicação CRUD completa com:
- **Backend**: FastAPI + MongoDB (API REST)
- **Frontend**: Streamlit (Interface Web)
- **Database**: MongoDB 7.0
- **Deploy**: Docker Compose + Kubernetes

## Arquitetura

```
┌─────────────┐    HTTP/REST    ┌─────────────┐    MongoDB    ┌─────────────┐
│  Frontend   │ ──────────────► │   Backend   │ ────────────► │  Database   │
│ (Streamlit) │                 │  (FastAPI)  │               │ (MongoDB)   │
│   :8501     │                 │    :8003    │               │   :27017    │
└─────────────┘                 └─────────────┘               └─────────────┘
```

## Estrutura do Projeto

```
crude_v1/
├── backend/           # API FastAPI
│   ├── app/
│   │   ├── api/        # Rotas da API
│   │   ├── core/       # Configurações
│   │   ├── db/         # Conexão MongoDB
│   │   ├── models/     # Modelos Pydantic
│   │   └── repositories/ # Camada de dados
│   └── Dockerfile
├── frontend/          # Interface Streamlit
│   ├── app.py
│   └── Dockerfile
├── k8s/              # Manifests Kubernetes
├── docker-compose.yml
├── requirements.txt
└── start.bat         # Script de inicialização
```

## Pré-requisitos

- Python 3.10+
- Docker Desktop
- kubectl (para Kubernetes)
- kind (para cluster local)

## Deploy Local (Docker Compose)

### Opção 1: Script Automático
```powershell
.\start.bat
```

### Opção 2: Manual

1. **Subir MongoDB**:
```powershell
docker compose up -d mongodb
```

2. **Instalar dependências**:
```powershell
pip install -r requirements.txt
```

3. **Rodar backend**:
```powershell
$env:PYTHONPATH = "$PWD/backend"
python -m uvicorn app.main:app --app-dir backend --reload --port 8003
```

4. **Rodar frontend**:
```powershell
$env:API_URL = "http://localhost:8003/api"
streamlit run frontend/app.py
```

### Opção 3: Docker Compose Completo
```powershell
docker compose up -d
```

## Deploy Kubernetes

Ver documentação completa em [`k8s/README.md`](k8s/README.md)

```powershell
cd k8s
.\deploy.bat
```

## URLs de Acesso

| Serviço | Local | Docker | Kubernetes |
|---------|-------|--------|-----------|
| Frontend | http://localhost:8501 | http://localhost:8503 | http://localhost:30081 |
| Backend API | http://localhost:8003 | http://localhost:8003 | http://backend:8003 |
| Swagger Docs | http://localhost:8003/docs | http://localhost:8003/docs | - |
| MongoDB | localhost:27017 | localhost:27017 | mongodb:27017 |

## Configuração

### Variáveis de Ambiente

```bash
# MongoDB
MONGO_HOST=localhost
MONGO_PORT=27017
MONGO_USER=admin
MONGO_PASSWORD=admin
MONGO_DB=crud_db

# API
API_URL=http://localhost:8003/api
```

### Arquivo .env (opcional)
```env
MONGO_HOST=localhost
MONGO_PORT=27017
MONGO_USER=admin
MONGO_PASSWORD=admin
MONGO_DB=crud_db
```

## Funcionalidades

- ✅ CRUD completo de itens
- ✅ API REST documentada (Swagger)
- ✅ Interface web responsiva
- ✅ Validação de dados
- ✅ Tratamento de erros
- ✅ Deploy containerizado
- ✅ Deploy Kubernetes

## Documentação Técnica

- [Backend API](backend/README.md)
- [Frontend](frontend/README.md)
- [Kubernetes](k8s/README.md)

## Scripts Utilitários

- `start.bat` - Inicia aplicação completa
- `stop.bat` - Para todos os serviços
- `k8s/deploy.bat` - Deploy no Kubernetes
- `k8s/status.bat` - Status do cluster
- `k8s/cleanup.bat` - Remove recursos do cluster