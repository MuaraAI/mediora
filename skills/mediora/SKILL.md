---
name: mediora
description: Use when installing, integrating, or developing Mediora — MuaraAI's native Mora (.mr) media downloader & extractor inspired by yt-dlp (CLI and Mora library).
license: Apache-2.0
---

# Mediora Media Downloader & Extractor (`v0.6.1`)

**Mediora** is an open-source (**Apache-2.0**) native media downloader and extractor written **100% in [Mora](https://github.com/MuaraAI/Mora) (`.mr`)** by **MuaraAI**, inspired by `yt-dlp`. It compiles to a single `329 KB` native ELF64 binary (`2.17 ms` cold-start, zero Python runtime required) and exposes both a `yt-dlp`-compatible CLI (`mediora`) and an importable Mora library (`src/lib.mr`).

## Install Skill & Binary

```bash
# Install skill for AI coding agents (Antigravity, Claude Code, Cursor, Codex, OpenClaw)
npx skills add MuaraAI/mediora

# Install Mediora (Linux / macOS)
curl -fsSL https://raw.githubusercontent.com/MuaraAI/mediora/main/install.sh | sh

# Install Mediora (Windows PowerShell)
irm https://raw.githubusercontent.com/MuaraAI/mediora/main/install.ps1 | iex
```

## Quick Commands

```bash
# List available formats
mediora -F "https://example.com/video.html"

# Download best video + audio up to 1080p, merge to mp4
mediora -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 -o "%(title)s [%(id)s].%(ext)s" <URL>

# Extract audio as MP3
mediora -x --audio-format mp3 --audio-quality 0 <URL>

# Concurrent HLS fragments (-N 8) with cookies & proxy
mediora -N 8 --cookies cookies.txt --proxy http://127.0.0.1:8080 <URL>

# Dump extracted metadata as JSON
mediora -j <URL>
```

## Mora Library Usage (`src/lib.mr`)

```bash
mora pkg add mediora --git https://github.com/MuaraAI/mediora
# or local path: mora pkg add mediora --path ../mediora
```

```mora
import "mediora"

fn main() {
    var opts = default_options()
    opts.format = "bv*[height<=1080]+ba/b"
    let client = Mediora::new(opts)
    let res = client.download("https://example.com/video.html")
    print(res.filepath)
}
```

## Build & Verify

```bash
mora check src/main.mr
mora test tests/
mora build src/main.mr -o mediora --native
```
