$ErrorActionPreference = "Stop"

$InstallDir = if ($env:MEDIORA_INSTALL_DIR) { $env:MEDIORA_INSTALL_DIR } else { Join-Path $env:USERPROFILE ".local\bin" }
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

Set-Location $ScriptDir
Write-Host "Building Mediora native binary..."
mora build src/main.mr -o mediora.exe --native

if (-not (Test-Path $InstallDir)) {
    New-Item -ItemType Directory -Path $InstallDir -Force | Out-Null
}

Copy-Item -Path (Join-Path $ScriptDir "mediora.exe") -Destination (Join-Path $InstallDir "mediora.exe") -Force
Write-Host "Installed mediora.exe to $InstallDir\mediora.exe"
& (Join-Path $InstallDir "mediora.exe") --version
