param([switch]$Force)

Write-Host "╔════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║   Learning Playground — Setup     ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# 1. Node/TypeScript setup
$needNode = -not (Test-Path "package.json") -or $Force
if ($needNode) {
    Write-Host "[1/4] Initializing Node/TypeScript..." -ForegroundColor Yellow
    if (-not (Test-Path "package.json")) {
        npm init -y | Out-Null
    }
    npm install -D typescript @types/node ts-node 2>$null | Out-Null
    if (-not (Test-Path "tsconfig.json")) {
        npx tsc --init --target ES2022 --moduleResolution node --outDir dist --rootDir . --skipLibCheck true 2>$null
    }
    Write-Host "  ✓ TypeScript ready" -ForegroundColor Green
    Write-Host "  ✓ Run: npx ts-node learning-methods/learning-dashboard.ts" -ForegroundColor Gray
}

# 2. Python setup
$needPy = -not (Test-Path "requirements.txt") -or $Force
if ($needPy) {
    Write-Host "[2/4] Creating Python requirements..." -ForegroundColor Yellow
    @"
numpy
pandas
scikit-learn
matplotlib
jupyter
torch
transformers
datasets
faiss-cpu
chromadb
openai
langchain
langgraph
streamlit
"@ | Out-File -Encoding utf8 "requirements.txt"
    Write-Host "  ✓ requirements.txt created" -ForegroundColor Green
    Write-Host "  ✓ Run: pip install -r requirements.txt" -ForegroundColor Gray
}

# 3. Journal setup
Write-Host "[3/4] Setting up today's journal..." -ForegroundColor Yellow
$today = Get-Date -Format "yyyy-MM-dd"
$journalPath = "journals\$today.md"
if (-not (Test-Path $journalPath)) {
    Copy-Item "tracker/daily-log-template.md" $journalPath
    Write-Host "  ✓ Created journals/$today.md" -ForegroundColor Green
} else {
    Write-Host "  - journals/$today.md already exists" -ForegroundColor Gray
}

# 4. Git hooks
Write-Host "[4/4] Checking git setup..." -ForegroundColor Yellow
if (Test-Path ".git") {
    $hookPath = ".git\hooks\pre-commit"
    if (-not (Test-Path $hookPath)) {
        @"
#!/bin/sh
# Prevent commit of .env or secrets
if git diff --cached --name-only | grep -qE '\.env$|secrets\.'; then
    echo "ERROR: Attempting to commit .env or secrets file!" >&2
    exit 1
fi
"@ | Out-File -Encoding utf8 $hookPath
        Write-Host "  ✓ Git pre-commit hook created" -ForegroundColor Green
    } else {
        Write-Host "  - Git hooks already exist" -ForegroundColor Gray
    }
}

Write-Host ""
Write-Host "╔════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║   Ready! Start with:               ║" -ForegroundColor Cyan
Write-Host "║   cat placement/index.md            ║" -ForegroundColor Cyan
Write-Host "║   npm run dashboard                 ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════╝" -ForegroundColor Cyan
