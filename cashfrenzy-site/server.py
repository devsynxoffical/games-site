import os, json, gzip, mimetypes
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent
PORT = int(os.environ.get("PORT", "8080"))
TYPES = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "application/javascript; charset=utf-8",
         ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml",
         ".ico": "image/x-icon", ".xml": "application/xml; charset=utf-8", ".txt": "text/plain; charset=utf-8", ".json": "application/json"}
# Files that live in this folder but must never be served to visitors or crawlers.
HIDDEN = {"server.py", "dockerfile", "procfile", "runtime.txt", "readme-deploy.txt", "redirects.json"}
GZIP_EXT = {".html", ".css", ".js", ".svg", ".xml", ".txt", ".json"}
NOT_FOUND = (b'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
             b'<meta name="robots" content="noindex"><title>Page not found</title></head><body style="font-family:system-ui,sans-serif;'
             b'max-width:640px;margin:15vh auto;padding:0 20px;text-align:center"><h1>Page not found</h1>'
             b'<p>This page does not exist or has moved.</p><p><a href="/">Go to the home page</a></p></body></html>')
RD, RD_MTIME = {}, 0
RD_PATH = ROOT / "redirects.json"

def load_rd():
    global RD, RD_MTIME
    try:
        m = RD_PATH.stat().st_mtime
        if m != RD_MTIME:
            RD = json.loads(RD_PATH.read_text(encoding="utf-8"))
            RD_MTIME = m
    except Exception:
        RD = {}

class H(BaseHTTPRequestHandler):
    server_version = "site"
    sys_version = ""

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

    def _missing(self, head):
        self._send(404, NOT_FOUND, "text/html; charset=utf-8", {"Cache-Control": "public, max-age=300", "X-Robots-Tag": "noindex"}, head)

    def handle_req(self, head):
        load_rd()
        host = (self.headers.get("Host") or "").split(":")[0].lower()
        raw = self.path
        qs = ("?" + raw.split("?", 1)[1]) if "?" in raw else ""
        path = unquote(raw.split("?", 1)[0])
        if not path.startswith("/"):
            return self._missing(head)
        # 1. www -> bare domain
        if host.startswith("www."):
            return self._send(301, extra={"Location": "https://" + host[4:] + raw}, head=head)
        # 2. old URLs listed in redirects.json (value "410" means gone for good)
        tg = RD.get(path if path.endswith("/") else path + "/") or RD.get(path)
        if tg:
            if tg in ("410", "__410__"):
                return self._send(410, b"Gone", extra={"Cache-Control": "public, max-age=3600", "X-Robots-Tag": "noindex"}, head=head)
            return self._send(301, extra={"Location": "https://" + host + tg + qs, "Cache-Control": "public, max-age=86400"}, head=head)
        parts = [p for p in path.split("/") if p]
        if any(p == ".." or p.startswith(".") for p in parts):
            return self._missing(head)
        # 3. /page/index.html is a duplicate of /page/ -> send it to the folder URL
        if parts and parts[-1].lower() == "index.html":
            return self._send(301, extra={"Location": "/" + "/".join(parts[:-1]) + ("/" if len(parts) > 1 else "") + qs,
                                          "Cache-Control": "public, max-age=86400"}, head=head)
        fp = ROOT.joinpath(*parts) if parts else ROOT
        if fp.is_dir():
            if not path.endswith("/"):
                return self._send(301, extra={"Location": "/" + "/".join(parts) + "/" + qs}, head=head)
            fp = fp / "index.html"          # a folder with no index.html is a 404, never a file listing
        if not fp.is_file() or fp.name.lower() in HIDDEN:
            return self._missing(head)
        body = fp.read_bytes()
        ext = fp.suffix.lower()
        ctype = TYPES.get(ext) or mimetypes.guess_type(str(fp))[0] or "application/octet-stream"
        extra = {"Cache-Control": "no-cache" if ext == ".html" else ("public, max-age=3600" if ext in (".xml", ".txt") else "public, max-age=86400")}
        if len(parts) == 1 and ext == ".txt" and len(fp.stem) == 32:
            extra["X-Robots-Tag"] = "noindex"   # IndexNow key file
        if ext in GZIP_EXT:
            extra["Vary"] = "Accept-Encoding"
            if "gzip" in (self.headers.get("Accept-Encoding") or "").lower() and len(body) > 512:
                body = gzip.compress(body, 6)
                extra["Content-Encoding"] = "gzip"
        self._send(200, body, ctype, extra, head)

    def do_GET(self): self.handle_req(False)
    def do_HEAD(self): self.handle_req(True)
    def log_message(self, *a): pass

ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
