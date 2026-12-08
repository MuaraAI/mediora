# Mediora — LLM & Agent Quick Reference

- **Project**: `mediora` v0.5.0 (Apache-2.0)
- **Language**: Mora (`.mr`) compiled with `mora build src/main.mr -o mediora --native`
- **Entrypoints**:
  - CLI: `src/main.mr`
  - Library: `src/lib.mr` (`Mediora`, `default_options()`, `parse_cli_args()`)
- **Modules**:
  - `src/types.mr`: `Format`, `VideoInfo`, `Options`, `DownloadResult`
  - `src/cli.mr`: `parse_args`, `help_text`, `mediora_version`
  - `src/template.mr`: `render_output_template`, `sanitize_filename`, `build_output_path`
  - `src/formats.mr`: `select_formats`, `sort_formats_desc`, `format_table`
  - `src/http_client.mr`: `http_request_with_retry`, `parse_cookies_text`, `resolve_url`
  - `src/downloader.mr`: `download_format`, `download_hls`, `download_direct`, `parse_m3u8`, `parse_mpd`
  - `src/postprocessor.mr`: `mux_video_audio`, `extract_audio`, `embed_metadata_file`
  - `src/extractors/{registry,youtube,social,generic}.mr`
- **Verify**: `mora check src/main.mr && mora test tests/ && mora build src/main.mr -o mediora --native`
