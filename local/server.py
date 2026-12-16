#!/usr/bin/env python3
"""Servidor local do Manual de configuração e sigilo do Scout.

Uso: python3 server.py [porta]   (padrão: 8000)
Serve apenas esta pasta, somente em localhost. Sem dependências.
"""
import http.server
import socketserver
import sys
from pathlib import Path

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(Path(__file__).resolve().parent), **kwargs)

if __name__ == "__main__":
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        print(f"Manual local em http://localhost:{PORT}  (Ctrl+C para parar)")
        httpd.serve_forever()
