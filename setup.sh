#!/bin/bash

echo "========================================"
echo "  Gemini Tartışma Simülasyonu Kurulum"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[HATA] Python yüklü değil!"
    echo "Lütfen Python 3.7+ yükleyin: https://www.python.org/downloads/"
    exit 1
fi

echo "[1/4] Python bulundu!"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "[2/4] .env dosyası oluşturuluyor..."
    cp .env.example .env
    echo ""
    echo "[UYARI] .env dosyasını açıp API anahtarınızı ekleyin!"
    echo "API anahtarı: https://aistudio.google.com/app/apikey"
    echo ""
    read -p "Devam etmek için Enter'a basın..."
else
    echo "[2/4] .env dosyası mevcut."
fi

echo ""
echo "[3/4] Paketler yükleniyor..."
pip3 install -r requirements.txt

echo ""
echo "[4/4] Kurulum tamamlandı!"
echo ""
echo "========================================"
echo "  Programı çalıştırmak için:"
echo "  python3 tartisma.py"
echo "========================================"
echo ""
