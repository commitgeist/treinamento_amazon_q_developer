# Frontend - Streamlit Interface

## Visão Geral

Interface web desenvolvida com Streamlit para interação com a API CRUD.

## Tecnologias

- **Streamlit 1.28.1** - Framework web para Python
- **Requests 2.31.0** - Cliente HTTP
- **Python 3.10+** - Linguagem base

## Funcionalidades

### ✅ Operações CRUD
- **Criar**: Formulário na sidebar
- **Listar**: Cards expansíveis
- **Editar**: Formulários inline
- **Excluir**: Botão de confirmação

### ✅ Interface
- Layout responsivo
- Feedback visual (success/error)
- Auto-refresh após operações
- Validação de campos

## Estrutura

```
frontend/
├── app.py        # Aplicação principal
└── Dockerfile    # Container
```

## Configuração

### Variáveis de Ambiente

```bash
API_URL=http://localhost:8003/api  # URL da API backend
```

### Configuração da Página

```python
st.set_page_config(
    page_title="CRUD V1 Frontend",
    page_icon="🧩", 
    layout="centered"
)
```

## Componentes da Interface

### Sidebar - Criação de Itens
```
┌─────────────────┐
│   Novo Item     │
├─────────────────┤
│ Nome: [_______] │
│ Descrição:      │
│ [_____________] │
│ Preço: [_____]  │
│ ☑ Em estoque    │
│                 │
│    [Criar]      │
└─────────────────┘
```

### Main Area - Lista de Itens
```
┌─────────────────────────────────┐
│            Itens                │
├─────────────────────────────────┤
│ ▼ Notebook - R$ 2500.00        │
│   ID: 507f1f77bcf86cd799439011  │
│   Descrição: Notebook Dell      │
│   Em estoque: Sim               │
│   ┌─────┐ ┌─────┐ ┌─────┐      │
│   │Nome │ │Preço│ │Stock│      │
│   └─────┘ └─────┘ └─────┘      │
│   Descrição: [_______________]  │
│   [Salvar] [Excluir]           │
└─────────────────────────────────┘
```

## Funções da API

### list_items()
```python
def list_items():
    r = requests.get(f"{API_URL}/items")
    r.raise_for_status()
    return r.json()
```

### create_item(data)
```python
def create_item(data):
    r = requests.post(f"{API_URL}/items", json=data)
    r.raise_for_status()
    return r.json()
```

### update_item(item_id, data)
```python
def update_item(item_id, data):
    r = requests.put(f"{API_URL}/items/{item_id}", json=data)
    r.raise_for_status()
    return r.json()
```

### delete_item(item_id)
```python
def delete_item(item_id):
    r = requests.delete(f"{API_URL}/items/{item_id}")
    if r.status_code not in (200, 204):
        r.raise_for_status()
```

## Validações

### Campos Obrigatórios
- **Nome**: Não pode estar vazio
- **Preço**: Valor numérico >= 0

### Campos Opcionais
- **Descrição**: Texto livre
- **Em Estoque**: Boolean (padrão: true)

## Tratamento de Erros

### Conexão com API
```python
try:
    items = list_items()
except Exception as e:
    st.error(f"Falha ao carregar itens: {e}")
    items = []
```

### Operações CRUD
```python
try:
    item = create_item(data)
    st.success(f"Criado: {item['name']}")
    st.rerun()
except Exception as e:
    st.error(str(e))
```

## Execução Local

### Desenvolvimento
```powershell
# Definir URL da API
$env:API_URL = "http://localhost:8003/api"

# Executar Streamlit
streamlit run frontend/app.py
```

### Produção
```powershell
streamlit run frontend/app.py --server.port=8501 --server.address=0.0.0.0
```

## Docker

### Build
```powershell
docker build -t crud-frontend:latest -f frontend/Dockerfile .
```

### Run
```powershell
docker run -p 8501:8501 \
  -e API_URL=http://host.docker.internal:8003/api \
  crud-frontend:latest
```

## Componentes Streamlit

### Inputs
- `st.text_input()` - Nome
- `st.text_area()` - Descrição
- `st.number_input()` - Preço
- `st.checkbox()` - Em estoque

### Layout
- `st.sidebar` - Formulário de criação
- `st.columns()` - Layout responsivo
- `st.expander()` - Cards de itens

### Feedback
- `st.success()` - Operação bem-sucedida
- `st.error()` - Erro na operação
- `st.warning()` - Exclusão confirmada

### Controle
- `st.button()` - Ações
- `st.rerun()` - Refresh da página

## Estados e Keys

### Unique Keys
Cada componente usa keys únicos baseados no ID do item:
```python
key=f"n_{item['id']}"  # Nome
key=f"p_{item['id']}"  # Preço
key=f"s_{item['id']}"  # Stock
key=f"d_{item['id']}"  # Descrição
key=f"u_{item['id']}"  # Update button
key=f"del_{item['id']}" # Delete button
```

## Fluxo de Dados

```
1. Usuário acessa página
2. list_items() carrega dados
3. Interface renderiza cards
4. Usuário interage (CRUD)
5. API é chamada
6. st.rerun() atualiza interface
7. Volta ao passo 2
```

## Customização

### Tema
```python
# .streamlit/config.toml
[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
```

### Layout
```python
# Alterar layout para wide
st.set_page_config(layout="wide")
```

## Debugging

### Logs
```python
# Adicionar logs para debug
import logging
logging.basicConfig(level=logging.INFO)
```

### Session State
```python
# Verificar estado da sessão
st.write(st.session_state)
```

### API Status
```python
# Mostrar status da API
st.caption(f"Consumindo API em: {API_URL}")
```

## Performance

### Cache
```python
@st.cache_data
def list_items():
    # Cache dos dados por 60 segundos
    pass
```

### Lazy Loading
- Carregamento sob demanda
- Paginação futura
- Filtros de busca

## Melhorias Futuras

- [ ] Paginação de itens
- [ ] Busca e filtros
- [ ] Upload de imagens
- [ ] Exportação de dados
- [ ] Tema dark/light
- [ ] Confirmação de exclusão
- [ ] Histórico de operações