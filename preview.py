"""Read-only local preview. No editing, restore, or publishing endpoints."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, unquote
import argparse

ROOT = Path(__file__).resolve().parent
PUBLIC_SUFFIXES = {".html", ".css", ".js"}

class PreviewHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        relative = unquote(urlsplit(self.path).path).lstrip("/") or "index.html"
        target = (ROOT / relative).resolve()
        if ROOT not in target.parents or not target.is_file():
            self.send_error(404)
            return
        public_root_file = target.parent == ROOT and target.suffix in PUBLIC_SUFFIXES
        public_asset = relative.startswith("assets/") and target.is_relative_to(ROOT / "assets")
        if not (public_root_file or public_asset):
            self.send_error(404)
            return
        data = target.read_bytes()
        if target.suffix == ".html":
            data = data.replace(b"<head>", b'<head><meta name="portfolio-preview" content="read-only">', 1)
        self.send_response(200)
        self.send_header("Content-Type", self.guess_type(str(target)))
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    do_HEAD = do_GET

    def do_POST(self):
        self.send_error(405, "Read-only preview")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), PreviewHandler)
    print(f"Read-only portfolio preview: http://127.0.0.1:{server.server_port}/", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
