"""Start with python3 app.py and visit http://127.0.0.1:8080."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json
from engine import assess, FIELDS


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/commands.js":
            self.send_body(Path(__file__).with_name("commands.js").read_text(encoding="utf-8"), "application/javascript")
        elif self.path == "/":
            page = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
            self.send_body(page.replace("__FIELDS__", json.dumps(FIELDS)), "text/html")
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/assess":
            return self.send_error(404)
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size < 4096 or self.headers.get_content_type() != "application/json":
                return self.send_error(400)
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                return self.send_error(400)
            result = assess(data)
        except (ValueError, RecursionError):
            return self.send_error(400)
        self.send_body(json.dumps(result), "application/json")

    def send_body(self, body, kind):
        raw = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)


if __name__ == "__main__":
    print("Open http://127.0.0.1:8080 in Chrome. Ctrl+C stops the server.")
    HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
