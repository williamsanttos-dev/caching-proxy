import argparse


def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--origin", required=True)
    parser.add_argument("--clear-cache", action="store_true")

    return parser.parse_args()
