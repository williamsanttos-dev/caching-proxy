from http.server import HTTPServer, BaseHTTPRequestHandler


class RequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()

        self.wfile.write(b"Hello, World!")

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()

        self.path == "/test"

        self.wfile.write(b"OK\n")


class CachingServer(HTTPServer):

    def __init__(self, server_address, handler, origin):
        super().__init__(server_address, handler)

        self.origin = origin
