@echo off
setlocal

REM ===============================
REM CONFIGURACIÓN
REM ===============================
set SCRIPT_DIR=C:\Users\bi\Documents\etl_buk
set LOG_DIR=%SCRIPT_DIR%\logs
set PYTHON_EXE=C:\Users\bi\Documents\etl_buk\venv\Scripts\python.exe

REM Timestamp seguro (YYYYMMDD_HHMMSS)
for /f "tokens=1-4 delims=/ " %%a in ("%date%") do set FECHA=%%d%%b%%c
for /f "tokens=1-3 delims=:." %%a in ("%time%") do set HORA=%%a%%b%%c
set TIMESTAMP=%FECHA%_%HORA%

REM ===============================
REM LOG
REM ===============================
if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"
set LOG_FILE=%LOG_DIR%\etl_%TIMESTAMP%.log

echo [%DATE% %TIME%] Iniciando proceso ETL >> "%LOG_FILE%"

REM ===============================
REM EJECUCIÓN
REM ===============================
"%PYTHON_EXE%" "%SCRIPT_DIR%\main.py" >> "%LOG_FILE%" 2>&1

REM ===============================
REM RESULTADO
REM ===============================
if %ERRORLEVEL% EQU 0 (
    echo [%DATE% %TIME%] Proceso completado exitosamente >> "%LOG_FILE%"
) else (
    echo [%DATE% %TIME%] ERROR - Codigo: %ERRORLEVEL% >> "%LOG_FILE%"
)

endlocal
