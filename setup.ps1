$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot

if (-not (Test-Path -LiteralPath ".venv\Scripts\python.exe")) {
    Write-Host "[1/4] Creating virtual environment..."
    python -m venv .venv
}

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
Write-Host "[2/4] Installing dependencies..."
& $python -m pip install --upgrade pip
& $python -m pip install -r requirements.txt

Write-Host "[3/4] Applying database migrations..."
& $python manage.py migrate

Write-Host "[4/4] Creating demo account and sample posts..."
& $python manage.py seed_demo

Write-Host ""
Write-Host "Setup complete. Run .\run.ps1 to start the website."
Write-Host "Login: admin / Admin12345!"