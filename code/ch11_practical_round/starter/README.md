# Usage meter

You have 60 minutes. Work in Python 3 with the standard library only.

## The service

An API gateway needs to know how many tokens each API key has used over
the last `window` seconds. Callers record usage as it happens and ask
for the current total.

The window rule: an event at time `ts` is inside the window that ends at
`now` if `now - ts < window`. An event exactly `window` seconds old is
already out.

## Files

| File | What it is |
|---|---|
| `clock.py` | A real clock and a fake one. Plumbing. |
| `ranking.py` | `top_keys`, a ranking helper. Provided. |
| `meter.py` | `UsageMeter` and `BucketMeter`. Stubs for you. |
| `tests.py` | The tests. Run with `python3 tests.py`. |

## Stages

0. One test of the provided code fails. Find the bug and fix it.
1. Build `UsageMeter.record`, `used` and `top`. Events arrive in time
   order.
2. Build `record_at`. Events now arrive late and out of order, each
   with its own timestamp.
3. Build `BucketMeter`: the same answers for whole-second timestamps,
   holding at most `window` entries per key however busy the key is.
4. Measure. Add `stored(key)` to `UsageMeter`, then show what each
   meter stores and how long it takes on one very busy key.

Say what you would change at ten times the traffic.
