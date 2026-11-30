# Caching Proxy

A HTTP caching proxy server built with Python using only the standard library.

The project was developed as a practical exercise to explore HTTP communication, caching strategies, and data structures.

## Overview

The Caching Proxy acts as an intermediary between clients and an Origin Server. It receives HTTP requests, forwards them to the original server, and stores responses in memory.

When a client requests a resource that is already cached and still valid, the proxy returns the stored response without making another request to the Origin Server.

### Architecture

[](README.md) ![text](imgs/architecture.png)

## Features

- HTTP request forwarding.
- In-memory response caching.
- Cache HIT and MISS handling.
- TTL (Time To Live) for cache expiration.
- LRU (Least Recently Used) eviction policy.
- Dictionary + Doubly Linked List implementation.
- Configurable server port and Origin Server through CLI.

## Data Structures

The cache uses two data structures working together:

**Dictionary**

Stores cache keys and references to their corresponding Nodes, allowing efficient lookups.

**Doubly Linked List**

Maintains the order in which cache entries are accessed.

- `HEAD`: Least Recently Used (LRU).
- `TAIL`: Most Recently Used (MRU).

When an entry is accessed, its Node moves to the tail. When the cache reaches its maximum capacity, the Node at the head is removed.

This combination allows efficient lookups, insertions, removals, and movements.

## Configuration

The server is configured through command-line arguments:

| Argument   | Required | Default | Description        |
| ---------- | -------- | ------- | ------------------ |
| `--port`   | No       | `8000`  | Proxy server port. |
| `--origin` | Yes      | -       | Origin Server URL. |

## Getting Started

### Requirements

- Python 3.10+
- No external dependencies required.

### Running the project

Clone the repository:

```bash
git clone git@github.com:williamsanttos-dev/caching-proxy.git
cd caching-proxy/src
```

Start the proxy:

```bash
python main.py --origin https://rickandmortyapi.com/api
```

Or specify a custom port:

```bash
python main.py --port 3000 --origin https://rickandmortyapi.com/api
```

### Making requests

Once the proxy is running, send requests to its address:

```bash
curl -v http://localhost:8000/character/1 | jv
```

The proxy will forward the request to:

```text
https://rickandmortyapi.com/api/character/1
```

Subsequent requests can be served directly from the cache while the entry remains valid.

## Project Status

This project is currently unfinished.

The main goal was to explore caching mechanisms and apply data structures in a practical context, particularly the Doubly Linked List and LRU eviction policy.

Potential future improvements:

- Thread safety and concurrency management.
- Request Coalescing.
- Improved HTTP caching mechanisms.
- Additional automated tests.
- Cache metrics and observability.

## Learning Goals

- HTTP protocol and client-server communication.
- Reverse Proxy architecture.
- In-memory caching.
- Hash Maps and Doubly Linked Lists.
- LRU eviction policy.
- TTL and cache expiration.
- Python standard library.
- Concurrency and synchronization.

## Reference

Project idea: [roadmap.sh — Caching Server](https://roadmap.sh/projects/caching-server)
