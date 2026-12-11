# Build, bot-test the given courses, and push only if everything passed.
# Usage: powershell -File scripts/ship.ps1 "id1,id2,cat:xyz" "commit message"
param([string]$Filter, [string]$Message)
$ErrorActionPreference = 'Continue'
$env:PYTHONIOENCODING = 'utf-8'
npm run build 2>&1 | Select-Object -Last 2
if ($LASTEXITCODE -ne 0) { node scripts/validate.mjs 2>&1 | Select-String 'HATA'; exit 1 }
python tests/e2e.py dist tests/shots $Filter 2>&1 | Select-Object -Last 3
if ($LASTEXITCODE -ne 0) { exit 1 }
git add -A
git commit -q -m "$Message`n`nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push -q origin main 2>&1 | Out-Null
git log --oneline -1
