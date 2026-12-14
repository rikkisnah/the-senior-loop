# Chapter 12: coding with an AI assistant in the room

Code for the worked session: p95 latency per host from a log of JSON
lines.

| File | What it holds |
|---|---|
| `latency_suggested.py` | `percentile` as the assistant in the illustrative session first wrote it. It is one rank high for most inputs. Kept only so the test can show the difference. |
| `latency.py` | The version kept: nearest-rank `percentile`, `read_latency` and `p95_by_host`. |
| `test_latency.py` | The assistant's own test (both versions pass it), the hand example that tells them apart, and the edge cases. |

Run from the book's root:

```
python3 -m unittest discover -s code/ch12_ai_assisted -v
```

The session in the chapter is an illustration written for the book. It
is not a transcript from any product.
