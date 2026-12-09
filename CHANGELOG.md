[English](CHANGELOG.md) | [Bahasa Indonesia](CHANGELOG_ID.md)

# Changelog

All notable changes to **Mediora** are documented in this file.

## [0.6.1] - 2026-12-09

### Added & Improved
- **Mora Package Library Entry (`mora.toml`)**: Updated `entry = "src/lib.mr"` so `mora pkg add mediora` + `import "mediora"` works out of the box without `fn main()` collisions.
- **Search Extractors (`ytsearch:` & `scsearch:`)**: Added native query resolution for `ytsearch:<query>` in YouTube and `scsearch:<query>` in SoundCloud.
- **Audio Streaming Example**: Added `examples/audio_stream.mr` demonstrating `extract_info` + `select_formats(info, "ba", "")` for music/audio apps.

## [0.6.0] - 2026-12-08

### Added & Improved
- **5-Platform Social & Media Coverage**: Full native support for **YouTube** (`VISIONOS` + `visitorData` + parallel `&range=` chunked downloader), **TikTok** (native SHA-256 PoW `sha256_bytes` challenge solver + `tt_chain_token` + `imagePost` photo/carousel), **Instagram** (`video_versions` + `image_versions2` carousels), **X / Twitter** (resolution parser + `pbs.twimg.com` photo tweets), and **Threads** (`video_versions` + `image_versions2` photos).
- **Rich Metadata Extraction**: Populates `description` (full caption/tweet text), `uploader`, `thumbnails`, and photo/video formats for `-j` / `--write-info-json` and Mora library consumers.
- **UTF-8 Filename Sanitization**: Fixed `sanitize_filename` to preserve multi-byte UTF-8 characters (emojis, CJK, accented text) safely.
- **Verified Real-World Benchmarks (`compare/benchmark.svg`)**: Measured latency and Peak RAM (`ru_maxrss`) across YouTube, TikTok, Instagram, X/Twitter, and Threads vs `yt-dlp` Python 3.14 (1.32x–2.90x faster, 2.50x–4.85x lower Peak RAM).

## [0.5.0] - 2026-12-08

### General Availability (GA)
- **Native Single-File Binary**: `329 KB` ELF64 binary compiled with `mora build --native` (`-O3 -march=native -pthread -lm`).
- **Verified Benchmark Wins vs `yt-dlp` (`compare/bench.py`)**: `313.4x` faster cold startup (`2.17 ms`), `305.8x` faster `--help` (`2.44 ms`), `804.2x` faster local HTML extract + `-F` (`3.76 ms`), `78.0x` faster 10MB HTTP download (`39.81 ms`).

## [0.2.0 - 0.4.0] - 2026-12-08

### Added
- **Bilingual Documentation**: `docs/api*.md`, `docs/cli*.md`, `docs/parity-matrix*.md`, `LLM.md`, `AGENTS.md`, and `examples/basic_usage.mr`.
- **Cross-Platform Installers**: `install.sh` (Linux/macOS) and `install.ps1` (Windows).

## [0.1.0] - 2026-12-08

### Added
- **Benchmark Suite (`compare/bench.py`)**: Head-to-head comparison against Python `yt-dlp`.

## [0.0.8 - 0.0.9] - 2026-12-08

### Added
- **Post-Processor (`src/postprocessor.mr`)**: `ffmpeg` video+audio muxing, `-x` audio extraction (`mp3`, `m4a`, `opus`, `flac`, `wav`, `aac`), and metadata embedding.
- **Multi-Site Extractors (`src/extractors/social.mr`, `registry.mr`)**: Vimeo, Reddit, Dailymotion, TikTok, Twitter/X, SoundCloud, Twitch, and priority URL dispatcher.

## [0.0.6 - 0.0.7] - 2026-12-08

### Added
- **Generic Extractor (`src/extractors/generic.mr`)**: Direct media URLs, HTML5 `<video>`/`<audio>`/`<source>`, OpenGraph, JSON-LD `contentUrl`, and inline stream links.
- **YouTube Extractor (`src/extractors/youtube.mr`)**: Watch/Shorts/Embed/Live URL matching, Innertube API + `ytInitialPlayerResponse` fallback, formats, thumbnails, captions, and upload date.

## [0.0.4 - 0.0.5] - 2026-12-08

### Added
- **HTTP Client & Cookies (`src/http_client.mr`)**: `http.request_ex` with retries/backoff, proxy, custom headers, URL resolution, and Netscape `cookies.txt` parser.
- **Concurrent Downloader (`src/downloader.mr`)**: Direct HTTP download, HLS (`m3u8` master/media) parser, DASH (`mpd`) parser, `spawn`/`join` OS-thread fragment worker pool (`-N`), and AES-128 CBC decryption.

## [0.0.2 - 0.0.3] - 2026-12-08

### Added
- **Output Templates (`src/template.mr`)**: `%(title)s`, `%(id)s`, `%(ext)s`, fallbacks `%(a|b)s`, filename sanitization, and `--restrict-filenames`.
- **Format Selection (`src/formats.mr`)**: `-f` selector (`bv*+ba/b`, `[height<=1080]`, `[ext=mp4]`), quality scoring, and `-F` table formatting.

## [0.0.1] - 2026-12-08

### Added
- **Foundation & Scaffold**: `mora.toml`, `LICENSE` (Apache-2.0), `NOTICE`, `DESIGN.md`, `src/types.mr`, `src/cli.mr`, `src/lib.mr`, `src/main.mr`, and unit tests.
