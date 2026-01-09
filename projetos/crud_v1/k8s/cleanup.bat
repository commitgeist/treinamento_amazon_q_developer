@echo off
echo Removendo aplicacao CRUD V1 do Kubernetes...

echo [1/2] Removendo recursos...
kubectl delete -f frontend.yaml
kubectl delete -f backend.yaml
kubectl delete -f mongodb.yaml

echo [2/2] Removendo namespace...
kubectl delete namespace amazon-q

echo.
echo ========================================
echo Limpeza concluida!
echo ========================================
pause