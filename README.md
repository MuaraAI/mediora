[English](README.md) | [Bahasa Indonesia](README_ID.md)

<p align="left">
  <img src="assets/logo.svg" alt="Mediora logo" width="240" />
</p>

# Mediora (`v0.5.0`)

**A blazing-fast, native media downloader & extractor written 100% in [Mora](https://github.com/MuaraAI/Mora) (`.mr`) by [MuaraAI](https://github.com/MuaraAI), inspired by `yt-dlp`.**

- **License**: Apache-2.0
- **Version**: `v0.5.0` (GA)
- **Built with**: [Mora](https://github.com/MuaraAI/Mora) (`mora build --native`, `329 KB` single ELF64 binary, zero Python runtime)
- **Surfaces**: Mora Library (`src/lib.mr`) + Native CLI (`mediora`)

## Benchmark vs `yt-dlp` (Python 3.14)

Measured with [`compare/bench.py`](compare/bench.py) on Linux x86_64:

![Mediora vs yt-dlp Benchmark](compare/benchmark.svg)

| Benchmark | Mediora (ms) | `yt-dlp` (ms) | Speedup |
| :--- | ---: | ---: | ---: |
| Cold Startup (`--version`) | **2.17 ms** | 680.91 ms | **313.4x faster** |
| Help Output (`--help`) | **2.44 ms** | 745.14 ms | **305.8x faster** |
| Local HTML Extract + `-F` | **3.76 ms** | 3020.34 ms | **804.2x faster** |
| 10MB HTTP Download (`-q`) | **39.81 ms** | 3104.97 ms | **78.0x faster** |

## Installation & Download

### Option A: One-Line Installer (`curl` / PowerShell)

```bash
# Linux / macOS
curl -fsSL https://raw.githubusercontent.com/MuaraAI/mediora/main/install.sh | sh

# Windows (PowerShell)
irm https://raw.githubusercontent.com/MuaraAI/mediora/main/install.ps1 | iex
```

*(Also available via Vercel redirect: `curl -fsSL https://mediora.muaraai.com/install.sh | sh`)*

### Option B: Build from Source (`mora >= 0.6.0`)

Mediora is written in **Mora**. Install the Mora toolchain first:

```bash
curl -fsSL https://raw.githubusercontent.com/MuaraAI/Mora/main/install.sh | sh
mora --version
```

Then clone & build the native binary:

```bash
git clone https://github.com/MuaraAI/mediora.git
cd mediora
mora check src/main.mr
mora test tests/
mora build src/main.mr -o mediora --native
./mediora --version
```

### AI Agent Skill

```bash
npx skills add MuaraAI/Mora
npx skills add MuaraAI/mediora
```

## Quick Usage

```bash
./mediora --version
./mediora -F "https://example.com/video.html"
./mediora -f "bv*[height<=1080]+ba/b" -o "%(title)s [%(id)s].%(ext)s" <URL>
```

## Documentation

- [Documentation Hub](docs/README.md)
- [Design & Architecture](DESIGN.md)
- [Library API](docs/api.md)
- [CLI Reference](docs/cli.md)
- [Feature Parity Matrix](docs/parity-matrix.md)
- [Roadmap (`v0.0.1` → `v0.5.0`)](docs/roadmap.md)
- [AI Agent Skill (`skills/mediora/SKILL.md`)](skills/mediora/SKILL.md)
- [Website (`website/`)](website/)
- [Changelog](CHANGELOG.md)

## License & Attribution

Licensed under the **Apache License 2.0** (see [LICENSE](LICENSE) and [NOTICE](NOTICE)).

Mediora is a clean-room implementation in Mora (`.mr`) inspired by **[yt-dlp](https://github.com/yt-dlp/yt-dlp)**.

## Support MuaraAI

If Mediora helps your projects, you can support ongoing open-source development:
- [Saweria (MuaraAI)](https://saweria.co/MuaraAI)
- [SociaBuzz (MuaraAI)](https://sociabuzz.com/muaraai)

