@echo off
echo ========================================
echo   PetTech - Configuracion Inicial
echo ========================================
echo.

echo [1/3] Instalando dependencias de Node.js...
call npm install
if %errorlevel% neq 0 (
    echo [ERROR] Fallo la instalacion de dependencias de Node.js
    pause
    exit /b 1
)

echo.
echo [2/3] Configurando entorno virtual de Python...
cd backend

if exist venv (
    echo El entorno virtual ya existe. Saltando creacion...
) else (
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] Fallo la creacion del entorno virtual
        echo Asegurate de tener Python 3.8+ instalado
        pause
        exit /b 1
    )
)

echo.
echo Activando entorno virtual...
call venv\Scripts\activate

echo.
echo [3/3] Instalando dependencias de Python...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Fallo la instalacion de dependencias de Python
    pause
    exit /b 1
)

echo.
echo Configurando archivo .env...
if not exist .env (
    copy .env.example .env
    echo Archivo .env creado desde .env.example
) else (
    echo El archivo .env ya existe
)

cd ..

echo.
echo ========================================
echo   Configuracion completada!
echo ========================================
echo.
echo Proximos pasos:
echo 1. Edita backend\.env y agrega tu GROQ_API_KEY
echo    Obten tu API key en: https://console.groq.com
echo.
echo 2. Inicia el backend: start-backend.bat
echo 3. Inicia el frontend: start-frontend.bat
echo.
pause
