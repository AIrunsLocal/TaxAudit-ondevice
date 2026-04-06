# On-Device AI Demo - Quick Start
# Double-click this script to start the demo

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  DEMO | On-Device AI" -ForegroundColor Yellow
Write-Host "  Copilot+ PC with NPU Acceleration" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

Set-Location $PSScriptRoot

# Check if dependencies are installed
$foundrySDK = pip show foundry-local-sdk 2>$null
if (-not $foundrySDK) {
    Write-Host "First time setup detected. Running setup..." -ForegroundColor Yellow
    & .\setup.ps1
}

Write-Host "Starting On-Device AI Demo..." -ForegroundColor Green
Write-Host ""
Write-Host "Opening browser to http://localhost:5000" -ForegroundColor White
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Gray
Write-Host ""

# Start browser after a short delay
Start-Job -ScriptBlock {
    Start-Sleep -Seconds 2
    Start-Process "http://localhost:5000"
} | Out-Null

# Run the Flask app
python app.py
