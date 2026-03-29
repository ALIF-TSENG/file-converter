@echo off
chcp 65001 >nul
echo Starting build...
echo Version: v1.1.0
pyinstaller --onefile --windowed --name="FileConverter" --icon=icon.ico --version-file=version.txt main.py

echo Build complete!
echo.
echo exe location: dist\FileConverter.exe
pause