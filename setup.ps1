param(
    [switch]$Dev,
    [switch]$Test,
    [switch]$Docs,
    [switch]$Serve,
    [switch]$Clean
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Venv = Join-Path $Root ".venv"
$Python = Join-Path $Venv "Scripts\python.exe"

Set-Location $Root

if ($Clean) {
    foreach ($path in @("build", "dist", "darbit.egg-info")) {
        if (Test-Path -LiteralPath $path) {
            Remove-Item -LiteralPath $path -Recurse -Force
        }
    }
}

if (-not (Test-Path -LiteralPath $Python)) {
    py -3.14 -m venv $Venv
}

& $Python -m pip install --upgrade pip build
$installTarget = if ($Dev -or $Test -or $Docs) { ".[dev]" } else { "." }
& $Python -m pip install --editable $installTarget
& $Python -m build

if ($Test) {
    & $Python -m pytest -q tests\test_markdown.py tests\test_ocr.py
}

if ($Docs) {
    Push-Location website
    try {
        npm install
        npm run build
    }
    finally {
        Pop-Location
    }
}

if ($Serve) {
    & $Python -m darbit serve
}
