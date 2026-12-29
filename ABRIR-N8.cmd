@echo off
setlocal
title N8 Multilingual AI Studio
cd /d "%~dp0"
if not exist "app.py" goto missing
if not exist "requirements.txt" goto missing
if exist ".venv\Scripts\python.exe" goto checkdeps
where py >nul 2>&1
if errorlevel 1 goto fallback
py -3.12 -m venv .venv
if not errorlevel 1 goto checkdeps
:fallback
where python >nul 2>&1
if errorlevel 1 goto nopython
python -m venv .venv
if errorlevel 1 goto fail
:checkdeps
".venv\Scripts\python.exe" -c "from importlib.metadata import version; version('streamlit'); version('faster-whisper'); version('numpy'); import sys; sys.exit(0 if 11 <= int(version('av').split('.')[0]) < 19 else 1)" >nul 2>&1
if not errorlevel 1 goto run
echo Instalando dependencias. Aguarde, isso pode demorar alguns minutos...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto fail
:run
echo Abrindo N8 Studio no navegador. Mantenha esta janela aberta.
".venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1 --server.headless false --browser.gatherUsageStats false
if errorlevel 1 goto fail
exit /b 0
:missing
echo Arquivos do projeto nao encontrados. Extraia TODO o ZIP antes de iniciar.
pause
exit /b 1
:nopython
echo Python nao encontrado. Instale Python 3.12 e habilite Add Python to PATH.
pause
exit /b 1
:fail
echo Nao foi possivel iniciar o N8 Studio. Confira o erro acima.
pause
exit /b 1
