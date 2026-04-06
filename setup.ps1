# On-Device AI Demo - Setup Script
# Run this script to set up the demo environment

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  On-Device AI Demo - Setup" -ForegroundColor Cyan
Write-Host "  Copilot+ PC with NPU Acceleration" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Check for Python
Write-Host "[1/4] Checking Python installation..." -ForegroundColor Yellow
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) {
    Write-Host "  ERROR: Python not found. Please install Python 3.10+" -ForegroundColor Red
    exit 1
}
$pythonVersion = python --version
Write-Host "  Found: $pythonVersion" -ForegroundColor Green

# Check for Foundry Local
Write-Host ""
Write-Host "[2/4] Checking Foundry Local..." -ForegroundColor Yellow
$foundry = Get-Command foundry -ErrorAction SilentlyContinue
if (-not $foundry) {
    Write-Host "  Foundry Local not found. Installing..." -ForegroundColor Yellow
    winget install Microsoft.FoundryLocal --accept-package-agreements --accept-source-agreements
    if ($LASTEXITCODE -ne 0) {
        Write-Host "  WARNING: Could not install Foundry Local automatically." -ForegroundColor Yellow
        Write-Host "  Please install manually: winget install Microsoft.FoundryLocal" -ForegroundColor Yellow
    }
} else {
    Write-Host "  Foundry Local is installed" -ForegroundColor Green
}

# Install Python dependencies
Write-Host ""
Write-Host "[3/4] Installing Python dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "  Dependencies installed successfully" -ForegroundColor Green
} else {
    Write-Host "  Installing dependencies individually..." -ForegroundColor Yellow
    pip install foundry-local-sdk openai flask --quiet
}

# Create field_notes directory
Write-Host ""
Write-Host "[4/4] Setting up directories..." -ForegroundColor Yellow
if (-not (Test-Path "field_notes")) {
    New-Item -ItemType Directory -Path "field_notes" | Out-Null
}
Write-Host "  Directories ready" -ForegroundColor Green

# Done
Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the demo:" -ForegroundColor White
Write-Host "  python app.py" -ForegroundColor Yellow
Write-Host ""
Write-Host "Then open: http://localhost:5000" -ForegroundColor White
Write-Host ""
Write-Host "NOTE: First run will download the Phi-4 Mini model (~3GB)" -ForegroundColor Gray
Write-Host ""
