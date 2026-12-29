[English](cli.md) | [Bahasa Indonesia](cli_ID.md)

# Mediora CLI Reference (`v0.6.4`)

```bash
mediora [OPTIONS] URL [URL...]
mediora serve [--host 127.0.0.1] [--port 8080]
```

## General & Batch Options

| Flag | Description |
| :--- | :--- |
| `-h`, `--help` | Print help text and exit |
| `--version` | Print Mediora version (`0.6.4`) and exit |
| `-i`, `--ignore-errors` | Continue on download or post-processing errors |
| `-a`, `--batch-file FILE` | Read URLs from a text file (one URL per line, `#` comments ignored) |

## Video & Playlist Selection

| Flag | Description |
| :--- | :--- |
| `-I`, `--playlist-items SPEC` | Comma-separated playlist indices to download |
| `--playlist-start N` | Playlist video index to start at (default `1`) |
| `--playlist-end N` | Playlist video index to end at |
| `--max-downloads N` | Abort after downloading `N` files |
| `--no-playlist` | Download only the video if URL refers to a playlist |
| `--yes-playlist` | Download the playlist if URL refers to a playlist |
| `--match-filter FILTER` | Generic video filter |
| `--download-archive FILE` | Skip videos already recorded in `FILE` |

## Format Selection & Sorting

| Flag | Description |
| :--- | :--- |
| `-f`, `--format SPEC` | Format selector expression (default: `bv*+ba/b`) |
| `-S`, `--format-sort ORDER` | Sort formats by specified fields |
| `-F`, `--list-formats` | Print available formats table and exit |
| `--merge-output-format FMT` | Container used when merging video + audio (`mp4`, `mkv`, `webm`) |

## Download & Network Options

| Flag | Description |
| :--- | :--- |
| `-N`, `--concurrent-fragments N` | Number of concurrent fragment threads (`spawn`/`join`, default `4`) |
| `-R`, `--retries N` | Number of HTTP retries with backoff (default `10`) |
| `-r`, `--limit-rate RATE` | Maximum download rate in bytes per second |
| `-c`, `--continue` | Resume partially downloaded files (default) |
| `-w`, `--no-overwrites` | Do not overwrite existing files |
| `--proxy URL` | HTTP/HTTPS/SOCKS5 proxy URL |
| `--cookies FILE` | Netscape `cookies.txt` file |
| `--user-agent UA` | Custom `User-Agent` header |
| `--referer URL` | Custom `Referer` header |
| `--add-header KEY:VALUE` | Custom HTTP header (repeatable) |

## Filesystem & Output Templates

| Flag | Description |
| :--- | :--- |
| `-o`, `--output TEMPLATE` | Output filename template (default: `%(title)s [%(id)s].%(ext)s`) |
| `-P`, `--paths PATH` | Base directory for downloaded files |
| `--restrict-filenames` | Restrict filenames to ASCII characters only |

## Verbosity & Simulation

| Flag | Description |
| :--- | :--- |
| `-q`, `--quiet` | Suppress normal output |
| `-v`, `--verbose` | Print debugging information |
| `--no-warnings` | Suppress warnings |
| `-s`, `--simulate` | Do not download media files |
| `-j`, `--dump-json` | Print extracted `VideoInfo` JSON |
| `-J`, `--dump-single-json` | Print single JSON object for URL/playlist |
| `-g`, `--get-url` | Print resolved media URL(s) |
| `-e`, `--get-title` | Print video title |
| `--get-id` | Print video ID |
| `--get-filename` | Print rendered output filename |
| `--get-format` | Print selected format ID |

## Subtitles, Metadata & Post-Processing (`ffmpeg`)

| Flag | Description |
| :--- | :--- |
| `--write-subs` | Write subtitle file |
| `--write-auto-subs` | Write auto-generated subtitle file |
| `--sub-langs LANGS` | Subtitle language filter (default `en`) |
| `--write-info-json` | Write metadata to `.info.json` |
| `--write-thumbnail` | Write thumbnail image to disk |
| `-x`, `--extract-audio` | Convert video to audio-only via `ffmpeg` |
| `--audio-format FMT` | Target audio format: `best`, `mp3`, `m4a`, `opus`, `flac`, `wav`, `aac` |
| `--audio-quality Q` | `ffmpeg` audio quality (`0`..`10`, default `5`) |
| `--embed-thumbnail` | Embed thumbnail in output file |
| `--embed-metadata` | Embed title, artist, and date metadata |

## Examples

```bash
# List available formats
mediora -F "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Best video + audio up to 1080p, merged to mp4
mediora -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 -o "%(title)s [%(id)s].%(ext)s" <URL>

# Extract audio as MP3
mediora -x --audio-format mp3 --audio-quality 0 <URL>

# Concurrent HLS fragments (-N 8) with Netscape cookies and proxy
mediora -N 8 --cookies cookies.txt --proxy http://127.0.0.1:8080 <URL>

# Batch download with archive tracking
mediora -a urls.txt --download-archive downloaded.txt

# Start the local Music HTTP REST API server
mediora serve --host 127.0.0.1 --port 8080
```

## Music HTTP API Server (`mediora serve`)

| Endpoint | Description |
| :--- | :--- |
| `GET /health` | Health check and server version |
| `GET /api/suggest?q=...&limit=10` | Real-time YouTube Music search autocomplete |
| `GET /api/trending?gl=ID&limit=20` | Regional trending songs from YouTube Music Explore |
| `GET /api/search?q=...&type=song\|album\|artist\|playlist\|live\|all&limit=10` | Search YouTube Music songs, albums, artists, playlists, or videos |
| `GET /api/album?id=MPREb_...&limit=50` | Fetch tracks in a YouTube Music album |
| `GET /api/artist?id=UC...&limit=20` | Fetch an artist's top songs |
| `GET /api/artist/profile?id=UC...&limit=20` | Fetch full artist profile (`top_songs`, `albums`, artwork) |
| `GET /api/playlist?url=...&limit=25` | Fetch tracks in a playlist |
| `GET /api/radio?url=...&limit=25` | Fetch smart infinite radio queue (`RDAMVM`) |
| `GET /api/related?url=...&limit=15` | Fetch Up Next / autoplay recommendations |
| `GET /api/info?url=...` | Return full `VideoInfo` metadata, chapters, tags, and formats |
| `GET /api/stream?url=...&quality=low\|medium\|high&exclude=IOS` | Resolve direct audio stream URL + `expires_at` as JSON |
| `GET /api/play?url=...&quality=low\|medium\|high&exclude=IOS` | `302` redirect to the audio stream for direct player playback |
| `GET /api/lyrics?url=...&artist=...&title=...&duration=...&format=lrc\|plain\|raw` | Fetch synced LRC (LRCLIB), official YT Music (`MPLYt_`), or caption lyrics |
