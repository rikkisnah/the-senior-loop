"""Standard-library moves that save minutes in a coding round."""
import bisect
import heapq
import itertools
import json
import re
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
from functools import lru_cache


# --- collections -----------------------------------------------------

def top_words(text, k):
    """The k most common words, ties broken by the word itself."""
    counts = Counter(text.lower().split())
    ranked = sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))
    return ranked[:k]


def nodes_by_rack(pairs):
    """Group (rack, node) pairs into {rack: [nodes]}."""
    racks = defaultdict(list)
    for rack, node in pairs:
        racks[rack].append(node)
    return dict(racks)


def last_lines(lines, n):
    """The last n items of any iterable, holding only n at a time."""
    return list(deque(lines, maxlen=n))


def bfs_order(graph, start):
    """Nodes in breadth-first order. popleft() is O(1) on a deque."""
    seen = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, ()):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return order


# --- heapq -----------------------------------------------------------

def k_largest(nums, k):
    """The k largest values, largest first, in O(n log k)."""
    return heapq.nlargest(k, nums)


def largest_first(nums):
    """Pop everything largest first. heapq is a min-heap: negate."""
    heap = [-n for n in nums]
    heapq.heapify(heap)
    out = []
    while heap:
        out.append(-heapq.heappop(heap))
    return out


# --- bisect ----------------------------------------------------------

def count_in_range(sorted_nums, lo, hi):
    """How many values v have lo <= v <= hi, in O(log n)."""
    left = bisect.bisect_left(sorted_nums, lo)
    right = bisect.bisect_right(sorted_nums, hi)
    return right - left


def value_at(times, values, t):
    """The value set at the latest time <= t, or None if none was."""
    i = bisect.bisect_right(times, t)
    return values[i - 1] if i else None


# --- itertools -------------------------------------------------------

def pairs_with_sum(nums, target):
    """Every pair of positions whose values add up to target."""
    return [(i, j)
            for (i, a), (j, b) in itertools.combinations(enumerate(nums), 2)
            if a + b == target]


def running_totals(nums):
    """Prefix sums: [3, 1, 2] gives [3, 4, 6]."""
    return list(itertools.accumulate(nums))


def runs(text):
    """Run-length pairs: 'aaabcc' gives [('a', 3), ('b', 1), ('c', 2)]."""
    return [(ch, len(list(group))) for ch, group in itertools.groupby(text)]


def neighbors(r, c):
    """The eight cells around (r, c)."""
    return [(r + dr, c + dc)
            for dr, dc in itertools.product((-1, 0, 1), repeat=2)
            if (dr, dc) != (0, 0)]


# --- functools.lru_cache ---------------------------------------------

@lru_cache(maxsize=None)
def ways_to_climb(n):
    """Ways to climb n stairs taking 1 or 2 at a time."""
    if n <= 1:
        return 1
    return ways_to_climb(n - 1) + ways_to_climb(n - 2)


# --- dataclasses -----------------------------------------------------

@dataclass(order=True)
class Job:
    """Sorts by priority, then name. `gpus` takes no part in ordering."""
    priority: int
    name: str
    gpus: int = field(default=1, compare=False)


def run_order(jobs):
    """Job names in the order a priority queue would run them."""
    heap = list(jobs)
    heapq.heapify(heap)
    return [heapq.heappop(heap).name for _ in range(len(heap))]


@dataclass(frozen=True)
class Cell:
    """Frozen, so it is hashable: it can go in a set or be a dict key."""
    row: int
    col: int


# --- sorting ---------------------------------------------------------

def rank_hosts(errors):
    """Hosts by error count, highest first, then by name."""
    return sorted(errors, key=lambda host: (-errors[host], host))


def by_rack_then_name_desc(nodes):
    """(rack, name) rows by rack A to Z, then name Z to A within a rack.

    A string cannot be negated, so one key tuple will not do. Use two
    stable sorts, least important key first.
    """
    rows = sorted(nodes, key=lambda n: n[1], reverse=True)
    return sorted(rows, key=lambda n: n[0])


# --- strings and text ------------------------------------------------

def parse_pairs(line):
    """'host=a1 temp=71' gives {'host': 'a1', 'temp': '71'}."""
    return dict(part.split("=", 1) for part in line.split())


LOG_LINE = re.compile(r"^(\S+) (\w+) gpu=(\d+) (.*)$")


def parse_log_line(line):
    """Split 'TIME LEVEL gpu=N message', or return None."""
    match = LOG_LINE.match(line.strip())
    if match is None:
        return None
    when, level, gpu, message = match.groups()
    return when, level, int(gpu), message


def join_report(counts):
    """Build output in a list and join once. Never += in a loop."""
    parts = [f"{name}: {n}" for name, n in sorted(counts.items())]
    return "\n".join(parts)


# --- files and JSON --------------------------------------------------

def count_levels(path):
    """Count log levels in a file of JSON lines. Return (counts, bad)."""
    counts = Counter()
    bad = 0
    with open(path) as handle:
        for line in handle:
            if not line.strip():
                continue
            try:
                counts[json.loads(line)["level"]] += 1
            except (ValueError, KeyError, TypeError):
                bad += 1
    return counts, bad
