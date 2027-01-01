@echo off
rem Baixa o repositorio leis-cbesp (branch main) e extrai na pasta atual.
rem Uso: baixar.bat [release|figuras]
setlocal
set "URL=https://github.com/Fernandoalvesalmeida/leis-cbesp/archive/refs/heads/main.zip"
set "ARQ=leis-cbesp-main.zip"
if /i "%~1"=="release" (
  set "URL=https://github.com/Fernandoalvesalmeida/leis-cbesp/releases/download/v1.0/leis-cbesp-v1.0.zip"
  set "ARQ=leis-cbesp-v1.0.zip"
)
if /i "%~1"=="figuras" (
  set "URL=https://github.com/Fernandoalvesalmeida/leis-cbesp/releases/download/v1.0/figuras-leis-cbesp.zip"
  set "ARQ=figuras-leis-cbesp.zip"
)
echo Baixando %URL%
powershell -NoProfile -Command "Invoke-WebRequest -Uri '%URL%' -OutFile '%ARQ%'"
if errorlevel 1 (echo Falha no download. & pause & exit /b 1)
echo Extraindo %ARQ% ...
powershell -NoProfile -Command "Expand-Archive -Force -Path '%ARQ%' -DestinationPath ."
echo Pronto.
pause
