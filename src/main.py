from server import RequestHandler, CachingServer
from cli import parse_args
from cache import InMemoryCache


def main():
    args = parse_args()

    cache = InMemoryCache()

    server = CachingServer(("localhost", args.port), RequestHandler, args.origin, cache)

    print(f"Server running on port {args.port}")
    print(f"Origin: {args.origin}")

    server.serve_forever()


if __name__ == "__main__":
    main()
