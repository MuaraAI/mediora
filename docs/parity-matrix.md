[English](parity-matrix.md) | [Bahasa Indonesia](parity-matrix_ID.md)

# Feature Parity Matrix (`yt-dlp` vs `Mediora v0.6.0`)

| Feature Area | `yt-dlp` (Python) | `Mediora` (Mora Native) | Notes |
| :--- | :---: | :---: | :--- |
| CLI Flags (`-f`, `-o`, `-x`, `-F`, `-j`, `-S`, `-N`, `-a`, `-c`, `-w`) | Yes | Yes | Full core flag compatibility |
| Output Templates (`%(title)s`, `%(a\|b)s`, `--restrict-filenames`) | Yes | Yes | Pure native Mora implementation |
| Format Selector (`bv*+ba/b`, `[height<=1080]`, `[ext=mp4]`) | Yes | Yes | Filter + quality score sorting |
| Netscape `cookies.txt` & Proxy (`HTTP`/`SOCKS5`) | Yes | Yes | Built-in `http.request_ex` + cookie jar |
| Direct HTTP & HLS (`m3u8` + AES-128 CBC) Downloader | Yes | Yes | OS-thread worker pool (`spawn`/`join`) |
| DASH (`mpd`) Manifest Parser | Yes | Yes | `parse_mpd` representation & segment parser |
| `ffmpeg` Muxing & Audio Extraction (`-x`) | Yes | Yes | Invokes `ffmpeg` via `proc.run` |
| Generic Extractor (HTML5, OpenGraph, JSON-LD, streams) | Yes | Yes | Zero-dependency native regex & URL resolver |
| YouTube Extractor (Innertube + `ytInitialPlayerResponse`) | Yes | Core | Watch/Shorts/Embed/Live + captions; JS cipher not bundled |
| Multi-Site Extractors (Vimeo, Reddit, Dailymotion, TikTok, X, SoundCloud, Twitch) | 942 sites | Core + Top sites | Extensible via `src/extractors/registry.mr` |
| Native Single-File Binary | No (Python) | **329 KB ELF64** | `mora build --native` (`-O3 -march=native -pthread`) |
