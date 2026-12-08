$ErrorActionPreference = "Stop"

$InstallDir = if ($env:MEDIORA_INSTALL_DIR) { $env:MEDIORA_INSTALL_DIR } else { Join-Path $env:USERPROFILE ".local\bin" }
if (-not (Test-Path $InstallDir)) {
    New-Item -ItemType Directory -Path $InstallDir -Force | Out-Null
}
$Dest = Join-Path $InstallDir "mediora.exe"

if ((Test-Path "mora.toml") -and (Get-Command mora -ErrorAction SilentlyContinue)) {
    Write-Host "Building Mediora native binary from local source..."
    mora build src/main.mr -o $Dest --native
} else {
    $Url = "https://github.com/MuaraAI/mediora/releases/latest/download/mediora-windows-x86_64.exe"
    Write-Host "Downloading mediora-windows-x86_64.exe from GitHub Releases..."
    Invoke-WebRequest -Uri $Url -OutFile $Dest
}

Write-Host "Installed mediora.exe to $Dest"
& $Dest --version
