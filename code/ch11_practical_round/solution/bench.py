"""Stage 4. One hot key: what each meter stores and how long it takes.

Run with: python3 bench.py
"""
import time

from clock import FakeClock
from meter import BucketMeter, UsageMeter

WINDOW = 60          # seconds
SECONDS = 120        # length of the run
PER_SECOND = 2000    # events per second on the hot key


def run(meter_class):
    clock = FakeClock()
    meter = meter_class(WINDOW, clock)
    peak = used = 0
    started = time.perf_counter()
    for _ in range(SECONDS):
        for _ in range(PER_SECOND):
            meter.record("hot", 1)
        used = meter.used("hot")
        peak = max(peak, meter.stored("hot"))
        clock.advance(1)
    elapsed = time.perf_counter() - started
    return used, peak, elapsed


def main():
    print(f"{SECONDS * PER_SECOND} events, window {WINDOW}s")
    for meter_class in (UsageMeter, BucketMeter):
        used, peak, elapsed = run(meter_class)
        print(f"{meter_class.__name__:12} used={used} "
              f"peak entries={peak} time={elapsed:.2f}s")


if __name__ == "__main__":
    main()
