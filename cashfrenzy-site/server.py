import os, json
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORT = int(os.environ.get("PORT", "8080"))
RD = {}
RD_PATH = ROOT / "redirects.json"
RD_MTIME = 0

def load_rd():
    global RD, RD_MTIME
    try:
        m = RD_PATH.stat().st_mtime
        if m != RD_MTIME:
            RD = json.loads(RD_PATH.read_text(encoding="utf-8"))
            RD_MTIME = m
    except Exception:
        RD = {}

load_rd()

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def _serve_indexnow_key(self, path: str) -> bool:
        # Exact IndexNow key file at domain root: /{32-hex}.txt → text/plain body = key
        name = Path(path).name
        if not (len(name) == 36 and name.endswith(".txt") and name[:-4].isalnum()):
            return False
        key = name[:-4]
        fp = ROOT / name
        if not fp.is_file():
            return False
        body = fp.read_bytes().strip()
        if body.decode("ascii", "ignore") != key:
            # rewrite to exact key bytes if drift
            body = key.encode("ascii")
            fp.write_bytes(body)
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "public, max-age=300")
        self.send_header("X-Robots-Tag", "noindex")
        self.end_headers()
        self.wfile.write(body)
        return True

    def do_GET(self):
        load_rd()
        host = (self.headers.get("Host") or "").split(":")[0].lower()
        path = self.path.split("?", 1)[0]
        qs = ""
        if "?" in self.path:
            qs = self.path[self.path.index("?"):]
        try:
            from urllib.parse import unquote
            path = unquote(path)
        except Exception:
            pass
        if self._serve_indexnow_key(path):
            return
        if host.startswith("www."):
            self.send_response(301)
            self.send_header("Location", "https://" + host[4:] + self.path)
            self.end_headers()
            return
        rp = path if path.endswith("/") else path + "/"
        if path != "/" and "." not in Path(path).name:
            # directory style
            pass
        tg = RD.get(rp) or RD.get(path)
        if tg:
            if tg in ("410", "__410__"):
                self.send_response(410)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.send_header("Cache-Control", "public, max-age=3600")
                self.send_header("X-Robots-Tag", "noindex")
                self.end_headers()
                self.wfile.write(b"Gone")
                return
            loc = "https://" + host + tg + qs
            self.send_response(301)
            self.send_header("Location", loc)
            self.send_header("Cache-Control", "public, max-age=86400")
            self.end_headers()
            return
        return super().do_GET()

    def do_HEAD(self):
        return self.do_GET()

    def log_message(self, fmt, *args):
        return

ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
