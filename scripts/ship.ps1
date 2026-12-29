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
# The repository is public: stop if a staged file contains this computer's user name (home paths leak it).
$leak = git grep --cached -l -i -I -F $env:USERNAME; if ($leak) { 'ISIM SIZINTISI:'; $leak; exit 1 }
git commit -q -m "$Message`n`nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git push -q origin main 2>&1 | Out-Null
git log --oneline -1
# Pushed is not published: wait for the Pages run of this commit, retry once, and say so if it still fails.
$sha = git rev-parse HEAD; $run = $null
for ($i = 0; $i -lt 12 -and -not $run; $i++) { Start-Sleep 5; $run = gh run list --commit $sha --limit 1 --json databaseId --jq '.[0].databaseId' }
if (-not $run) { 'YAYIN: calisma bulunamadi'; exit 1 }
gh run watch $run --exit-status | Out-Null
# A failed deploy is retried as a fresh run: a plain rerun can miss the uploaded artifact (seen 22 Dec 2026).
if ($LASTEXITCODE -ne 0) { gh workflow run pages.yml; Start-Sleep 12; $run = gh run list --workflow pages.yml --limit 1 --json databaseId --jq '.[0].databaseId'; gh run watch $run --exit-status | Out-Null }
if ($LASTEXITCODE -ne 0) { 'YAYIN BASARISIZ'; exit 1 }
'YAYINDA'
