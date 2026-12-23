import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from allocator import compare_all_strategies

PUBLIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")


class MemoryAppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=PUBLIC_DIR, **kwargs)

    def log_message(self, format, *args):
        return

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/health":
            return self.send_json(200, {"status": "ok", "service": "memory-allocator"})
        return super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api/compare":
            return self.send_json(404, {"error": "Endpoint not found"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            blocks = [int(x) for x in body.get("blocks", []) if int(x) > 0]
            processes = [int(x) for x in body.get("processes", []) if int(x) > 0]
            if not blocks or not processes:
                return self.send_json(400, {"error": "Provide positive integer blocks and processes"})
            result = compare_all_strategies(blocks, processes)
            return self.send_json(200, result)
        except Exception as exc:
            return self.send_json(400, {"error": str(exc)})


def create_server(host="127.0.0.1", port=8085):
    return ThreadingHTTPServer((host, port), MemoryAppHandler)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8085"))
    srv = create_server("127.0.0.1", port)
    print(f"Memory Allocation Comparator running at http://127.0.0.1:{port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        srv.server_close()
