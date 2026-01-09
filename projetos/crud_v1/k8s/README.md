# Kubernetes Deployment - CRUD V1

## Visão Geral

Deploy completo da aplicação CRUD V1 em cluster Kubernetes local usando kind.

## Arquitetura Kubernetes

```
┌─────────────────────────────────────────────────────────────┐
│                    Namespace: amazon-q                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │  Frontend   │    │   Backend   │    │   MongoDB   │     │
│  │ (NodePort)  │    │ (ClusterIP) │    │ (ClusterIP) │     │
│  │   :30081    │    │    :8003    │    │   :27017    │     │
│  └─────────────┘    └─────────────┘    └─────────────┘     │
│         │                   │                   │          │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │ frontend-   │    │ backend-    │    │ mongodb-    │     │
│  │ deployment  │    │ deployment  │    │ deployment  │     │
│  │ (1 replica) │    │ (2 replicas)│    │ (1 replica) │     │
│  └─────────────┘    └─────────────┘    └─────────────┘     │
│                                                │            │
│                                        ┌─────────────┐     │
│                                        │ mongodb-pvc │     │
│                                        │   (1Gi)     │     │
│                                        └─────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

## Pré-requisitos

### 1. Docker Desktop
```powershell
# Verificar instalação
docker --version
docker compose version
```

### 2. kubectl
```powershell
# Windows (via Chocolatey)
choco install kubernetes-cli

# Ou baixar do site oficial
# https://kubernetes.io/docs/tasks/tools/install-kubectl-windows/

# Verificar instalação
kubectl version --client
```

### 3. kind (Kubernetes in Docker)
```powershell
# Windows (via Chocolatey)
choco install kind

# Ou via Go
go install sigs.k8s.io/kind@latest

# Ou baixar binário
# https://github.com/kubernetes-sigs/kind/releases

# Verificar instalação
kind version
```

## Setup do Cluster kind

### 1. Criar Cluster
```powershell
# Criar cluster com nome específico
kind create cluster --name app-cluster

# Verificar cluster
kubectl cluster-info --context kind-app-cluster
```

### 2. Configurar kubectl Context
```powershell
# Listar contextos
kubectl config get-contexts

# Usar contexto do kind
kubectl config use-context kind-app-cluster

# Verificar nodes
kubectl get nodes
```

### 3. Cluster com Configuração Customizada (Opcional)
```yaml
# kind-config.yaml
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
- role: control-plane
  kubeadmConfigPatches:
  - |
    kind: InitConfiguration
    nodeRegistration:
      kubeletExtraArgs:
        node-labels: "ingress-ready=true"
  extraPortMappings:
  - containerPort: 80
    hostPort: 80
  - containerPort: 443
    hostPort: 443
  - containerPort: 30081
    hostPort: 30081
```

```powershell
# Criar com configuração
kind create cluster --name app-cluster --config kind-config.yaml
```

## Estrutura dos Manifests

```
k8s/
├── namespace.yaml      # Namespace amazon-q
├── mongodb.yaml        # MongoDB + Secret + PVC
├── backend.yaml        # Backend + ConfigMap
├── frontend.yaml       # Frontend + ConfigMap
├── deploy.bat          # Script de deploy
├── status.bat          # Script de status
├── cleanup.bat         # Script de limpeza
└── README.md          # Esta documentação
```

## Recursos Kubernetes

### Namespace
```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: amazon-q
```

### MongoDB
- **Secret**: Credenciais (admin/admin) em base64
- **PVC**: 1Gi de storage persistente
- **Deployment**: 1 replica do MongoDB 7.0
- **Service**: ClusterIP na porta 27017

### Backend
- **ConfigMap**: Variáveis de ambiente
- **Deployment**: 2 replicas do FastAPI
- **Service**: ClusterIP na porta 8003

### Frontend
- **ConfigMap**: URL da API
- **Deployment**: 1 replica do Streamlit
- **Service**: NodePort na porta 30081

## Deploy Automático

### Script deploy.bat
```powershell
# Executar deploy completo
cd k8s
.\deploy.bat
```

O script executa:
1. Testa conectividade com cluster
2. Cria namespace
3. Build das imagens Docker
4. Carrega imagens no kind
5. Aplica todos os manifests
6. Verifica status dos pods

### Deploy Manual
```powershell
# 1. Criar namespace
kubectl apply -f namespace.yaml

# 2. Build das imagens
docker build -t crud-backend:latest -f backend/Dockerfile .
docker build -t crud-frontend:latest -f frontend/Dockerfile .

# 3. Carregar no kind
kind load docker-image crud-backend:latest --name app-cluster
kind load docker-image crud-frontend:latest --name app-cluster

# 4. Aplicar manifests
kubectl apply -f mongodb.yaml
kubectl apply -f backend.yaml
kubectl apply -f frontend.yaml
```

## Verificação e Monitoramento

### Status dos Recursos
```powershell
# Script de status
.\status.bat

# Ou comandos manuais
kubectl get all -n amazon-q
kubectl get pods -n amazon-q -w
kubectl get svc -n amazon-q
```

### Logs
```powershell
# Logs do backend
kubectl logs -n amazon-q deployment/backend -f

# Logs do frontend
kubectl logs -n amazon-q deployment/frontend -f

# Logs do MongoDB
kubectl logs -n amazon-q deployment/mongodb -f
```

### Describe Resources
```powershell
# Detalhes dos pods
kubectl describe pods -n amazon-q

# Detalhes dos services
kubectl describe svc -n amazon-q
```

## Acesso à Aplicação

### Frontend (NodePort)
```
URL: http://localhost:30081
```

### Backend API (Port Forward)
```powershell
# Port forward para acessar API
kubectl port-forward -n amazon-q svc/backend 8003:8003

# Acessar em: http://localhost:8003/docs
```

### MongoDB (Port Forward)
```powershell
# Port forward para MongoDB
kubectl port-forward -n amazon-q svc/mongodb 27017:27017

# Conectar com: mongodb://admin:admin@localhost:27017/crud_db?authSource=admin
```

## Configurações

### Secrets
```yaml
# mongodb-secret
data:
  username: YWRtaW4=  # admin (base64)
  password: YWRtaW4=  # admin (base64)
```

### ConfigMaps
```yaml
# backend-config
data:
  MONGO_HOST: "mongodb"
  MONGO_PORT: "27017"
  MONGO_DB: "crud_db"

# frontend-config
data:
  API_URL: "http://backend:8003/api"
```

### Persistent Volume
```yaml
# mongodb-pvc
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

## Scaling

### Backend Scaling
```powershell
# Escalar backend para 3 replicas
kubectl scale deployment backend -n amazon-q --replicas=3

# Verificar
kubectl get pods -n amazon-q -l app=backend
```

### Frontend Scaling
```powershell
# Escalar frontend para 2 replicas
kubectl scale deployment frontend -n amazon-q --replicas=2
```

## Troubleshooting

### Pods não iniciam
```powershell
# Verificar eventos
kubectl get events -n amazon-q --sort-by='.lastTimestamp'

# Verificar describe
kubectl describe pod <pod-name> -n amazon-q

# Verificar logs
kubectl logs <pod-name> -n amazon-q
```

### Imagens não encontradas
```powershell
# Verificar imagens no kind
docker exec -it app-cluster-control-plane crictl images

# Recarregar imagens
kind load docker-image crud-backend:latest --name app-cluster
kind load docker-image crud-frontend:latest --name app-cluster
```

### Conectividade entre pods
```powershell
# Testar DNS interno
kubectl exec -it <pod-name> -n amazon-q -- nslookup mongodb
kubectl exec -it <pod-name> -n amazon-q -- nslookup backend
```

### Storage Issues
```powershell
# Verificar PVC
kubectl get pvc -n amazon-q

# Verificar PV
kubectl get pv
```

## Limpeza

### Script cleanup.bat
```powershell
.\cleanup.bat
```

### Limpeza Manual
```powershell
# Remover recursos
kubectl delete -f frontend.yaml
kubectl delete -f backend.yaml
kubectl delete -f mongodb.yaml
kubectl delete namespace amazon-q

# Remover cluster kind
kind delete cluster --name app-cluster
```

## Comandos Úteis

### Cluster Management
```powershell
# Listar clusters kind
kind get clusters

# Informações do cluster
kubectl cluster-info

# Nodes do cluster
kubectl get nodes -o wide
```

### Resource Management
```powershell
# Todos os recursos
kubectl get all -n amazon-q

# Recursos com labels
kubectl get pods -n amazon-q -l app=backend

# Watch resources
kubectl get pods -n amazon-q -w
```

### Debug
```powershell
# Exec em pod
kubectl exec -it <pod-name> -n amazon-q -- /bin/bash

# Port forward
kubectl port-forward -n amazon-q pod/<pod-name> 8080:8003

# Proxy para dashboard
kubectl proxy
```

## Melhorias Futuras

### Ingress Controller
```yaml
# nginx-ingress para roteamento
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: crud-ingress
spec:
  rules:
  - host: crud.local
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: frontend
            port:
              number: 8501
```

### Monitoring
- Prometheus + Grafana
- Jaeger para tracing
- ELK Stack para logs

### Security
- Network Policies
- Pod Security Standards
- RBAC
- Service Mesh (Istio)

### CI/CD
- GitHub Actions
- ArgoCD
- Helm Charts
- Kustomize