# Convenience shim so `.\start.ps1` keeps working from the repo root.
# The real launcher lives in scripts\start.ps1.
& (Join-Path $PSScriptRoot "scripts\start.ps1") @args
