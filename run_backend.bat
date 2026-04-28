@echo off
setlocal
cd /d "%~dp0"
for /f "tokens=5" %%p in ('netstat -ano ^| findstr :5000 ^| findstr LISTENING') do (
	taskkill /PID %%p /F >nul 2>&1
)
timeout /t 1 >nul
"C:\Program Files\Python313\python.exe" "%~dp0backend\app.py"
endlocal
