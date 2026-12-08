[English](README.md) | [Bahasa Indonesia](README_ID.md)

<p align="left">
  <img src="assets/logo.svg" alt="Logo Mediora" width="240" />
</p>

# Mediora (`v0.6.0`)

**Downloader & extractor media native super cepat yang ditulis 100% dalam bahasa [Mora](https://github.com/MuaraAI/Mora) (`.mr`) oleh [MuaraAI](https://github.com/MuaraAI), terinspirasi oleh `yt-dlp`.**

- **Lisensi**: Apache-2.0
- **Versi**: `v0.6.0`
- **Dibuat dengan**: [Mora](https://github.com/MuaraAI/Mora) (`mora build --native`, binary ELF64 `329 KB`, tanpa runtime Python)
- **Surface**: Library Mora (`src/lib.mr`) + CLI Native (`mediora`)

## Benchmark vs `yt-dlp` (Python 3.14)

Diukur menggunakan [`compare/bench.py`](compare/bench.py) pada Linux x86_64:

![Benchmark Mediora vs yt-dlp](compare/benchmark.svg)

| Benchmark | Mediora (ms) | `yt-dlp` (ms) | Speedup |
| :--- | ---: | ---: | ---: |
| Cold Startup (`--version`) | **2.17 ms** | 680.91 ms | **313.4x lebih cepat** |
| Help Output (`--help`) | **2.44 ms** | 745.14 ms | **305.8x lebih cepat** |
| Ekstrak HTML Lokal + `-F` | **3.76 ms** | 3020.34 ms | **804.2x lebih cepat** |
| Unduh HTTP 10MB (`-q`) | **39.81 ms** | 3104.97 ms | **78.0x lebih cepat** |

### Unduhan Platform Nyata (Waktu + Peak RAM)

| Platform | Waktu Mediora | Waktu `yt-dlp` | Speedup | RAM Mediora | RAM `yt-dlp` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **YouTube** (`f=140` m4a) | **6.403 ms** | 12.084 ms | **1.89x lebih cepat** | **30,21 MB** | 79,73 MB (**2.64x** lebih hemat) |
| **TikTok** (`video/mp4`) | **5.766 ms** | 8.209 ms | **1.42x lebih cepat** | **15,82 MB** | 76,71 MB (**4.85x** lebih hemat) |
| **Instagram** (`Reel mp4`) | **4.765 ms** | 13.810 ms | **2.90x lebih cepat** | **20,66 MB** | 76,67 MB (**3.71x** lebih hemat) |
| **X / Twitter** (`2942x2076 mp4`) | **7.920 ms** | 10.421 ms | **1.32x lebih cepat** | **30,53 MB** | 76,20 MB (**2.50x** lebih hemat) |
| **Threads** (`Foto 1179x1544`) | **2.396 ms** | *Unsupported* | **Khusus Mediora** | **14,58 MB** | N/A |

## Platform & Fitur yang Didukung

- **Media & Platform yang Didukung**:
  - **YouTube**: Watch, Shorts, Embed, Live (`VISIONOS` + `ANDROID_VR` + fallback webpage), subtitle/caption, thumbnail, unduhan paralel `&range=`.
  - **TikTok**: Solver challenge SHA-256 PoW native (`sha256_bytes`), cookie `tt_chain_token`, ekstraksi MP4 langsung.
  - **Instagram**: Reels & Posts (ekstraksi `video_versions` / `video_url`).
  - **X / Twitter**: Ekstraksi MP4 + HLS langsung dengan parsing resolusi (`video.twimg.com`).
  - **Threads**: Ekstraksi video post `threads.com` / `threads.net` (`video_versions`).
  - **Situs Sosial & Video**: Vimeo, Reddit, Dailymotion, SoundCloud, Twitch.
  - **Generic Extractor**: URL media langsung (`.mp4`, `.webm`, `.mkv`, `.m4a`, `.mp3`, `.opus`, `.flac`, `.wav`, `.m3u8`, `.mpd`), HTML5 `<video>`/`<audio>`/`<source>`, OpenGraph `og:video`, JSON-LD `contentUrl`.
- **Fitur Mesin Inti**:
  - CLI kompatibel `yt-dlp` (`-f`, `-o`, `-S`, `-F`, `-j`, `-x`, `--audio-format`, `--merge-output-format`, `-N`, `--proxy`, `--cookies`, `--download-archive`, `-a`).
  - Selector format (`bv*+ba/b`, `[height<=1080]`, `[ext=mp4]`) & sorting kualitas.
  - Output template (`%(title)s [%(id)s].%(ext)s`, `%(a|b)s`, `--restrict-filenames`).
  - HLS (`m3u8` master/media + AES-128 CBC) & DASH (`mpd`) dengan worker pool OS-thread `spawn`/`join`.
  - Post-processing `ffmpeg` (muxing video+audio, ekstrak audio `-x` ke `mp3`/`m4a`/`opus`/`flac`/`wav`/`aac`, embed metadata).

## Instalasi & Unduh

### Opsi A: Installer Satu Baris (`curl` / PowerShell)

```bash
# Linux / macOS
curl -fsSL https://raw.githubusercontent.com/MuaraAI/mediora/main/install.sh | sh

# Windows (PowerShell)
irm https://raw.githubusercontent.com/MuaraAI/mediora/main/install.ps1 | iex
```

*(Tersedia juga via redirect Vercel: `curl -fsSL https://mediora.muaraai.com/install.sh | sh`)*

### Opsi B: Build dari Source (`mora >= 0.6.0`)

Mediora ditulis dalam **Mora**. Pasang toolchain Mora terlebih dahulu:

```bash
curl -fsSL https://raw.githubusercontent.com/MuaraAI/Mora/main/install.sh | sh
mora --version
```

Lalu clone & build binary native:

```bash
git clone https://github.com/MuaraAI/mediora.git
cd mediora
mora check src/main.mr
mora test tests/
mora build src/main.mr -o mediora --native
./mediora --version
```

### Skill AI Agent

```bash
npx skills add MuaraAI/Mora
npx skills add MuaraAI/mediora
```

## Penggunaan Cepat

```bash
./mediora --version
./mediora -F "https://example.com/video.html"
./mediora -f "bv*[height<=1080]+ba/b" -o "%(title)s [%(id)s].%(ext)s" <URL>
```

## Dokumentasi

- [Pusat Dokumentasi](docs/README_ID.md)
- [Desain & Arsitektur](DESIGN.md)
- [API Library](docs/api_ID.md)
- [Referensi CLI](docs/cli_ID.md)
- [Matriks Paritas Fitur](docs/parity-matrix_ID.md)
- [Roadmap (`v0.0.1` → `v0.5.0`)](docs/roadmap_ID.md)
- [Skill AI Agent (`skills/mediora/SKILL.md`)](skills/mediora/SKILL.md)
- [Website (`website/`)](website/)
- [Changelog](CHANGELOG_ID.md)

## Lisensi & Atribusi

Dilisensikan di bawah **Apache License 2.0** (lihat [LICENSE](LICENSE) dan [NOTICE](NOTICE)).

Mediora adalah implementasi clean-room dalam Mora (`.mr`) yang terinspirasi oleh **[yt-dlp](https://github.com/yt-dlp/yt-dlp)**.

## Dukung MuaraAI

Jika Mediora bermanfaat untuk proyek Anda, dukung pengembangan open-source kami melalui:
- [Saweria (MuaraAI)](https://saweria.co/MuaraAI)
- [SociaBuzz (MuaraAI)](https://sociabuzz.com/muaraai)

