# AI Interview Bot Startup Script
Write-Host "🚀 Starting AI Interview Bot..." -ForegroundColor Cyan
Write-Host ""

# Check if backend virtual environment exists
if (!(Test-Path "backend\venv\Scripts\python.exe")) {
    Write-Host "❌ Backend virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run: cd backend && python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if frontend node_modules exists
if (!(Test-Path "frontend\node_modules")) {
    Write-Host "❌ Frontend dependencies not found!" -ForegroundColor Red
    Write-Host "Please run: cd frontend && npm install" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✅ Starting Backend Server (Flask)..." -ForegroundColor Green
$backendJob = Start-Job -ScriptBlock {
    Set-Location "C:\Users\karth\ai-interview-bot\backend"
    & "venv\Scripts\activate.ps1"
    & python app.py
}

Write-Host "⏳ Waiting for backend to start..." -ForegroundColor Yellow
Start-Sleep -Seconds 3

Write-Host "✅ Starting Frontend Server (React)..." -ForegroundColor Green
$frontendJob = Start-Job -ScriptBlock {
    Set-Location "C:\Users\karth\ai-interview-bot\frontend"
    & npm start
}

Write-Host ""
Write-Host "🎉 AI Interview Bot is starting up!" -ForegroundColor Green
Write-Host ""
Write-Host "📱 Frontend will be available at: http://localhost:3000" -ForegroundColor Cyan
Write-Host "🔧 Backend API will be available at: http://localhost:5000" -ForegroundColor Cyan
Write-Host ""
Write-Host "ℹ️  Servers are running in background jobs." -ForegroundColor Gray
Write-Host "ℹ️  Press Ctrl+C to stop all servers." -ForegroundColor Gray
Write-Host ""

# Wait for user input to stop servers
try {
    Write-Host "Press any key to stop the servers..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
} finally {
    Write-Host "Stopping servers..." -ForegroundColor Red
    Stop-Job $backendJob -Force
    Stop-Job $frontendJob -Force
    Remove-Job $backendJob -Force
    Remove-Job $frontendJob -Force
    Write-Host "✅ Servers stopped." -ForegroundColor Green
}
