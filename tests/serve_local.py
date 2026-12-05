"""Local server that behaves like the host for the things .htaccess configures.

python3 -m http.server ignores .htaccess, so two parts of the site cannot be tested with it:
the security headers (Content-Security-Policy and others) and the custom 404 page.
This server sends the same headers that src/.htaccess sets and answers unknown URLs with
src/404.html and status 404.

usage: python3 tests/serve_local.py [port]      (default 8081)
"""
import http.server
import os
import re
import sys

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")


def headers_from_htaccess():
    """Reads every 'Header always set Name "value"' line, so the test follows the real file."""
    text = open(os.path.join(SRC, ".htaccess"), encoding="utf-8").read()
    return re.findall(r'^\s*Header always set (\S+) "([^"]*)"', text, re.M)


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=SRC, **kwargs)

    def end_headers(self):
        for name, value in headers_from_htaccess():
            self.send_header(name, value)
        super().end_headers()

    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        body = open(os.path.join(SRC, "404.html"), "rb").read()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8081
    print("Serving %s with the .htaccess headers on http://localhost:%d/" % (SRC, port))
    http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
