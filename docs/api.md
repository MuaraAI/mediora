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
- `VideoInfo`: Extracted metadata (`id`, `title`, `uploader`, `duration`, `formats`, `subtitles`, `thumbnails`, `extractor`, `webpage_url`, etc.).
- `Format`: Individual stream (`format_id`, `url`, `ext`, `protocol`, `vcodec`, `acodec`, `width`, `height`, `fps`, `tbr`, `filesize`).
- `DownloadResult`: Result of `download()` (`success`, `id`, `title`, `filepath`, `bytes_downloaded`, `elapsed_ms`, `error_message`).

## Public Functions (`src/lib.mr`)

- `Mediora::new(opts: Options) -> Mediora`
- `Mediora::default() -> Mediora`
- `Mediora::version() -> str`
- `Mediora.extract_info(self, url: str) -> VideoInfo`
- `Mediora.download(self, url: str) -> DownloadResult`
- `default_options() -> Options`
- `parse_cli_args(args: list[str]) -> ParseResult`
