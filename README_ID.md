[English](README.md) | [Bahasa Indonesia](README_ID.md)

<p align="left">
  <img src="assets/logo.svg" alt="Logo Mediora" width="240" />
</p>

# Mediora (`v0.5.0`)

**Downloader & extractor media native super cepat yang ditulis 100% dalam bahasa [Mora](https://github.com/MuaraAI/Mora) (`.mr`) oleh [MuaraAI](https://github.com/MuaraAI), terinspirasi oleh `yt-dlp`.**

- **Lisensi**: Apache-2.0
- **Versi**: `v0.5.0` (GA)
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

