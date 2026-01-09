@echo off

echo Configurando ambiente virtual...
IF NOT EXIST .venv (
    echo Criando ambiente virtual...
    python -m venv .venv
)

echo Ativando ambiente virtual...
call .venv\Scripts\activate.bat

echo Instalando dependencias...
pip install -r requirements.txt

echo.
echo Fazendo bootstrap do CDK (se necessario)...
cdk bootstrap

echo.
echo Fazendo deploy da infraestrutura (Logs Detalhados)...

cdk deploy --require-approval never -v --progress events

echo.
echo Deploy concluido! Verifique os outputs acima para a URL do CloudFront.
pause