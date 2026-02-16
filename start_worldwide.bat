@echo off
REM Quick setup: Download ngrok and run Flask app with public URL
REM This script will:
REM 1. Start Flask app on port 5000
REM 2. Create a worldwide public URL using ngrok

echo.
echo ================================================================
echo ADONAI ELEVATORS - WORLDWIDE DEPLOYMENT
echo ================================================================
echo.

REM Check if ngrok exists
if not exist "ngrok.exe" (
    echo Downloading ngrok... (this may take a moment)
    powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -Uri 'https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip' -OutFile 'ngrok.zip'; Expand-Archive -Path 'ngrok.zip' -DestinationPath '.'; del ngrok.zip"
    echo ngrok downloaded successfully!
)

echo.
echo Starting Flask app on http://localhost:5000
echo Starting ngrok tunnel for worldwide access...
echo.

REM Start Flask in one command, ngrok in another
start "Flask App" cmd /k "python app.py"
timeout /t 3

echo.
echo ================================================================
echo Creating worldwide URL...
echo ================================================================
echo.

ngrok http 5000 --log=stdout

pause
