[English](api.md) | [Bahasa Indonesia](api_ID.md)

# API Library Mediora

Import Mediora di proyek Mora mana pun lewat `mora pkg add` (dependensi `mora.toml`) atau import relatif:

```bash
mora pkg add mediora --git https://github.com/MuaraAI/mediora
# atau path lokal:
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
        print("Tersimpan: " + res.filepath)
    }
}
```

## Tipe Inti (`src/types.mr`)

- `Options`: Struct konfigurasi lengkap (`Options::default()`).
- `VideoInfo`: Metadata hasil ekstraksi (`id`, `title`, `uploader`, `duration`, `formats`, `subtitles`, `thumbnails`, `extractor`, `webpage_url`, dll.).
- `Format`: Stream individual (`format_id`, `url`, `ext`, `protocol`, `vcodec`, `acodec`, `width`, `height`, `fps`, `tbr`, `filesize`).
- `DownloadResult`: Hasil `download()` (`success`, `id`, `title`, `filepath`, `bytes_downloaded`, `elapsed_ms`, `error_message`).

## Fungsi Publik (`src/lib.mr`)

- `Mediora::new(opts: Options) -> Mediora`
- `Mediora::default() -> Mediora`
- `Mediora::version() -> str`
- `Mediora.extract_info(self, url: str) -> VideoInfo`
- `Mediora.download(self, url: str) -> DownloadResult`
- `default_options() -> Options`
- `parse_cli_args(args: list[str]) -> ParseResult`
