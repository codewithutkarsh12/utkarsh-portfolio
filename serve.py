"""Local-only preview with the configured production headers; no public hosting."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parent
class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, '.cjs':'application/javascript'}
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT/'dist'), **kwargs)
    def end_headers(self):
        for item in json.loads((ROOT/'vercel.json').read_text())['headers'][0]['headers']:
            self.send_header(item['key'], item['value'])
        super().end_headers()
if __name__ == '__main__':
    ThreadingHTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
