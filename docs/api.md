[English](api.md) | [Bahasa Indonesia](api_ID.md)

# Mediora Library API

Import Mediora in any Mora project via `mora pkg add` (`mora.toml` dependency) or relative import:

```bash
mora pkg add mediora --git https://github.com/MuaraAI/mediora
# or local path:
mora pkg add mediora --path ../mediora
```

```mora
import "mediora"

fn main() {
    var opts = default_options()
    opts.format = "bv*[height<=1080]+ba/b"
    opts.output_template = "%(title)s [%(id)s].%(ext)s"

    let client = Mediora::new(opts)
    let info = client.extract_info("https://example.com/video.html")
    print(info.title)
    print(len(info.formats))

    let res = client.download("https://example.com/video.html")
    if res.success {
        print("Saved: " + res.filepath)
    }
}
```

## Core Types (`src/types.mr`)

- `Options`: Full configuration struct (`Options::default()`).
- `VideoInfo`: Extracted metadata (`id`, `title`, `track`, `artist`, `album`, `album_artist`, `genre`, `release_year`, `release_date`, `track_number`, `disc_number`, `tags`, `uploader`, `duration`, `formats`, `subtitles`, `thumbnails`, `chapters`, `extractor`, `webpage_url`, etc.).
- `TrackSummary`: Lightweight track item returned by search, album, artist, playlist, and related APIs (`id`, `title`, `artist`, `album`, `duration`, `thumbnail`, `url`, `extractor`, `is_live`).
- `AudioStreamInfo`: Resolved playable audio stream (`ok`, `id`, `title`, `track`, `artist`, `album`, `duration`, `thumbnail`, `stream_url`, `hls_url`, `client_name`, `user_agent`, `ext`, `acodec`, `abr`, `expires_at`, `error_message`).
- `ArtistProfile`: Full artist profile (`id`, `name`, `description`, `subscribers`, `thumbnail`, `url`, `top_songs`, `albums`).
- `Format`: Individual stream (`format_id`, `url`, `ext`, `protocol`, `vcodec`, `acodec`, `width`, `height`, `fps`, `tbr`, `abr`, `filesize`).
- `DownloadResult`: Result of `download()` (`success`, `id`, `title`, `filepath`, `bytes_downloaded`, `elapsed_ms`, `error_message`).

## Public Functions (`src/lib.mr`)

- `Mediora::new(opts: Options) -> Mediora`
- `Mediora::default() -> Mediora`
- `Mediora::version() -> str`
- `Mediora.extract_info(self, url: str) -> VideoInfo`
- `Mediora.download(self, url: str) -> DownloadResult`
- `Mediora.search(self, query: str, limit: i64) -> list[TrackSummary]`
- `Mediora.search_filtered(self, query: str, limit: i64, search_type: str) -> list[TrackSummary]` (`"all"`, `"song"`, `"album"`, `"artist"`, `"playlist"`, `"live"`)
- `Mediora.suggest(self, query: str, limit: i64) -> list[str]`
- `Mediora.get_trending(self, limit: i64, region: str) -> list[TrackSummary]`
- `Mediora.get_audio_stream(self, url_or_query: str) -> AudioStreamInfo`
- `Mediora.get_audio_stream_excluding(self, url_or_query: str, exclude_clients: str) -> AudioStreamInfo`
- `Mediora.get_album(self, browse_id: str, limit: i64) -> list[TrackSummary]`
- `Mediora.get_artist_top_songs(self, channel_id: str, limit: i64) -> list[TrackSummary]`
- `Mediora.get_artist_profile(self, channel_id: str, song_limit: i64, album_limit: i64) -> ArtistProfile`
- `Mediora.get_playlist(self, url: str, limit: i64) -> list[TrackSummary]`
- `Mediora.get_radio(self, url_or_id: str, limit: i64) -> list[TrackSummary]`
- `Mediora.get_related(self, url_or_id: str, limit: i64) -> list[TrackSummary]`
- `Mediora.get_lyrics(self, url: str, lang: str) -> str`
- `Mediora.get_lyrics_formatted(self, url: str, lang: str, format: str) -> str` (`"raw"`, `"plain"`, `"lrc"`)
- `Mediora.get_lyrics_by_query_dur(self, artist: str, track: str, duration_sec: i64, format: str) -> str`
- `default_options() -> Options`
- `parse_cli_args(args: list[str]) -> ParseResult`

## Official Native Bridge (`src/bridge.mr`)

Lightweight, spawn-free JSON API surface for C-ABI / JNI / Desktop v2 apps (e.g. Sonora). Compiles to a `322 KB` shared library via `MORA_NATIVE_COMPILER=rust mora build src/bridge.mr --shared -o libmediora_bridge.so`.

- `mediora_bridge_version_json()`
- `mediora_bridge_search_json(query, search_type, limit)`
- `mediora_bridge_suggest_json(query, limit)`
- `mediora_bridge_trending_json(region, limit)`
- `mediora_bridge_album_json(browse_id, limit)`
- `mediora_bridge_artist_profile_json(channel_id, limit)`
- `mediora_bridge_playlist_json(url, limit)`
- `mediora_bridge_radio_json(url_or_id, limit)`
- `mediora_bridge_extract_audio_json(url_or_id, quality, exclude_clients)`
- `mediora_bridge_lyrics_json(artist, title, duration_sec, format)`
