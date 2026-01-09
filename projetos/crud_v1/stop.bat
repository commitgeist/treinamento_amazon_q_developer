@echo off
echo Parando CRUD V1...

echo [1/3] Parando processos Python (FastAPI/Streamlit)...
taskkill /f /im python.exe 2>nul
taskkill /f /im streamlit.exe 2>nul

echo [2/3] Parando container MongoDB...
docker compose down

echo [3/3] Limpeza concluida
echo.
echo ========================================
echo CRUD V1 parado com sucesso!
echo ========================================
pause