$ErrorActionPreference = "Stop"
$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot "../../../..")).Path
$localLake = Join-Path $env:USERPROFILE ".elan/bin/lake.exe"
$tool = if (Test-Path $localLake) { $localLake } else { (Get-Command lake -ErrorAction Stop).Source }
Push-Location $projectRoot
try {
    & $tool env lean --version
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    & $tool env lean stage-50/ge/explore/lean/K4.lean
    exit $LASTEXITCODE
} finally { Pop-Location }
