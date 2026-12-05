#!/usr/bin/env bash
# Instalador de KRAKEN. Ejecutar como root desde el directorio del repo.
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Ejecuta: sudo ./install.sh"; exit 1; }

DEST=/opt/kraken
echo "[*] Dependencias del sistema..."
apt update
apt install -y python3 python3-venv python3-pip curl jq git \
  nmap hashcat aircrack-ng whois dnsutils macchanger netcat-traditional

if ! command -v cloudflared >/dev/null; then
  echo "[*] Añadiendo repositorio de Cloudflare..."
  mkdir -p /usr/share/keyrings
  curl -fsSL https://pkg.cloudflare.com/cloudflare-main.gpg \
    | tee /usr/share/keyrings/cloudflare-main.gpg >/dev/null
  echo 'deb [signed-by=/usr/share/keyrings/cloudflare-main.gpg] https://pkg.cloudflare.com/cloudflared any main' \
    > /etc/apt/sources.list.d/cloudflared.list
  apt update
  apt install -y cloudflared
fi

echo "[*] Instalando en $DEST..."
mkdir -p "$DEST"
cp -r kraken.py kraken.sh core modules docs "$DEST"/
chmod +x "$DEST/kraken.sh" "$DEST"/modules/*/*.sh

python3 -m venv "$DEST/.venv"
"$DEST/.venv/bin/pip" install -q --upgrade pip
"$DEST/.venv/bin/pip" install -q -r requirements.txt

ln -sf "$DEST/kraken.sh" /usr/local/bin/kraken
mkdir -p "$DEST/loot"

echo
echo "[+] Instalado. Ejecuta: kraken"
