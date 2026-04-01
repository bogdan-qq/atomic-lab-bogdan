# run.ps1 - аналог Makefile для Windows
param(
    [string]$target = "run"
)

switch ($target) {
    "install" {
        Write-Host "=== Creating virtual environment ===" -ForegroundColor Green
        py -m venv venv
        .\venv\Scripts\Activate.ps1
        pip install --upgrade pip
        pip install -r requirements.lock.txt
        pip install black flake8 pytest pre-commit
        Write-Host "✅ Environment ready" -ForegroundColor Green
    }
    "lint" {
        Write-Host "=== Running linters ===" -ForegroundColor Green
        .\venv\Scripts\flake8 app.py test_app.py
        .\venv\Scripts\black --check app.py test_app.py
    }
    "test" {
        Write-Host "=== Running tests ===" -ForegroundColor Green
        .\venv\Scripts\pytest test_app.py -v
    }
    "run" {
        Write-Host "=== Running application ===" -ForegroundColor Green
        py app.py
    }
    "clean" {
        Write-Host "=== Cleaning up ===" -ForegroundColor Green
        Remove-Item -Recurse -Force venv -ErrorAction SilentlyContinue
        Get-ChildItem -Recurse -Directory __pycache__ | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
        Write-Host "✅ Cleanup complete" -ForegroundColor Green
    }
    default {
        Write-Host "Available targets: install, lint, test, run, clean" -ForegroundColor Yellow
    }
}
