@echo off
echo Setting up FRIDAY-X AI Desktop Agent...

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not added to PATH.
    pause
    exit /b
)

REM Create Virtual Environment
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate Virtual Environment and install requirements
call venv\Scripts\activate.bat
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Copy .env.example to .env if .env doesn't exist
if not exist ".env" (
    copy .env.example .env
    echo Created .env file. Please add your API keys to it.
)

echo Setup Complete! Run main.py to start FRIDAY-X.
pause
