#!/usr/bin/env python3
"""Serve the static site locally and apply Cloudflare Pages _headers rules."""

from __future__ import annotations

import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADERS_FILE = ROOT / "_headers"


def load_header_rules() -> list[tuple[str, list[tuple[str, str]]]]:
    rules: list[tuple[str, list[tuple[str, str]]]] = []
    current_path = None
    current_headers: list[tuple[str, str]] = []

    if not HEADERS_FILE.exists():
        return rules

    for raw_line in HEADERS_FILE.read_text(encoding="utf-8").splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        if raw_line[0] not in " \t":
            if current_path is not None:
                rules.append((current_path, current_headers))
            current_path = raw_line.strip()
            current_headers = []
            continue
        if current_path is None or ":" not in raw_line:
            continue
        name, value = raw_line.split(":", 1)
        current_headers.append((name.strip(), value.strip()))

    if current_path is not None:
        rules.append((current_path, current_headers))
    return rules


RULES = load_header_rules()


def headers_for(path: str) -> list[tuple[str, str]]:
    applied: list[tuple[str, str]] = []
    for pattern, headers in RULES:
        if pattern == "/*" or pattern == path:
            applied.extend(headers)
    return applied


class PreviewHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        for name, value in headers_for(self.path.split("?", 1)[0]):
            self.send_header(name, value)
        super().end_headers()

    def log_message(self, format, *args):
        print("[%s] %s" % (self.log_date_time_string(), format % args))


def main() -> None:
    parser = argparse.ArgumentParser(description="Preview the portfolio with security headers.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), PreviewHandler)
    print(f"Preview: http://{args.host}:{args.port}/")
    print("Serving", ROOT)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
