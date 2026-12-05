#!/usr/bin/env python3
"""Local preview server: python3 tools/serve.py [port]"""
import argparse
import functools
import gzip
import http.server
import os
import socketserver

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# No path aliases: the twelve libraries now live inside this tree under libraries/.


COMPRESS = {".html", ".css", ".js", ".json", ".xml", ".txt", ".svg"}


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            path = os.path.join(path, "index.html")
        if not os.path.isfile(path):
            return super().do_GET()
        try:
            with open(path, "rb") as f:
                data = f.read()
        except OSError:
            return super().do_GET()
        ctype = self.guess_type(path)
        ext = os.path.splitext(path)[1].lower()
        gz = ext in COMPRESS and "gzip" in self.headers.get("Accept-Encoding", "")
        if gz:
            data = gzip.compress(data, compresslevel=6)
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store, max-age=0")
        if gz:
            self.send_header("Content-Encoding", "gzip")
            self.send_header("Vary", "Accept-Encoding")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def do_HEAD(self):
        self.do_GET()

    def log_message(self, fmt, *args):
        pass


def lan_addresses():
    """Best-effort list of this machine's LAN IPv4 addresses (for the banner only)."""
    found = []
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(("192.0.2.1", 80))  # no packets are sent; picks the default route
            found.append(s.getsockname()[0])
        finally:
            s.close()
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if not ip.startswith("127.") and ip not in found:
                found.append(ip)
    except OSError:
        pass
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("port", nargs="?", type=int, default=8000)
    ap.add_argument("--host", default="127.0.0.1",
                    help="bind address (default 127.0.0.1). Use 0.0.0.0 to serve the LAN.")
    args = ap.parse_args()
    handler = functools.partial(Handler, directory=ROOT)
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer((args.host, args.port), handler) as httpd:
        print(f"serving {ROOT}")
        print(f"  local: http://127.0.0.1:{args.port}/")
        if args.host in ("0.0.0.0", "::", ""):
            for ip in lan_addresses():
                print(f"  LAN:   http://{ip}:{args.port}/")
        else:
            print(f"  bound to {args.host} only; add --host 0.0.0.0 for LAN access")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped")


if __name__ == "__main__":
    main()
