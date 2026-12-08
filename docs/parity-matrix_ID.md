[English](parity-matrix.md) | [Bahasa Indonesia](parity-matrix_ID.md)

# Matriks Paritas Fitur (`yt-dlp` vs `Mediora v0.5.0`)

| Area Fitur | `yt-dlp` (Python) | `Mediora` (Mora Native) | Catatan |
| :--- | :---: | :---: | :--- |
| Flag CLI (`-f`, `-o`, `-x`, `-F`, `-j`, `-S`, `-N`, `-a`, `-c`, `-w`) | Ya | Ya | Kompatibel penuh untuk flag inti |
| Output Template (`%(title)s`, `%(a\|b)s`, `--restrict-filenames`) | Ya | Ya | Implementasi native Mora murni |
| Format Selector (`bv*+ba/b`, `[height<=1080]`, `[ext=mp4]`) | Ya | Ya | Filter + sorting skor kualitas |
| Netscape `cookies.txt` & Proxy (`HTTP`/`SOCKS5`) | Ya | Ya | Built-in `http.request_ex` + cookie jar |
| Downloader HTTP Langsung & HLS (`m3u8` + AES-128 CBC) | Ya | Ya | Worker pool OS-thread (`spawn`/`join`) |
| Parser Manifest DASH (`mpd`) | Ya | Ya | Parser representasi & segmen `parse_mpd` |
| Muxing `ffmpeg` & Ekstrak Audio (`-x`) | Ya | Ya | Memanggil `ffmpeg` via `proc.run` |
| Generic Extractor (HTML5, OpenGraph, JSON-LD, stream) | Ya | Ya | Regex native & URL resolver tanpa dependensi |
| YouTube Extractor (Innertube + `ytInitialPlayerResponse`) | Ya | Inti | Watch/Shorts/Embed/Live + caption; JS cipher tidak dibundel |
| Extractor Multi-Situs (Vimeo, Reddit, Dailymotion, TikTok, X, SoundCloud, Twitch) | 942 situs | Inti + Situs Populer | Mudah diperluas via `src/extractors/registry.mr` |
| Binary Native Single-File | Tidak (Python) | **329 KB ELF64** | `mora build --native` (`-O3 -march=native -pthread`) |
