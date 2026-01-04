@echo off
:: Essa linha abaixo garante que o script rode na pasta onde o arquivo .bat está
cd /d "%~dp0"

title Pipeline de Automacao - MySQL + Selenium + Pytest
echo ======================================================
echo    INICIANDO FRAMEWORK DE AUTOMACAO E SEGURANCA
echo ======================================================
echo.

echo [1/3] Verificando dependencias...
:: Se o arquivo requirements.txt existir, ele instala.
if exist requirements.txt (
    python -m pip install -r requirements.txt --quiet
) else (
    echo AVISO: requirements.txt nao encontrado. Pulando instalacao...
)

echo [2/3] Executando Testes em Paralelo (3 Workers)...
:: Chamando pelo python -m para evitar erros de PATH
python -m pytest test_login.py -n 3 --html=relatorio_final.html --self-contained-html

echo [3/3] Abrindo Relatorio de Resultados...
if exist relatorio_final.html (
    start relatorio_final.html
)

echo.
echo ======================================================
echo    TESTES FINALIZADOS! Verifique o relatorio.
echo ======================================================
pause