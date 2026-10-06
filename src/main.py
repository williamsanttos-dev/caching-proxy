from server import RequestHandler, CachingServer
from cli import parse_args
from cache import InMemoryCache


def main():
    args = parse_args()

    cache = InMemoryCache()

    # Cache é In-Memory, ele já inicia vazio junto com o processo do servidor.
    # Usar uma flag como --clear-cache aqui é inútil, porém quis manter para mudanças futuras.
    # cache.clear() if args.clear_cache else ...
    if args.clear_cache:
        cache.clear()
        print("CACHE LIMPO")

    server = CachingServer(("localhost", args.port), RequestHandler, args.origin, cache)

    print(f"Server running on port {args.port}")
    print(f"Origin: {args.origin}")

    server.serve_forever()


if __name__ == "__main__":
    main()
