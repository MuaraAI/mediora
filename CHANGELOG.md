[English](CHANGELOG.md) | [Bahasa Indonesia](CHANGELOG_ID.md)

# Changelog

All notable changes to **Mediora** are documented in this file.

## [0.6.4] - 2026-12-29

### Fixed & Improved
- **Full-Song Playback Fix (`VISIONOS` Primary + Matching `User-Agent` + `hls_url` Fallback)**: Live `start` / `mid (50%)` / `end` byte-range testing revealed that `IOS`, `ANDROID`, and `ANDROID_VR` return `HTTP 403` mid-song on several tracks without a PO-token, whereas `VISIONOS` (`1.02` + `visitorData`) passes full-song `206 | 206 | 206` when sent with its matching `User-Agent` — and its `hls_url` passes `END:200` even when direct byte-range hits `403` (`4/4` tracks verified).
- **Propagated Playback Metadata**: Added `client_name`, `user_agent`, and `hls_url` to `AudioStreamInfo`, `BridgeAudio` (`src/bridge.mr`), `/api/stream` JSON, and `/api/play` headers (`X-Mediora-Client`, `X-Mediora-User-Agent`, `X-Mediora-Hls-Url`).
- **Format Header Attachment**: Added `attach_client_headers()` and `find_hls_manifest_url()` in `src/extractors/youtube.mr`.

## [0.6.3] - 2026-12-29

### Added & Improved
- **5-Tier YouTube Playback Fallback Chain (`IOS` Primary)**: Reordered `extract_youtube_excluding()` to **`IOS` (`20.10.4`) → `ANDROID` (`20.10.38`) → `ANDROID_VR` (`1.65.10`) → `VISIONOS` → `ytInitialPlayerResponse`**, fixing `LOGIN_REQUIRED` errors on major-label, Topic, and VEVO music tracks (live-verified `HTTP 206` playback).
- **Client Exclusion, `expires_at` & Quality Profiles**: Added `?exclude=IOS,ANDROID` retry hook (`get_audio_stream_excluding`), `AudioStreamInfo.expires_at` (plus `X-Mediora-Expires-At` header on `/api/play`), and `?quality=low|medium|high` profiles.
- **Complete YouTube Music Discovery APIs**:
  - `GET /api/suggest?q=...&limit=10` — real-time autocomplete (`music/get_search_suggestions`).
  - `GET /api/trending?gl=ID&limit=20` — regional trending songs (`FEmusic_explore`).
  - `GET /api/radio?url=...&limit=25` — smart infinite queue (`RDAMVM<id>` / `playlistPanelVideoRenderer`).
  - `GET /api/search?q=...&type=playlist` — community playlist search (strips `VL` prefix → clean `PL...` IDs).
  - `GET /api/artist/profile?id=UC...` — full `ArtistProfile` with `name`, HD artwork, `description`, `subscribers`, `top_songs`, and `albums`.
- **Synced Karaoke Lyrics (`LRCLIB` + Official `MPLYt_`)**: Added `fetch_lrclib_lyrics_ex()` with `(Official Video)`/`[MV]`/`[Lyrics]`/`- Topic` cleanup, `&duration=` matching, and `/api/search` fallback; added official YT Music `MPLYt_` lyrics (`musicDescriptionShelfRenderer`); added direct `GET /api/lyrics?artist=...&title=...&duration=...&format=lrc`. Fixed bare 11-char video ID handling in `get_lyrics_formatted()`.
- **Official Native C-ABI Bridge (`src/bridge.mr`)**: Spawn-free 10-function JSON bridge tailored for FFI/JNI/Desktop consumers (e.g. Sonora), verified compiling to a `322 KB` shared library via `MORA_NATIVE_COMPILER=rust mora build --shared`.

## [0.6.2] - 2026-12-28

### Added & Improved
- **Music Core Metadata & Templates**: Added `TrackSummary`, `AudioStreamInfo`, and music metadata fields on `VideoInfo` (`track`, `artist`, `album`, `album_artist`, `genre`, `release_year`, `release_date`, `track_number`, `disc_number`, `tags`), plus matching output template tokens (`%(track)s`, `%(artist)s`, `%(album)s`, `%(track_number)s`, etc.).
- **Audio Format Sorting (`-S`) & Post-Processing**: Implemented `sort_formats_by_spec` / `select_formats_sorted` (`abr`, `ext:m4a`, `acodec:opus`, `+` ascending) and wired `--embed-metadata` (full music tags), `--write-thumbnail`, `--embed-thumbnail`, and `--write-subs` / `--write-auto-subs`.
- **YouTube Music (`WEB_REMIX`) & Playlists**: Native song, album, and artist search (`ytmsearchN:` and `type=song|album|artist`), `/browse` album & artist track listing, description chapter parsing, `is_live` filtering, `lockupViewModel` related/Up-Next tracks, topic suffix stripping, and HD (`=w544-h544-l90-rj`) cover art upgrades.
- **Synced Lyrics (`LRC` & Plain)**: Added `format_lyrics_lrc()` and `format_lyrics_plain()` supporting YouTube XML timedtext, WebVTT (including multi-line cues), and SRT comma decimals.
- **Music HTTP API Server (`mediora serve`)**: Added local REST server with CORS (`GET /health`, `/api/search`, `/api/album`, `/api/artist`, `/api/playlist`, `/api/related`, `/api/info`, `/api/stream`, `/api/play` `302` redirect, `/api/lyrics`) for Android, Flutter, React Native, and Web music apps.
- **SoundCloud API v2 Extractor (`src/extractors/soundcloud.mr`)**: Initial native API v2 track resolution, transcodings, and `scsearchN:` support.
- **Security & Correctness Hardening**: SSRF/URL validation (`is_safe_http_url`, `is_allowed_media_api_url`), bounded integer `?limit=` and `--port` parsing, CRLF stripping on dynamic headers, `sanitize_filename` / `safe_ffmpeg_path` / `replace_ext` fixes, exact-line archive matching, temp file cleanup on mux/audio failure, and `json_escape_str` control-char escaping.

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
