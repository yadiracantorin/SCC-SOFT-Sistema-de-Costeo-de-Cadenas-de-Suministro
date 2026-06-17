@echo off
title SCC-SOFT - Construir EXE

echo.
echo  === SCC-SOFT v4 - Constructor de EXE ===
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo  ERROR: Python no esta instalado.
    echo  Descargalo desde: https://www.python.org/downloads/
    echo  IMPORTANTE: Marcar "Add Python to PATH" al instalar.
    pause
    exit /b 1
)
echo  [OK] Python encontrado.

echo.
echo  [1/3] Instalando dependencias...
pip install pywebview pyinstaller --quiet
if errorlevel 1 (
    echo  ERROR: Fallo al instalar dependencias.
    pause
    exit /b 1
)
echo  [OK] Dependencias instaladas.

echo.
echo  [2/3] Construyendo EXE (puede tardar 2-3 minutos)...
pyinstaller --noconfirm SCC_SOFT.spec
if errorlevel 1 (
    echo  ERROR: Fallo al construir el EXE.
    pause
    exit /b 1
)

echo.
echo  [3/3] Listo!
echo.
echo  EXE generado en: dist\SCC_SOFT_v4.exe
echo  Solo doble clic para ejecutar.
echo.
pause
