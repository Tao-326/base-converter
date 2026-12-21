@echo off
cd /d "%~dp0"

where py >nul 2>nul
if %errorlevel%==0 (
    py -3 main.py
    goto :end
)

where python >nul 2>nul
if %errorlevel%==0 (
    python main.py
    goto :end
)

echo Python was not found. Please install Python 3 first.
echo Download: https://www.python.org/downloads/
echo Remember to check "Add Python to PATH" during installation.
pause
exit /b 1

:end
pause
