@echo off
echo Iniciando CRUD V1...

echo [1/4] Subindo MongoDB...
docker compose up -d mongodb
if %errorlevel% neq 0 (
    echo Erro ao subir MongoDB
    pause
    exit /b 1
)

echo [2/4] Instalando dependencias...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Erro ao instalar dependencias
    pause
    exit /b 1
)

echo [3/4] Iniciando backend FastAPI...
set PYTHONPATH=%cd%\backend
start "Backend" cmd /k "python -m uvicorn app.main:app --app-dir backend --reload --port 8003"

echo [4/4] Aguardando backend e iniciando frontend...
timeout /t 8 /nobreak >nul
set API_URL=http://localhost:8003/api
start "Frontend" cmd /k "streamlit run frontend/app.py"

echo.
echo ========================================
echo CRUD V1 iniciado com sucesso!
echo Backend: http://localhost:8003/docs
echo Frontend: http://localhost:8501
echo ========================================
pause