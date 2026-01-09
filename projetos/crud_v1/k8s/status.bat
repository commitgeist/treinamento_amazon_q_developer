@echo off
echo Status da aplicacao CRUD V1 no Kubernetes...
echo.

echo ========== PODS ==========
kubectl get pods -n amazon-q

echo.
echo ========== SERVICES ==========
kubectl get svc -n amazon-q

echo.
echo ========== LOGS BACKEND ==========
kubectl logs -n amazon-q deployment/backend --tail=10

echo.
echo ========== LOGS FRONTEND ==========
kubectl logs -n amazon-q deployment/frontend --tail=10

echo.
echo ========================================
echo Frontend: http://localhost:30081
echo Backend API: http://localhost:30081/api (via port-forward)
echo ========================================
pause