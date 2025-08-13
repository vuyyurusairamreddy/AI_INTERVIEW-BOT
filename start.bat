@echo off
echo 🚀 Starting AI Interview Bot...
echo.

REM Check if backend virtual environment exists
if not exist "backend\venv\Scripts\python.exe" (
    echo ❌ Backend virtual environment not found!
    echo Please run: cd backend && python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt
    pause
    exit /b 1
)

REM Check if frontend node_modules exists
if not exist "frontend\node_modules" (
    echo ❌ Frontend dependencies not found!
    echo Please run: cd frontend && npm install
    pause
    exit /b 1
)

echo ✅ Starting Backend Server (Flask)...
start "Backend Server" cmd /k "cd /d %~dp0backend && venv\Scripts\activate && python app.py"

echo ⏳ Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo ✅ Starting Frontend Server (React)...
start "Frontend Server" cmd /k "cd /d %~dp0frontend && npm start"

echo.
echo 🎉 AI Interview Bot is starting up!
echo.
echo 📱 Frontend will be available at: http://localhost:3000
echo 🔧 Backend API will be available at: http://localhost:5000
echo.
echo ℹ️  Both servers will open in separate terminal windows.
echo ℹ️  Close those windows to stop the servers.
echo.
pause
