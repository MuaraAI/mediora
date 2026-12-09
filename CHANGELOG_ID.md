[English](CHANGELOG.md) | [Bahasa Indonesia](CHANGELOG_ID.md)

# Changelog

Semua perubahan penting pada **Mediora** dicatat di berkas ini.

## [0.6.1] - 2026-12-09

### Ditambahkan & Ditingkatkan
- **Entry Library Paket Mora (`mora.toml`)**: Memperbarui `entry = "src/lib.mr"` agar `mora pkg add mediora` + `import "mediora"` langsung berfungsi tanpa bentrok `fn main()`.
- **Extractor Pencarian (`ytsearch:` & `scsearch:`)**: Menambahkan resolusi query native untuk `ytsearch:<query>` di YouTube dan `scsearch:<query>` di SoundCloud.
- **Contoh Audio Streaming**: Menambahkan `examples/audio_stream.mr` yang menunjukkan `extract_info` + `select_formats(info, "ba", "")` untuk aplikasi musik/audio.

## [0.6.0] - 2026-12-08

### Ditambahkan & Ditingkatkan
- **Dukungan Penuh 5 Platform Sosial & Media**: Dukungan native untuk **YouTube** (`VISIONOS` + `visitorData` + parallel `&range=` chunked downloader), **TikTok** (solver challenge SHA-256 PoW `sha256_bytes` + `tt_chain_token` + foto/carousel `imagePost`), **Instagram** (`video_versions` + carousel `image_versions2`), **X / Twitter** (parser resolusi + foto tweet `pbs.twimg.com`), dan **Threads** (`video_versions` + foto `image_versions2`).
- **Ekstraksi Metadata Lengkap**: Mengisi `description` (caption lengkap / teks tweet), `uploader`, `thumbnails`, serta format video & foto untuk `-j` / `--write-info-json` dan pengguna library Mora.
- **Sanitasi Nama Berkas UTF-8**: Perbaikan `sanitize_filename` agar aman untuk karakter UTF-8 multi-byte (emoji, aksen, dll.).
- **Benchmark Dunia Nyata Terverifikasi (`compare/benchmark.svg`)**: Pengukuran waktu & Peak RAM (`ru_maxrss`) di YouTube, TikTok, Instagram, X/Twitter, dan Threads vs `yt-dlp` Python 3.14 (1.32x–2.90x lebih cepat, 2.50x–4.85x lebih hemat RAM).

## [0.5.0] - 2026-12-08

### Rilis Final (GA)
- **Binary Native Single-File**: Binary ELF64 `329 KB` dikompilasi dengan `mora build --native` (`-O3 -march=native -pthread -lm`).
- **Kemenangan Benchmark Terverifikasi vs `yt-dlp` (`compare/bench.py`)**: `313.4x` lebih cepat cold startup (`2.17 ms`), `305.8x` lebih cepat `--help` (`2.44 ms`), `804.2x` lebih cepat ekstrak HTML lokal + `-F` (`3.76 ms`), `78.0x` lebih cepat unduh HTTP 10MB (`39.81 ms`).

## [0.2.0 - 0.4.0] - 2026-12-08

### Ditambahkan
- **Dokumentasi Bilingual**: `docs/api*.md`, `docs/cli*.md`, `docs/parity-matrix*.md`, `LLM.md`, `AGENTS.md`, dan `examples/basic_usage.mr`.
- **Installer Lintas Platform**: `install.sh` (Linux/macOS) dan `install.ps1` (Windows).

## [0.1.0] - 2026-12-08

### Ditambahkan
- **Suite Benchmark (`compare/bench.py`)**: Perbandingan head-to-head melawan `yt-dlp` Python.

## [0.0.8 - 0.0.9] - 2026-12-08

### Ditambahkan
- **Post-Processor (`src/postprocessor.mr`)**: Muxing video+audio `ffmpeg`, ekstrak audio `-x` (`mp3`, `m4a`, `opus`, `flac`, `wav`, `aac`), dan embed metadata.
- **Extractor Multi-Situs (`src/extractors/social.mr`, `registry.mr`)**: Vimeo, Reddit, Dailymotion, TikTok, Twitter/X, SoundCloud, Twitch, dan dispatcher URL prioritas.

## [0.0.6 - 0.0.7] - 2026-12-08

### Ditambahkan
- **Generic Extractor (`src/extractors/generic.mr`)**: URL media langsung, HTML5 `<video>`/`<audio>`/`<source>`, OpenGraph, JSON-LD `contentUrl`, dan tautan stream inline.
- **YouTube Extractor (`src/extractors/youtube.mr`)**: Pencocokan URL Watch/Shorts/Embed/Live, Innertube API + fallback `ytInitialPlayerResponse`, format, thumbnail, caption, dan tanggal unggah.

## [0.0.4 - 0.0.5] - 2026-12-08

### Ditambahkan
- **HTTP Client & Cookies (`src/http_client.mr`)**: `http.request_ex` dengan retry/backoff, proxy, header kustom, resolusi URL, dan parser Netscape `cookies.txt`.
- **Downloader Konkuren (`src/downloader.mr`)**: Unduh HTTP langsung, parser HLS (`m3u8` master/media), parser DASH (`mpd`), worker pool fragmen OS-thread `spawn`/`join` (`-N`), dan dekripsi AES-128 CBC.

## [0.0.2 - 0.0.3] - 2026-12-08

### Ditambahkan
- **Output Template (`src/template.mr`)**: `%(title)s`, `%(id)s`, `%(ext)s`, fallback `%(a|b)s`, sanitasi nama file, dan `--restrict-filenames`.
- **Seleksi Format (`src/formats.mr`)**: Selector `-f` (`bv*+ba/b`, `[height<=1080]`, `[ext=mp4]`), skor kualitas, dan tabel `-F`.

## [0.0.1] - 2026-12-08

### Ditambahkan
- **Fondasi & Scaffold**: `mora.toml`, `LICENSE` (Apache-2.0), `NOTICE`, `DESIGN.md`, `src/types.mr`, `src/cli.mr`, `src/lib.mr`, `src/main.mr`, dan unit test.
