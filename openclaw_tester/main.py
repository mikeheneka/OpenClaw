"""Simple CLI to exercise a basic HTTP request and report the result."""

from __future__ import annotations

import argparse
import textwrap
import time
from dataclasses import dataclass

import requests


@dataclass
class CheckResult:
    url: str
    status: int
    elapsed_ms: float
    ok: bool
    content_type: str | None
    body_excerpt: str


def run_check(url: str, timeout: float, excerpt_chars: int) -> CheckResult:
    """Perform a GET request and return a structured result."""

    start = time.perf_counter()
    response = requests.get(url, timeout=timeout)
    elapsed_ms = (time.perf_counter() - start) * 1000

    body = response.text
    excerpt = body[:excerpt_chars]
    if len(body) > excerpt_chars:
        excerpt += "…"

    return CheckResult(
        url=url,
        status=response.status_code,
        elapsed_ms=elapsed_ms,
        ok=response.ok,
        content_type=response.headers.get("Content-Type"),
        body_excerpt=excerpt,
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run a simple HTTP check to verify basic functionality",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--url",
        default="https://httpbin.org/get",
        help="URL to request",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=5.0,
        help="Request timeout in seconds",
    )
    parser.add_argument(
        "--show-body",
        action="store_true",
        help="Show a longer snippet of the response body",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    excerpt_chars = 500 if args.show_body else 200

    try:
        result = run_check(args.url, args.timeout, excerpt_chars)
    except requests.RequestException as exc:  # pragma: no cover - small tool
        parser.error(f"Request failed: {exc}")

    status_icon = "✅" if result.ok else "⚠️"
    print(
        f"{status_icon} GET {result.url} returned {result.status} in "
        f"{result.elapsed_ms:.2f} ms"
    )
    if result.content_type:
        print(f"   Content-Type: {result.content_type}")

    body_block = textwrap.indent(result.body_excerpt.strip(), "   ")
    print("   Body preview:\n" + body_block)


if __name__ == "__main__":  # pragma: no cover
    main()
