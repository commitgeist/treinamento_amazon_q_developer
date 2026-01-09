@echo off
echo Fazendo deploy da aplicacao CRUD V1 no Kubernetes...

echo [1/5] Testando conectividade com cluster...
kubectl cluster-info
if %errorlevel% neq 0 (
    echo Erro: Cluster Kubernetes nao acessivel
    pause
    exit /b 1
)

echo [2/5] Criando namespace...
kubectl apply -f namespace.yaml

echo [3/5] Fazendo build das imagens Docker...
docker build -t crud-backend:latest -f backend/Dockerfile .
docker build -t crud-frontend:latest -f frontend/Dockerfile .

echo [4/5] Carregando imagens no kind...
kind load docker-image crud-backend:latest --name app-cluster
kind load docker-image crud-frontend:latest --name app-cluster

echo [5/5] Aplicando manifestos...
kubectl apply -f mongodb.yaml
kubectl apply -f backend.yaml
kubectl apply -f frontend.yaml

echo.
echo ========================================
echo Deploy concluido!
echo Verificando status dos pods...
kubectl get pods -n amazon-q
echo.
echo Frontend disponivel em: http://localhost:30081
echo ========================================
pause