@echo off
echo ========================================
echo   PetTech - Iniciando Frontend
echo ========================================
echo.

if not exist node_modules (
    echo [ADVERTENCIA] No se encontraron las dependencias.
    echo Instalando dependencias de Node.js...
    echo.
    call npm install
    echo.
)

echo ========================================
echo   Iniciando servidor de desarrollo...
echo   URL: http://localhost:5173
echo ========================================
echo.
echo [IMPORTANTE] Asegurate de que el backend este corriendo
echo             en otra terminal con: start-backend.bat
echo.

npm run dev
