#!/usr/bin/env python3
"""Head-to-head benchmark: Mediora (Native C99 AOT) vs yt-dlp (Python)."""

import http.server
import os
import shutil
import socketserver
import statistics
import subprocess
import sys
import tempfile
import threading
import time

MEDIORA_BIN = os.path.abspath("./mediora")
YTDLP_REPO = os.path.abspath("../yt-dlp")
TIME_BIN = shutil.which("time") or "/usr/bin/time"

HTML_PAGE = b"""<!DOCTYPE html>
<html>
<head>
  <meta property="og:title" content="Mediora Benchmark Sample Video" />
  <meta property="og:image" content="/thumb.jpg" />
</head>
<body>
  <video controls>
    <source src="/sample.mp4" type="video/mp4" />
  </video>
</body>
</html>
"""

PAYLOAD_10MB = b"M" * (10 * 1024 * 1024)


class BenchHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/video.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(HTML_PAGE)))
            self.end_headers()
            self.wfile.write(HTML_PAGE)
        elif self.path == "/sample.mp4":
            self.send_response(200)
            self.send_header("Content-Type", "video/mp4")
            self.send_header("Content-Length", str(len(PAYLOAD_10MB)))
            self.end_headers()
            self.wfile.write(PAYLOAD_10MB)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass


def run_timed(cmd, runs=10, env=None):
    times_ms = []
    for _ in range(runs):
        t0 = time.perf_counter()
        res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)
        dt = (time.perf_counter() - t0) * 1000.0
        if res.returncode == 0:
            times_ms.append(dt)

    rss_mb = -1.0
    if os.path.exists(TIME_BIN):
        t_res = subprocess.run(
            [TIME_BIN, "-f", "%M"] + cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True,
            env=env,
        )
        lines = [ln.strip() for ln in t_res.stderr.splitlines() if ln.strip().isdigit()]
        if lines:
            rss_mb = int(lines[-1]) / 1024.0

    return {
        "median_ms": statistics.median(times_ms) if times_ms else -1.0,
        "min_ms": min(times_ms) if times_ms else -1.0,
        "rss_mb": rss_mb,
    }


def main():
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), BenchHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()

    yt_env = os.environ.copy()
    yt_env["PYTHONPATH"] = YTDLP_REPO
    yt_cmd = [sys.executable, "-m", "yt_dlp"]

    try:
        m_size_kb = os.path.getsize(MEDIORA_BIN) / 1024.0
        print(f"Mediora binary size: {m_size_kb:.1f} KB")
        print(f"yt-dlp repo: {YTDLP_REPO}\n")

        b1_m = run_timed([MEDIORA_BIN, "--version"], runs=15)
        b1_y = run_timed(yt_cmd + ["--version"], runs=10, env=yt_env)

        b2_m = run_timed([MEDIORA_BIN, "--help"], runs=15)
        b2_y = run_timed(yt_cmd + ["--help"], runs=10, env=yt_env)

        url_html = f"http://127.0.0.1:{port}/video.html"
        b3_m = run_timed([MEDIORA_BIN, "-F", url_html], runs=10)
        b3_y = run_timed(yt_cmd + ["-F", url_html], runs=5, env=yt_env)

        with tempfile.TemporaryDirectory() as tmpdir:
            m_out = os.path.join(tmpdir, "m_out.mp4")
            y_out = os.path.join(tmpdir, "y_out.mp4")
            url_mp4 = f"http://127.0.0.1:{port}/sample.mp4"
            b4_m = run_timed([MEDIORA_BIN, "-q", "-o", m_out, url_mp4], runs=5)
            b4_y = run_timed(yt_cmd + ["-q", "--no-part", "-o", y_out, url_mp4], runs=5, env=yt_env)

        rows = [
            ("Cold Startup (--version)", b1_m, b1_y),
            ("Help Output (--help)", b2_m, b2_y),
            ("Local HTML Extract + -F", b3_m, b3_y),
            ("10MB HTTP Download (-q)", b4_m, b4_y),
        ]

        print("| Benchmark | Mediora (ms) | yt-dlp (ms) | Speedup | Mediora RSS | yt-dlp RSS |")
        print("| :--- | ---: | ---: | ---: | ---: | ---: |")
        for name, m, y in rows:
            sp = y["median_ms"] / m["median_ms"] if m["median_ms"] > 0 else 0.0
            m_rss = f"{m['rss_mb']:.2f} MB" if m["rss_mb"] >= 0 else "N/A"
            y_rss = f"{y['rss_mb']:.2f} MB" if y["rss_mb"] >= 0 else "N/A"
            print(
                f"| {name} | {m['median_ms']:.2f} ms | {y['median_ms']:.2f} ms | "
                f"**{sp:.1f}x faster** | {m_rss} | {y_rss} |"
            )
    finally:
        httpd.shutdown()


if __name__ == "__main__":
    main()
