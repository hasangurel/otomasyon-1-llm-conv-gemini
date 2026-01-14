@echo off
echo ========================================
echo   Gemini Tartisma Simulasyonu Kurulum
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [HATA] Python yuklu degil!
    echo Lutfen Python 3.7+ yukleyin: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/4] Python bulundu!
echo.

REM Check if .env exists
if not exist .env (
    echo [2/4] .env dosyasi olusturuluyor...
    copy .env.example .env >nul
    echo.
    echo [UYARI] .env dosyasini acip API anahtarinizi ekleyin!
    echo API anahtari: https://aistudio.google.com/app/apikey
    echo.
    pause
) else (
    echo [2/4] .env dosyasi mevcut.
)

echo.
echo [3/4] Paketler yukleniyor...
pip install -r requirements.txt

echo.
echo [4/4] Kurulum tamamlandi!
echo.
echo ========================================
echo   Programi calistirmak icin:
echo   python tartisma.py
echo ========================================
echo.
pause
