from server import RequestHandler, CachingServer
from cli import parse_args


def main():
    args = parse_args()

    server = CachingServer(
        ("localhost", args.port),
        RequestHandler,
        args.origin,
    )

    print(f"Server running on port {args.port}")
    print(f"Origin: {args.origin}")

    server.serve_forever()


if __name__ == "__main__":
    main()
