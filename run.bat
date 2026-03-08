@echo off
REM Autonomous Research Assistant - Startup Script for Windows

echo Starting Autonomous Research Assistant...

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call .venv\Scripts\activate

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Check if .env exists
if not exist ".env" (
    echo Warning: .env file not found. Please create one with your API keys.
    exit /b 1
)

REM Start backend in background
echo Starting backend server...
start /B python main.py backend

REM Wait for backend to start
timeout /t 5 /nobreak

REM Start frontend
echo Starting frontend...
python main.py frontend
