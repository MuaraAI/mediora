#!/usr/bin/env bash
set -euo pipefail

INSTALL_DIR="${MEDIORA_INSTALL_DIR:-$HOME/.local/bin}"
REPO="MuaraAI/mediora"

OS="$(uname -s | tr '[:upper:]' '[:lower:]')"
ARCH="$(uname -m)"

ASSET=""
if [ "$OS" = "linux" ] && [ "$ARCH" = "x86_64" ]; then
    ASSET="mediora-linux-x86_64"
elif [ "$OS" = "darwin" ] && [ "$ARCH" = "arm64" ]; then
    ASSET="mediora-macos-arm64"
fi

mkdir -p "$INSTALL_DIR"

if [ -f "mora.toml" ] && command -v mora >/dev/null 2>&1; then
    echo "Building Mediora native binary from local source..."
    mora build src/main.mr -o "$INSTALL_DIR/mediora" --native
elif [ -n "$ASSET" ]; then
    URL="https://github.com/$REPO/releases/latest/download/$ASSET"
    echo "Downloading $ASSET from GitHub Releases..."
    curl -fsSL "$URL" -o "$INSTALL_DIR/mediora"
else
    echo "No prebuilt binary for $OS/$ARCH and no local mora.toml found." >&2
    exit 1
fi

chmod +x "$INSTALL_DIR/mediora"
echo "Installed mediora to $INSTALL_DIR/mediora"
"$INSTALL_DIR/mediora" --version
