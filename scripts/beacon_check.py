#!/usr/bin/env python3
"""
Rough beacon check: given timestamps (one per line, epoch seconds or
'YYYY-MM-DD HH:MM:SS') of connections from ONE host to ONE destination,
report interval statistics. A low standard deviation relative to the mean
(coefficient of variation) suggests regular, machine-like check-ins.

Usage: python3 beacon_check.py times.txt
This is a hint, not proof. Legitimate software (updaters, monitoring) also beacons.
"""
import statistics
import sys
from datetime import datetime


def parse(line: str) -> float:
    line = line.strip()
    try:
        return float(line)
    except ValueError:
        return datetime.strptime(line, "%Y-%m-%d %H:%M:%S").timestamp()


def main(path: str) -> None:
    with open(path) as f:
        times = sorted(parse(l) for l in f if l.strip())
    if len(times) < 5:
        sys.exit("Need at least 5 timestamps.")
    gaps = [b - a for a, b in zip(times, times[1:])]
    mean = statistics.mean(gaps)
    sd = statistics.pstdev(gaps)
    cv = sd / mean if mean else float("inf")
    print(f"connections: {len(times)}")
    print(f"mean interval: {mean:.1f}s  std dev: {sd:.1f}s  CV: {cv:.2f}")
    if cv < 0.2:
        print("Very regular timing: worth a closer look (check destination reputation).")
    elif cv < 0.5:
        print("Somewhat regular: could be jittered beaconing or normal software.")
    else:
        print("Irregular: less beacon-like.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
