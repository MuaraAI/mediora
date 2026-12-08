#!/usr/bin/env bash
set -euo pipefail

INSTALL_DIR="${MEDIORA_INSTALL_DIR:-$HOME/.local/bin}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Building Mediora native binary..."
cd "$SCRIPT_DIR"
mora build src/main.mr -o mediora --native

mkdir -p "$INSTALL_DIR"
cp mediora "$INSTALL_DIR/mediora"
chmod +x "$INSTALL_DIR/mediora"

echo "Installed mediora to $INSTALL_DIR/mediora"
"$INSTALL_DIR/mediora" --version
