param([string]$LeanBin = (Join-Path $env:USERPROFILE '.elan/bin'))
$ErrorActionPreference = "Stop"
$env:PATH = "$LeanBin;$env:PATH"
Push-Location (Join-Path $PSScriptRoot "../..")
try {
    $transcript = Join-Path $PSScriptRoot "replay.txt"
    & lake env lean --version 2>&1 | Tee-Object -FilePath $transcript
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    & lake build Mathlib.Algebra.Ring.MinimalAxioms 2>&1 | Tee-Object -Append -FilePath $transcript
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    & lake env lean stage-20/lean/ScalarCertificate.lean 2>&1 | Tee-Object -Append -FilePath $transcript
    $code = $LASTEXITCODE
    "lean exit code $code" | Tee-Object -Append -FilePath $transcript
    exit $code
} finally {
    Pop-Location
}
