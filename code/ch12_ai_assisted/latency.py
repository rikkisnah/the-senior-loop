"""p95 latency per host from a log of JSON lines. The version kept."""
import json
from collections import defaultdict


def percentile(values, p):
    """Nearest-rank percentile for a whole-number p from 1 to 100.

    Sort the values. The answer is the value at rank ceil(p * n / 100),
    counting from one. It is always a value that was really measured.
    """
    if not values:
        raise ValueError("no values")
    ordered = sorted(values)
    rank = (p * len(ordered) + 99) // 100      # ceiling, in integers
    return ordered[rank - 1]


def read_latency(line):
    """Return (host, latency_ms) for a good line, or None for a bad one.

    A good line is a JSON object with a string "host" and a number
    "latency_ms" that is not negative. True and False are not numbers.
    """
    try:
        record = json.loads(line)
    except ValueError:
        return None
    if not isinstance(record, dict):
        return None
    host = record.get("host")
    latency = record.get("latency_ms")
    if not isinstance(host, str):
        return None
    if isinstance(latency, bool) or not isinstance(latency, (int, float)):
        return None
    if latency < 0:
        return None
    return host, latency


def p95_by_host(lines):
    """Return ({host: p95 latency}, number of bad lines skipped)."""
    by_host = defaultdict(list)
    skipped = 0
    for line in lines:
        if not line.strip():
            continue
        parsed = read_latency(line)
        if parsed is None:
            skipped += 1
            continue
        host, latency = parsed
        by_host[host].append(latency)
    result = {host: percentile(v, 95) for host, v in by_host.items()}
    return result, skipped
