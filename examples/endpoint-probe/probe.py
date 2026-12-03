"""Minimal reference HTTP endpoint health probe; standard library only."""
import argparse
import json
import math
import statistics
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def probe(url, timeout=5.0):
    if urlsplit(url).scheme not in ("http", "https"):
        raise ValueError("Only HTTP(S) endpoints are supported")
    started = time.monotonic()
    try:
        with urlopen(Request(url, headers={"User-Agent": "primerlinx-probe/1.0"}), timeout=timeout) as response:
            status = response.status
        return {"ok": 200 <= status < 300, "status": status,
                "latency_ms": round((time.monotonic() - started) * 1000, 3)}
    except HTTPError as exc:
        status = exc.code
        exc.close()
        return {"ok": False, "status": status,
                "latency_ms": round((time.monotonic() - started) * 1000, 3)}
    except (URLError, TimeoutError, OSError):
        return {"ok": False, "status": None,
                "latency_ms": round((time.monotonic() - started) * 1000, 3)}


def summarize(samples):
    successful = sorted(s["latency_ms"] for s in samples if s["ok"])
    return {"attempts": len(samples), "successes": len(successful),
            "failures": len(samples) - len(successful),
            "median_ms": statistics.median(successful) if successful else None,
            "p95_ms": successful[math.ceil(.95 * len(successful)) - 1] if successful else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="Authorized HTTP(S) health endpoint")
    parser.add_argument("--count", type=int, default=5)
    parser.add_argument("--timeout", type=float, default=5.0)
    args = parser.parse_args()
    if not 1 <= args.count <= 100 or not math.isfinite(args.timeout) or not 0 < args.timeout <= 60:
        parser.error("count must be 1–100 and timeout must be finite and in (0, 60]")
    if urlsplit(args.url).scheme not in ("http", "https"):
        parser.error("URL must use HTTP(S)")
    result = summarize([probe(args.url, args.timeout) for _ in range(args.count)])
    print(json.dumps(result, indent=2))
    return 1 if result["failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
