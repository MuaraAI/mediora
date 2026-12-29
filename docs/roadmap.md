[English](roadmap.md) | [Bahasa Indonesia](roadmap_ID.md)

# Mediora Roadmap (`v0.0.1` → `v0.5.0`)

| Version | Milestone | Key Deliverables | Status |
| :--- | :--- | :--- | :--- |
| **`v0.0.1`** | Foundation & Scaffold | `mora.toml`, Apache-2.0, `DESIGN.md`, `types.mr`, `cli.mr`, `lib.mr`, `main.mr`, tests | Done |
| **`v0.0.2`** | Output Templates | `%(title)s`, `%(id)s`, `%(ext)s`, fallbacks `%(a\|b)s`, sanitization, `--restrict-filenames` | Done |
| **`v0.0.3`** | Format Selection & Sorting | `-f` expression parser (`bv*+ba/b`, `[height<=1080]`), `-S` sort, `-F` table, `-j` JSON | Done |
| **`v0.0.4`** | HTTP Client, Cookies & Direct DL | `http.request_ex` retries/proxy, Netscape `cookies.txt`, direct downloader | Done |
| **`v0.0.5`** | HLS & DASH Streaming | `m3u8` & `mpd` parsers, concurrent fragment pool (`-N`), AES-128 CBC decryption | Done |
| **`v0.0.6`** | Generic Extractor | Direct media URLs, HTML5 `<video>`/`<audio>`, OpenGraph, JSON-LD | Done |
| **`v0.0.7`** | YouTube Extractor | Watch/Shorts/Embed/Live, Innertube + `ytInitialPlayerResponse`, captions | Done |
| **`v0.0.8`** | Post-Processor Pipeline | `ffmpeg` muxing, `-x` audio extraction, metadata embedding | Done |
| **`v0.0.9`** | Multi-Site Extractors | Vimeo, Reddit, Dailymotion, TikTok, Twitter/X, SoundCloud, Twitch | Done |
| **`v0.1.0`** | Library Polish & Benchmarks | `compare/bench.py` head-to-head vs `yt-dlp` Python | Done |
| **`v0.2.0`** | Bilingual Docs & Examples | `docs/api*.md`, `docs/cli*.md`, `docs/parity-matrix*.md`, `LLM.md`, `AGENTS.md`, `examples/` | Done |
| **`v0.3.0`** | Installers | `install.sh`, `install.ps1` | Done |
| **`v0.4.0`** | Hardening & Verification | Full `mora check` + `mora test` + `--native` build verification | Done |
| **`v0.5.0`** | **GA Release** | Production `mediora` CLI + Library, initial benchmarks, complete docs | Done |
| **`v0.6.0`** | **5-Platform Social + Photos** | YouTube `VISIONOS` + `&range=`, TikTok SHA-256 PoW, IG/Threads/X captions & carousels | Done |
| **`v0.6.1`** | **Library Entry & Search** | `mora.toml` library entry, `ytsearch:` / `scsearch:`, `examples/audio_stream.mr` | Done |
| **`v0.6.2`** | **Music Ecosystem & API Server** | Music metadata/tags/LRC lyrics, YouTube Music `WEB_REMIX` (songs/albums/artists/related), `mediora serve`, security hardening | Done |
| **`v0.6.3`** | **100% Playback, Radio, LRCLIB & Bridge** | 5-tier `IOS`/`ANDROID` playback chain, `expires_at`, quality profiles, suggest/trending/radio/playlist search, artist profile, synced LRCLIB lyrics, `src/bridge.mr` (`322 KB` `.so`) | Done |
| **`v0.6.4`** | **Full-Song Playback & HLS Fallback** | `VISIONOS` + `visitorData` primary, `client_name`/`user_agent`/`hls_url` propagation across `AudioStreamInfo`, `/api/stream`, `/api/play`, and `src/bridge.mr` | **Done** |
