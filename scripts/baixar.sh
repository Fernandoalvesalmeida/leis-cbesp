#!/bin/sh
# Baixa o repositório leis-cbesp (branch main) e extrai na pasta atual.
# Uso: ./baixar.sh [release|figuras]
set -e
URL="https://github.com/Fernandoalvesalmeida/leis-cbesp/archive/refs/heads/main.zip"
ARQ="leis-cbesp-main.zip"
case "$1" in
  release)
    URL="https://github.com/Fernandoalvesalmeida/leis-cbesp/releases/download/v1.0/leis-cbesp-v1.0.zip"
    ARQ="leis-cbesp-v1.0.zip"
    ;;
  figuras)
    URL="https://github.com/Fernandoalvesalmeida/leis-cbesp/releases/download/v1.0/figuras-leis-cbesp.zip"
    ARQ="figuras-leis-cbesp.zip"
    ;;
esac
echo "Baixando $URL"
if command -v curl >/dev/null 2>&1; then
  curl -L -o "$ARQ" "$URL"
else
  wget -O "$ARQ" "$URL"
fi
echo "Extraindo $ARQ ..."
unzip -o "$ARQ"
echo "Pronto."
