$ErrorActionPreference = 'Stop'

$TargetDir = Join-Path $env:USERPROFILE 'Documents\My Games\Path of Exile 2\BuildPlanner'
$SourceDir = Join-Path $PSScriptRoot 'build-planner'

if (-not (Test-Path $SourceDir)) {
  throw "Source folder not found: $SourceDir"
}

if (-not (Test-Path $TargetDir)) {
  New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
}

Write-Host "=== 1. Clearing existing .build files in $TargetDir ==="
$existing = Get-ChildItem -Path $TargetDir -Filter '*.build' -File -ErrorAction SilentlyContinue
if ($existing) {
  foreach ($f in $existing) {
    try {
      Remove-Item -LiteralPath $f.FullName -Force -ErrorAction Stop
      Write-Host "Removed: $($f.Name)"
    } catch {
      Write-Warning "Could not remove (in use by PoE2?): $($f.Name)"
    }
  }
} else {
  Write-Host "(No existing .build files found)"
}

Write-Host "`n=== 2. Injecting new Eviscerate / Sunder Master at Arms .build files ==="
$newFiles = Get-ChildItem -Path $SourceDir -Filter '*.build' -File
foreach ($f in $newFiles) {
  Copy-Item -LiteralPath $f.FullName -Destination (Join-Path $TargetDir $f.Name) -Force
  Write-Host "Injected: $($f.Name)"
}

Write-Host "`n=== 3. Current BuildPlanner contents ==="
Get-ChildItem -Path $TargetDir -Filter '*.build' -File | Select-Object Name, Length, LastWriteTime | Format-Table -AutoSize
