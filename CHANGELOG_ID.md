[English](CHANGELOG.md) | [Bahasa Indonesia](CHANGELOG_ID.md)

# Changelog

Semua perubahan penting pada **Mediora** dicatat di berkas ini.

## [0.6.4] - 2026-12-29

### Diperbaiki & Ditingkatkan
- **Perbaikan Playback Full-Song (`VISIONOS` Primary + Matching `User-Agent` + Fallback `hls_url`)**: Pengujian byte-range live `start` / `mid (50%)` / `end` menunjukkan client `IOS`, `ANDROID`, dan `ANDROID_VR` bisa terkena `HTTP 403` di tengah lagu karena PO-token, sedangkan `VISIONOS` (`1.02` + `visitorData`) lolos **`206 | 206 | 206` full song** dengan `User-Agent` yang cocok — dan `hls_url`-nya lolos **`END:200`** bahkan saat `direct` terkena `403` (`4/4` lagu terverifikasi).
- **Propagasi Metadata Playback**: Menambahkan `client_name`, `user_agent`, dan `hls_url` di `AudioStreamInfo`, `BridgeAudio` (`src/bridge.mr`), JSON `/api/stream`, dan header `/api/play` (`X-Mediora-Client`, `X-Mediora-User-Agent`, `X-Mediora-Hls-Url`).
- **Header Format Otomatis**: Menambahkan `attach_client_headers()` dan `find_hls_manifest_url()` di `src/extractors/youtube.mr`.

## [0.6.3] - 2026-12-29

### Ditambahkan & Ditingkatkan
- **Rantai Fallback Playback YouTube 5 Lapis (`IOS` Primary)**: Urutan baru `extract_youtube_excluding()` menjadi **`IOS` (`20.10.4`) → `ANDROID` (`20.10.38`) → `ANDROID_VR` (`1.65.10`) → `VISIONOS` → `ytInitialPlayerResponse`**, mengatasi `LOGIN_REQUIRED` pada lagu label besar, Topic, dan VEVO (terverifikasi `HTTP 206` live).
- **Exclude Client, `expires_at` & Quality Profiles**: Menambahkan parameter `?exclude=IOS,ANDROID` (`get_audio_stream_excluding`), `AudioStreamInfo.expires_at` (+ header `X-Mediora-Expires-At` di `/api/play`), dan `?quality=low|medium|high`.
- **API Discovery YouTube Music Lengkap**:
  - `GET /api/suggest?q=...&limit=10` — autocomplete pencarian (`music/get_search_suggestions`).
  - `GET /api/trending?gl=ID&limit=20` — lagu trending regional (`FEmusic_explore`).
  - `GET /api/radio?url=...&limit=25` — queue radio pintar (`RDAMVM<id>` / `playlistPanelVideoRenderer`).
  - `GET /api/search?q=...&type=playlist` — pencarian playlist komunitas (otomatis strip prefix `VL` → `PL...`).
  - `GET /api/artist/profile?id=UC...` — `ArtistProfile` lengkap (`name`, cover HD, `description`, `subscribers`, `top_songs`, dan `albums`).
- **Lirik Sinkron Karaoke (`LRCLIB` + `MPLYt_` Resmi)**: Menambahkan `fetch_lrclib_lyrics_ex()` dengan pembersihan noise `(Official Video)`/`[MV]`/`[Lyrics]`/`- Topic`, parameter `&duration=`, fallback `/api/search`, lirik resmi YT Music `MPLYt_`, dan `GET /api/lyrics?artist=...&title=...&duration=...&format=lrc`. Perbaikan bare 11-char video ID di `get_lyrics_formatted()`.
- **Bridge C-ABI Resmi (`src/bridge.mr`)**: Bridge JSON 10 fungsi bebas `spawn` untuk konsumen FFI/JNI/Desktop (seperti Sonora), terverifikasi compile menjadi shared library **`322 KB`** via `MORA_NATIVE_COMPILER=rust mora build --shared`.

## [0.6.2] - 2026-12-28

### Ditambahkan & Ditingkatkan
- **Metadata & Template Musik Inti**: Menambahkan `TrackSummary`, `AudioStreamInfo`, dan field musik pada `VideoInfo` (`track`, `artist`, `album`, `album_artist`, `genre`, `release_year`, `release_date`, `track_number`, `disc_number`, `tags`), serta token template output (`%(track)s`, `%(artist)s`, `%(album)s`, `%(track_number)s`, dll.).
- **Sorting Format Audio (`-S`) & Post-Processing**: Mengimplementasikan `sort_formats_by_spec` / `select_formats_sorted` dan menghubungkan `--embed-metadata`, `--write-thumbnail`, `--embed-thumbnail`, serta `--write-subs` / `--write-auto-subs`.
- **YouTube Music (`WEB_REMIX`) & Playlist**: Pencarian resmi song, album, dan artist (`ytmsearchN:`, `type=song|album|artist`), browse track album & artist, chapter dari deskripsi, filter `is_live`, related/Up-Next `lockupViewModel`, pembersihan suffix `" - Topic"`, dan upgrade cover art HD (`=w544-h544-l90-rj`).
- **Lirik Sinkron (`LRC` & Plain)**: Menambahkan `format_lyrics_lrc()` dan `format_lyrics_plain()` untuk XML timedtext YouTube, WebVTT (termasuk multi-line cue), dan SRT.
- **Server HTTP API Musik (`mediora serve`)**: Server REST lokal dengan CORS (`GET /health`, `/api/search`, `/api/album`, `/api/artist`, `/api/playlist`, `/api/related`, `/api/info`, `/api/stream`, `/api/play` redirect `302`, `/api/lyrics`) untuk app Android, Flutter, React Native, dan Web.
- **SoundCloud API v2 Extractor (`src/extractors/soundcloud.mr`)**: Resolusi track API v2 awal, transcoding, dan dukungan `scsearchN:`.
- **Hardening Keamanan & Perbaikan Bug**: Validasi URL/SSRF (`is_safe_http_url`, `is_allowed_media_api_url`), batas aman `?limit=` & `--port`, strip CRLF header, perbaikan `sanitize_filename` / `safe_ffmpeg_path` / `replace_ext`, exact match arsip, cleanup temp file, dan escaping karakter kontrol `json_escape_str`.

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
