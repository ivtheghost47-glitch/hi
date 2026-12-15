@echo off
title Hinglish Studio setup
cd /d "%~dp0"
echo Creating Python environment...
py -3.11 -m venv .venv
if errorlevel 1 (
  echo Python 3.11 was not found. Install Python 3.11 64-bit and tick "Add Python to PATH".
  pause
  exit /b 1
)
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
  echo Installation failed. Check your internet connection and Python installation.
  pause
  exit /b 1
)
echo Building Windows executable...
pyinstaller --noconfirm --clean --windowed --name HinglishStudio --collect-all faster_whisper --collect-all ctranslate2 --collect-all tokenizers --collect-all indic_transliteration app\hinglish_studio.py
if errorlevel 1 (
  echo Build failed. Scroll up for the error.
  pause
  exit /b 1
)
echo.
echo Build complete! Your app is in: dist\HinglishStudio\HinglishStudio.exe
echo Keep the whole dist\HinglishStudio folder together.
pause
