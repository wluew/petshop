@echo off
echo ========================================
echo   PetTech - Iniciando Backend
echo ========================================
echo.

cd backend

if not exist venv (
    echo [ERROR] No se encontro el entorno virtual.
    echo Por favor ejecuta primero: setup.bat
    pause
    exit /b 1
)

echo Activando entorno virtual...
call venv\Scripts\activate

echo.
echo Verificando archivo .env...
if not exist .env (
    echo [ADVERTENCIA] No se encontro el archivo .env
    echo Copiando .env.example a .env...
    copy .env.example .env
    echo.
    echo [IMPORTANTE] Edita backend\.env y agrega tu GROQ_API_KEY
    echo Obten tu API key en: https://console.groq.com
    echo.
    pause
)

echo.
echo ========================================
echo   Iniciando servidor FastAPI...
echo   URL: http://localhost:8000
echo ========================================
echo.

python main.py
