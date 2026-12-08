[English](cli.md) | [Bahasa Indonesia](cli_ID.md)

# Referensi CLI Mediora (`v0.6.0`)

```bash
mediora [OPSI] URL [URL...]
```

## Opsi Umum & Batch

| Flag | Deskripsi |
| :--- | :--- |
| `-h`, `--help` | Tampilkan teks bantuan dan keluar |
| `--version` | Tampilkan versi Mediora (`0.5.0`) dan keluar |
| `-i`, `--ignore-errors` | Lanjutkan jika terjadi error unduhan atau post-processing |
| `-a`, `--batch-file FILE` | Baca daftar URL dari berkas teks (satu URL per baris, `#` diabaikan) |

## Seleksi Video & Playlist

| Flag | Deskripsi |
| :--- | :--- |
| `-I`, `--playlist-items SPEC` | Indeks playlist dipisah koma |
| `--playlist-start N` | Indeks awal playlist (default `1`) |
| `--playlist-end N` | Indeks akhir playlist |
| `--max-downloads N` | Berhenti setelah mengunduh `N` berkas |
| `--no-playlist` | Unduh video saja jika URL merujuk ke playlist |
| `--yes-playlist` | Unduh seluruh playlist jika URL merujuk ke playlist |
| `--match-filter FILTER` | Filter video generik |
| `--download-archive FILE` | Lewati video yang sudah tercatat di `FILE` |

## Seleksi Format & Sorting

| Flag | Deskripsi |
| :--- | :--- |
| `-f`, `--format SPEC` | Ekspresi pemilihan format (default: `bv*+ba/b`) |
| `-S`, `--format-sort ORDER` | Urutkan format berdasarkan field tertentu |
| `-F`, `--list-formats` | Tampilkan tabel format yang tersedia dan keluar |
| `--merge-output-format FMT` | Kontainer saat menggabungkan video + audio (`mp4`, `mkv`, `webm`) |

## Opsi Unduhan & Jaringan

| Flag | Deskripsi |
| :--- | :--- |
| `-N`, `--concurrent-fragments N` | Jumlah thread fragmen paralel (`spawn`/`join`, default `4`) |
| `-R`, `--retries N` | Jumlah percobaan ulang HTTP dengan backoff (default `10`) |
| `-r`, `--limit-rate RATE` | Batas kecepatan unduhan (byte/detik) |
| `-c`, `--continue` | Lanjutkan berkas yang terputus (default) |
| `-w`, `--no-overwrites` | Jangan timpa berkas yang sudah ada |
| `--proxy URL` | URL proxy HTTP/HTTPS/SOCKS5 |
| `--cookies FILE` | Berkas `cookies.txt` format Netscape |
| `--user-agent UA` | Header `User-Agent` kustom |
| `--referer URL` | Header `Referer` kustom |
| `--add-header KEY:VALUE` | Header HTTP kustom (bisa diulang) |

## Filesystem & Output Template

| Flag | Deskripsi |
| :--- | :--- |
| `-o`, `--output TEMPLATE` | Template nama berkas (default: `%(title)s [%(id)s].%(ext)s`) |
| `-P`, `--paths PATH` | Direktori tujuan unduhan |
| `--restrict-filenames` | Batasi nama berkas hanya ke karakter ASCII |

## Verbositas & Simulasi

| Flag | Deskripsi |
| :--- | :--- |
| `-q`, `--quiet` | Mode senyap |
| `-v`, `--verbose` | Tampilkan informasi debug |
| `--no-warnings` | Sembunyikan peringatan |
| `-s`, `--simulate` | Simulasi tanpa mengunduh berkas media |
| `-j`, `--dump-json` | Cetak JSON `VideoInfo` hasil ekstraksi |
| `-J`, `--dump-single-json` | Cetak satu objek JSON untuk URL/playlist |
| `-g`, `--get-url` | Cetak URL media hasil resolusi |
| `-e`, `--get-title` | Cetak judul video |
| `--get-id` | Cetak ID video |
| `--get-filename` | Cetak nama berkas output |
| `--get-format` | Cetak ID format terpilih |

## Subtitle, Metadata & Post-Processing (`ffmpeg`)

| Flag | Deskripsi |
| :--- | :--- |
| `--write-subs` | Simpan berkas subtitle |
| `--write-auto-subs` | Simpan berkas subtitle otomatis |
| `--sub-langs LANGS` | Filter bahasa subtitle (default `en`) |
| `--write-info-json` | Simpan metadata ke `.info.json` |
| `--write-thumbnail` | Simpan gambar thumbnail ke disk |
| `-x`, `--extract-audio` | Konversi video menjadi audio saja via `ffmpeg` |
| `--audio-format FMT` | Format audio: `best`, `mp3`, `m4a`, `opus`, `flac`, `wav`, `aac` |
| `--audio-quality Q` | Kualitas audio `ffmpeg` (`0`..`10`, default `5`) |
| `--embed-thumbnail` | Tanam thumbnail ke berkas output |
| `--embed-metadata` | Tanam metadata judul, artis, dan tanggal |

## Contoh Penggunaan

```bash
# Lihat daftar format yang tersedia
mediora -F "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Video + audio terbaik hingga 1080p, gabung ke mp4
mediora -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 -o "%(title)s [%(id)s].%(ext)s" <URL>

# Ekstrak audio ke MP3
mediora -x --audio-format mp3 --audio-quality 0 <URL>

# Unduh fragmen HLS paralel (-N 8) dengan cookies Netscape dan proxy
mediora -N 8 --cookies cookies.txt --proxy http://127.0.0.1:8080 <URL>

# Unduh batch dengan pencatatan arsip
mediora -a urls.txt --download-archive downloaded.txt
```
