[English](README.md) | [Bahasa Indonesia](README_ID.md)

<p align="left">
  <img src="assets/logo.svg" alt="Mediora logo" width="240" />
</p>

# Mediora (`v0.6.1`)

**A blazing-fast, native media downloader & extractor written 100% in [Mora](https://github.com/MuaraAI/Mora) (`.mr`) by [MuaraAI](https://github.com/MuaraAI), inspired by `yt-dlp`.**

- **License**: Apache-2.0
- **Version**: `v0.6.1`
- **Built with**: [Mora](https://github.com/MuaraAI/Mora) (`mora build --native`, `329 KB` single ELF64 binary, zero Python runtime)
- **Surfaces**: Mora Library (`src/lib.mr`) + Native CLI (`mediora`)

## Benchmark vs `yt-dlp` (Python 3.14)

Measured with [`compare/bench.py`](compare/bench.py) on Linux x86_64:

![Mediora vs yt-dlp Benchmark](compare/benchmark.svg)

| Benchmark | Mediora (ms) | `yt-dlp` (ms) | Speedup |
| :--- | ---: | ---: | ---: |
| Cold Startup (`--version`) | **2.17 ms** | 680.91 ms | **313.4x faster** |
| Help Output (`--help`) | **2.44 ms** | 745.14 ms | **305.8x faster** |
| Local HTML Extract + `-F` | **3.76 ms** | 3020.34 ms | **804.2x faster** |
| 10MB HTTP Download (`-q`) | **39.81 ms** | 3104.97 ms | **78.0x faster** |

### Real-World Platform Downloads (Latency + Peak RAM)

| Platform | Mediora Time | `yt-dlp` Time | Speedup | Mediora RAM | `yt-dlp` RAM |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **YouTube** (`f=140` m4a) | **6,403 ms** | 12,084 ms | **1.89x faster** | **30.21 MB** | 79.73 MB (**2.64x** smaller) |
| **TikTok** (`video/mp4`) | **5,766 ms** | 8,209 ms | **1.42x faster** | **15.82 MB** | 76.71 MB (**4.85x** smaller) |
| **Instagram** (`Reel mp4`) | **4,765 ms** | 13,810 ms | **2.90x faster** | **20.66 MB** | 76.67 MB (**3.71x** smaller) |
| **X / Twitter** (`2942x2076 mp4`) | **7,920 ms** | 10,421 ms | **1.32x faster** | **30.53 MB** | 76.20 MB (**2.50x** smaller) |
| **Threads** (`Photo 1179x1544`) | **2,396 ms** | *Unsupported* | **Mediora only** | **14.58 MB** | N/A |

## Supported Platforms & Features

- **Supported Media & Platforms**:
  - **YouTube**: Watch, Shorts, Embed, Live (`VISIONOS` + `ANDROID_VR` + webpage fallback), captions/subtitles, thumbnails, parallel chunked `&range=` download.
  - **TikTok**: Native SHA-256 PoW challenge solver (`sha256_bytes`), `tt_chain_token` cookie handling, direct MP4 extraction.
  - **Instagram**: Reels & Posts (`video_versions` / `video_url` extraction).
  - **X / Twitter**: Direct MP4 + HLS extraction with resolution parsing (`video.twimg.com`).
  - **Threads**: Native `threads.com` / `threads.net` post video extraction (`video_versions`).
  - **Social & Video Sites**: Vimeo, Reddit, Dailymotion, SoundCloud, Twitch.
  - **Generic Extractor**: Direct media URLs (`.mp4`, `.webm`, `.mkv`, `.m4a`, `.mp3`, `.opus`, `.flac`, `.wav`, `.m3u8`, `.mpd`), HTML5 `<video>`/`<audio>`/`<source>`, OpenGraph `og:video`, JSON-LD `contentUrl`.
- **Core Engine Features**:
  - `yt-dlp`-compatible CLI (`-f`, `-o`, `-S`, `-F`, `-j`, `-x`, `--audio-format`, `--merge-output-format`, `-N`, `--proxy`, `--cookies`, `--download-archive`, `-a`).
  - Format selector (`bv*+ba/b`, `[height<=1080]`, `[ext=mp4]`) & quality sorting.
  - Output templates (`%(title)s [%(id)s].%(ext)s`, `%(a|b)s`, `--restrict-filenames`).
  - HLS (`m3u8` master/media + AES-128 CBC) & DASH (`mpd`) with `spawn`/`join` OS-thread worker pools.
  - `ffmpeg` post-processing (video+audio muxing, `-x` audio extraction to `mp3`/`m4a`/`opus`/`flac`/`wav`/`aac`, metadata embedding).

## Installation & Download

### Option A: One-Line Installer (`curl` / PowerShell)

```bash
# Linux / macOS
curl -fsSL https://raw.githubusercontent.com/MuaraAI/mediora/main/install.sh | sh

# Windows (PowerShell)
irm https://raw.githubusercontent.com/MuaraAI/mediora/main/install.ps1 | iex
```

*(Also available via Vercel redirect: `curl -fsSL https://mediora.muaraai.com/install.sh | sh`)*

### Option B: Build from Source (`mora >= 0.6.0`)

Mediora is written in **Mora**. Install the Mora toolchain first:

```bash
curl -fsSL https://raw.githubusercontent.com/MuaraAI/Mora/main/install.sh | sh
mora --version
```

Then clone & build the native binary:

```bash
git clone https://github.com/MuaraAI/mediora.git
cd mediora
mora check src/main.mr
mora test tests/
mora build src/main.mr -o mediora --native
./mediora --version
```

### AI Agent Skill

```bash
npx skills add MuaraAI/Mora
npx skills add MuaraAI/mediora
```

## Quick Usage

```bash
./mediora --version
./mediora -F "https://example.com/video.html"
./mediora -f "bv*[height<=1080]+ba/b" -o "%(title)s [%(id)s].%(ext)s" <URL>
```

## Documentation

- [Documentation Hub](docs/README.md)
- [Design & Architecture](DESIGN.md)
- [Library API](docs/api.md)
- [CLI Reference](docs/cli.md)
- [Feature Parity Matrix](docs/parity-matrix.md)
- [Roadmap (`v0.0.1` → `v0.5.0`)](docs/roadmap.md)
- [AI Agent Skill (`skills/mediora/SKILL.md`)](skills/mediora/SKILL.md)
- [Website (`website/`)](website/)
- [Changelog](CHANGELOG.md)

## License & Attribution

Licensed under the **Apache License 2.0** (see [LICENSE](LICENSE) and [NOTICE](NOTICE)).

Mediora is a clean-room implementation in Mora (`.mr`) inspired by **[yt-dlp](https://github.com/yt-dlp/yt-dlp)**.

## Support MuaraAI

If Mediora helps your projects, you can support ongoing open-source development:
- [Saweria (MuaraAI)](https://saweria.co/MuaraAI)
- [SociaBuzz (MuaraAI)](https://sociabuzz.com/muaraai)

