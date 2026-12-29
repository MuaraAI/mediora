[English](roadmap.md) | [Bahasa Indonesia](roadmap_ID.md)

# Roadmap Mediora (`v0.0.1` → `v0.5.0`)

| Versi | Milestone | Deliverable Utama | Status |
| :--- | :--- | :--- | :--- |
| **`v0.0.1`** | Fondasi & Scaffold | `mora.toml`, Apache-2.0, `DESIGN.md`, `types.mr`, `cli.mr`, `lib.mr`, `main.mr`, test | Selesai |
| **`v0.0.2`** | Output Template | `%(title)s`, `%(id)s`, `%(ext)s`, fallback `%(a\|b)s`, sanitasi, `--restrict-filenames` | Selesai |
| **`v0.0.3`** | Seleksi & Sorting Format | Parser `-f` (`bv*+ba/b`, `[height<=1080]`), sort `-S`, tabel `-F`, JSON `-j` | Selesai |
| **`v0.0.4`** | HTTP Client, Cookies & Direct DL | `http.request_ex` retry/proxy, Netscape `cookies.txt`, direct downloader | Selesai |
| **`v0.0.5`** | Streaming HLS & DASH | Parser `m3u8` & `mpd`, worker pool fragmen (`-N`), dekripsi AES-128 CBC | Selesai |
| **`v0.0.6`** | Generic Extractor | URL media langsung, HTML5 `<video>`/`<audio>`, OpenGraph, JSON-LD | Selesai |
| **`v0.0.7`** | YouTube Extractor | Watch/Shorts/Embed/Live, Innertube + `ytInitialPlayerResponse`, caption | Selesai |
| **`v0.0.8`** | Pipeline Post-Processor | Muxing `ffmpeg`, ekstrak audio `-x`, embed metadata | Selesai |
| **`v0.0.9`** | Paket Extractor Multi-Situs | Vimeo, Reddit, Dailymotion, TikTok, Twitter/X, SoundCloud, Twitch | Selesai |
| **`v0.1.0`** | Polish Library & Benchmark | `compare/bench.py` head-to-head vs `yt-dlp` Python | Selesai |
| **`v0.2.0`** | Docs Bilingual & Contoh | `docs/api*.md`, `docs/cli*.md`, `docs/parity-matrix*.md`, `LLM.md`, `AGENTS.md`, `examples/` | Selesai |
| **`v0.3.0`** | Installer | `install.sh`, `install.ps1` | Selesai |
| **`v0.4.0`** | Hardening & Verifikasi | Verifikasi penuh `mora check` + `mora test` + `--native` build | Selesai |
| **`v0.5.0`** | **Rilis GA** | `mediora` CLI + Library siap produksi, benchmark awal, docs lengkap | Selesai |
| **`v0.6.0`** | **5-Platform Sosial + Foto** | YouTube `VISIONOS` + `&range=`, TikTok SHA-256 PoW, caption & carousel IG/Threads/X | Selesai |
| **`v0.6.1`** | **Entry Library & Search** | Entry `mora.toml` library, `ytsearch:` / `scsearch:`, `examples/audio_stream.mr` | Selesai |
| **`v0.6.2`** | **Ekosistem Musik & Server API** | Metadata/tag musik & lirik LRC, YouTube Music `WEB_REMIX` (songs/albums/artists/related), `mediora serve`, hardening keamanan | Selesai |
| **`v0.6.3`** | **Playback Tembus, Radio, LRCLIB & Bridge** | Fallback 5 lapis `IOS`/`ANDROID`, `expires_at`, quality profile, suggest/trending/radio/search playlist, artist profile, lirik LRCLIB sinkron, `src/bridge.mr` (`.so` `322 KB`) | Selesai |
| **`v0.6.4`** | **Playback Full-Song & Fallback HLS** | `VISIONOS` + `visitorData` primary, propagasi `client_name`/`user_agent`/`hls_url` di `AudioStreamInfo`, `/api/stream`, `/api/play`, dan `src/bridge.mr` | **Selesai** |
