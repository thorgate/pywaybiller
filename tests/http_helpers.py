"""A local HTTP server for HTTP-level tests of the generated client."""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from pywaybiller.openapi_client import ApiClient, Configuration

API_KEY = "test-prefix.test-secret"
API_KEY_HEADER = "X-Api-Key"

# A queued response that drops the connection without answering (the client sees a read error).
DROP = object()


class RecordingServer:
    """A local HTTP server that answers with queued responses and records every request it gets."""

    def __init__(self):
        self.requests = []
        self.responses = []
        self.default_response = (200, {}, b"{}")
        server = self

        class Handler(BaseHTTPRequestHandler):
            def _handle(self):
                length = int(self.headers.get("Content-Length") or 0)
                body = self.rfile.read(length) if length else b""
                server.requests.append(
                    {
                        "method": self.command,
                        "path": self.path,
                        "headers": dict(self.headers.items()),
                        "body": body,
                    }
                )
                response = server.responses.pop(0) if server.responses else server.default_response
                if response is DROP:
                    self.close_connection = True
                    return
                status, headers, payload = response
                self.send_response(status)
                headers = {"Content-Type": "application/json", **headers}
                for name, value in headers.items():
                    self.send_header(name, value)
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = do_HEAD = _handle

            def log_message(self, *args):
                pass

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.httpd.server_address[1]}"
        self.thread = threading.Thread(target=self.httpd.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)

    def queue(self, status, body=None, headers=None):
        payload = b"" if body is None else (body if isinstance(body, bytes) else json.dumps(body).encode())
        self.responses.append((status, headers or {}, payload))

    def drop(self):
        self.responses.append(DROP)

    def start(self):
        self.thread.start()
        return self

    def stop(self):
        self.httpd.shutdown()
        self.httpd.server_close()


def make_api_client(server, retries=None):
    configuration = Configuration(host=server.url, api_key={"ApiKeyAuth": API_KEY}, retries=retries)
    return ApiClient(configuration)
