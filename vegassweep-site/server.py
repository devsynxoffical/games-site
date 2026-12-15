import os, mimetypes, gzip
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent
PORT = int(os.environ.get("PORT", "8080"))
CANON = "vegassweepdistributor.com"
TYPES = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "application/javascript; charset=utf-8",
         ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml",
         ".ico": "image/x-icon", ".xml": "application/xml; charset=utf-8", ".txt": "text/plain; charset=utf-8", ".json": "application/json"}
HIDDEN = {"server.py", "Dockerfile", "README-DEPLOY.txt"}

class H(BaseHTTPRequestHandler):
    server_version = "vs"
    def _send(self, code, body=b"", ctype="text/plain; charset=utf-8", extra=None, head=False):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
        self.send_header("Strict-Transport-Security", "max-age=31536000")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if not head:
            self.wfile.write(body)

    def handle_req(self, head):
        host = (self.headers.get("Host") or "").split(":")[0].lower()
        raw = self.path
        path = unquote(raw.split("?", 1)[0])
        if host.startswith("www."):
            return self._send(301, b"", extra={"Location": "https://" + CANON + raw}, head=head)
        if ".." in path.split("/"):
            return self._send(404, b"Not found", head=head)
        if path == "/index.html" or path.endswith("/index.html"):
            return self._send(301, b"", extra={"Location": path[:-10] + (("?" + raw.split("?", 1)[1]) if "?" in raw else "")}, head=head)
        fp = (ROOT / path.lstrip("/"))
        if fp.is_dir():
            if not path.endswith("/"):
                return self._send(301, b"", extra={"Location": path + "/" + (("?" + raw.split("?", 1)[1]) if "?" in raw else "")}, head=head)
            fp = fp / "index.html"
        if not fp.is_file() or fp.name in HIDDEN or fp.name.startswith("."):
            return self._send(404, b"Not found", extra={"Cache-Control": "public, max-age=300"}, head=head)
        body = fp.read_bytes()
        ctype = TYPES.get(fp.suffix.lower()) or mimetypes.guess_type(str(fp))[0] or "application/octet-stream"
        cache = "no-cache" if fp.suffix == ".html" else "public, max-age=86400"
        extra = {"Cache-Control": cache}
        if fp.suffix.lower() in (".html", ".css", ".js", ".svg", ".xml", ".txt", ".json"):
            extra["Vary"] = "Accept-Encoding"
            if len(body) > 512 and "gzip" in (self.headers.get("Accept-Encoding") or "").lower():
                body = gzip.compress(body, 6)
                extra["Content-Encoding"] = "gzip"
        self._send(200, body, ctype, extra, head)

    def do_GET(self): self.handle_req(False)
    def do_HEAD(self): self.handle_req(True)
    def log_message(self, *a): pass

ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
