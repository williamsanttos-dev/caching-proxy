from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from datetime import datetime


class RequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.server.cache.cleanup()

        cache_key = self.path

        value = self.server.cache.get(cache_key)

        if value == None:
            self.forward()
            return

        dt = datetime.now()
        if dt > value[1]:
            # cleanup - lazy expiration
            self.server.cache.delete(cache_key)
            self.forward()
            return

        self.send_response(200)
        self.send_header("X-Cache", "HIT")
        self.end_headers()
        self.wfile.write(value[0])

    def forward(self):
        try:
            method = self.command
            path = self.path
            headers = self.headers

            url = self.server.origin + path

            request = Request(
                url,
                headers={
                    "User-Agent": "curl/8.0",
                    "Accept": "*/*",
                },
                method=method,
            )

            response = urlopen(request)

            self.send_response(response.status)

            for key, value in response.headers.items():
                self.send_header(key, value)

            self.send_header("X-Cache", "MISS")
            self.end_headers()

            body = response.read()

            self.server.cache.set(self.path, body)
            self.wfile.write(body)
        except HTTPError as e:
            print("status:", e.code)
            print("headers:", e.headers)
            print("body:", e.read().decode())
            self.send_response(e.code)
            self.end_headers()
        except Exception as e:
            print(e)


class CachingServer(HTTPServer):

    def __init__(self, server_address, handler, origin, cache):
        super().__init__(server_address, handler)

        self.origin = origin
        self.cache = cache
