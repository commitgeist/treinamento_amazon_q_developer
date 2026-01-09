@echo off
echo ========================================
echo    Setup Cluster kind - CRUD V1
echo ========================================
echo.

echo [1/6] Verificando pre-requisitos...

echo Verificando Docker...
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: Docker nao encontrado. Instale Docker Desktop.
    echo Download: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)
echo ✓ Docker OK

echo Verificando kubectl...
kubectl version --client >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: kubectl nao encontrado.
    echo Instale via: choco install kubernetes-cli
    echo Ou baixe de: https://kubernetes.io/docs/tasks/tools/install-kubectl-windows/
    pause
    exit /b 1
)
echo ✓ kubectl OK

echo Verificando kind...
kind version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: kind nao encontrado.
    echo Instale via: choco install kind
    echo Ou baixe de: https://github.com/kubernetes-sigs/kind/releases
    pause
    exit /b 1
)
echo ✓ kind OK

echo.
echo [2/6] Verificando cluster existente...
kind get clusters | findstr "app-cluster" >nul 2>&1
if %errorlevel% equ 0 (
    echo Cluster 'app-cluster' ja existe.
    set /p choice="Deseja recriar? (s/N): "
    if /i "%choice%"=="s" (
        echo Removendo cluster existente...
        kind delete cluster --name app-cluster
    ) else (
        echo Usando cluster existente.
        goto :configure_kubectl
    )
)

echo.
echo [3/6] Criando cluster kind...
kind create cluster --name app-cluster
if %errorlevel% neq 0 (
    echo ERRO: Falha ao criar cluster
    pause
    exit /b 1
)
echo ✓ Cluster criado com sucesso

:configure_kubectl
echo.
echo [4/6] Configurando kubectl...
kubectl config use-context kind-app-cluster
if %errorlevel% neq 0 (
    echo ERRO: Falha ao configurar kubectl
    pause
    exit /b 1
)
echo ✓ Context configurado

echo.
echo [5/6] Verificando nodes...
kubectl get nodes
if %errorlevel% neq 0 (
    echo ERRO: Cluster nao acessivel
    pause
    exit /b 1
)
echo ✓ Nodes OK

echo.
echo [6/6] Testando conectividade...
kubectl cluster-info
if %errorlevel% neq 0 (
    echo ERRO: Cluster info falhou
    pause
    exit /b 1
)

echo.
echo ========================================
echo    Cluster kind configurado!
echo ========================================
echo.
echo Cluster: app-cluster
echo Context: kind-app-cluster
echo.
echo Proximos passos:
echo 1. Execute: .\deploy.bat
echo 2. Acesse: http://localhost:30081
echo.
echo Comandos uteis:
echo - kubectl get nodes
echo - kubectl get pods -A
echo - kind delete cluster --name app-cluster
echo ========================================
pause