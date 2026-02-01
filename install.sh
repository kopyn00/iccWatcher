#!/bin/bash
set -e

echo "[INFO] Aktualizacja systemu..."
sudo apt update

echo "[INFO] Instalacja wymaganych pakietów..."
sudo apt install -y python3-venv xvfb

echo "[INFO] Tworzenie środowiska wirtualnego..."
python3 -m venv .venv

echo "[INFO] Aktywacja środowiska..."
source .venv/bin/activate

echo "[INFO] Instalacja zależności z requirements.txt..."
pip install --upgrade pip
pip install -r requirements.txt

echo "[INFO] Instalacja zależności systemowych Playwright (Chromium)..."
python -m playwright install-deps chromium

echo "[INFO] Instalacja Chromium dla Playwright..."
python -m playwright install chromium

echo "[INFO] Instalacja zakończona."
echo "Aby uruchomić bota w tle (headless):"
echo "source .venv/bin/activate"
echo "xvfb-run -a python3 main.py"
