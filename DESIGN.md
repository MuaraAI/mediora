# Mediora Design System (`DESIGN.md`)

Brand, visual identity, and interface direction for **Mediora**, the native Mora media downloader & extractor by **MuaraAI**.

## 1. Identity & Mood

- **Positioning:** A compact (`329 KB`), native C99 AOT media extraction & download engine. Fast, verifiable, and zero-bloat rather than flashy.
- **Logo Mark (Muara Stream + Play Arrow):** Two converging river-stream curves flowing into a sharp forward play/download triangle, representing multi-fragment streams (HLS/DASH/HTTP) converging into a single fast native pipeline.
- **Liveliness Dials:**
  - **ENERGY 2** (calm technical authority, crisp data hierarchy)
  - **RHYTHM 3** (asymmetric hero + benchmark chart + pipeline diagram + CLI/library tabs)
  - **MOTION 1** (subtle hover/focus transitions only, full `prefers-reduced-motion` support)

## 2. Color Palette (WCAG AA Verified)

### Dark Theme (Default)

- `--bg`: `#0F1115` (Deep Charcoal canvas)
- `--surface`: `#171A20` (Elevated panel)
- `--surface-alt`: `#1E232B` (Code & table header surface)
- `--text`: `#F0EEE9` (Warm Bone primary text, **16.30:1** on `--bg`)
- `--muted`: `#A3A8B2` (Secondary text, **7.92:1** on `--bg`)
- `--accent`: `#2DC49A` (Muara River Teal primary accent, **8.53:1** on `--bg`)
- `--accent-ink`: `#0B0E11` (Button text on `--accent`, **8.73:1**)
- `--warn`: `#F59E0B` (Comparison baseline / `yt-dlp` bar color)
- `--border`: `#3B4250` (Hairline structural divider)

### Light Theme (Toggle)

- `--bg`: `#F5F3EE` (Warm Paper canvas)
- `--surface`: `#FFFFFF` (Elevated panel)
- `--surface-alt`: `#EAE6DD` (Code & table header surface)
- `--text`: `#14171D` (Deep Ink primary text, **16.19:1** on `--bg`)
- `--muted`: `#4B5260` (Secondary text, **7.08:1** on `--bg`)
- `--accent`: `#0E7A5C` (Deep River Teal primary accent, **4.79:1** on `--bg`)
- `--accent-ink`: `#FFFFFF` (Button text on `--accent`, **5.31:1**)
- `--border`: `#D2CDC2` (Hairline structural divider)

## 3. Typography

- **Display & Headings:** `Plus Jakarta Sans`, `system-ui, -apple-system, sans-serif` (`-0.02em` tracking).
- **Body Copy:** `IBM Plex Sans`, `system-ui, sans-serif` (`1rem`, `1.6` line-height).
- **Code & Benchmarks:** `IBM Plex Mono`, `ui-monospace, monospace` (`font-variant-numeric: tabular-nums`).

## 4. Assets

- `assets/logo.svg`: Full horizontal wordmark + stream-play icon.
- `assets/favicon.svg`: Square `64x64` icon mark.
- `assets/og-image.svg`: `1200x630` social share card with verified `v0.5.0` metrics.
- `compare/benchmark.svg`: Head-to-head latency chart (`Mediora v0.5.0` vs `yt-dlp`).
