Write-Host "Setting up learning-playground..." -ForegroundColor Cyan

# Node
if (-not (Test-Path "package.json")) {
    npm init -y | Out-Null
    npm install -D typescript @types/node ts-node
    npx tsc --init --target ES2022 --moduleResolution node --outDir dist --rootDir . 2>$null
    Write-Host "  ✓ TypeScript initialized" -ForegroundColor Green
}

# Python
if (-not (Test-Path "requirements.txt")) {
    @"
numpy
pandas
scikit-learn
matplotlib
jupyter
torch
transformers
datasets
"@ | Out-File -Encoding utf8 "requirements.txt"
    Write-Host "  ✓ requirements.txt created" -ForegroundColor Green
}

Write-Host "Done!" -ForegroundColor Cyan
