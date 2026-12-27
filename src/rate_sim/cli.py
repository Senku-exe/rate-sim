from __future__ import annotations

import argparse
import json
from .core import compare_all

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="rate-sim", description="Discrete-event rate-limiter comparator.")
    sub = p.add_subparsers(dest="cmd", required=True)
    cp = sub.add_parser("compare")
    cp.add_argument("--rate", type=float, default=5.0)
    cp.add_argument("--burst", type=float, default=5.0)
    cp.add_argument("--requests", type=int, default=30)
    cp.add_argument("--spacing", type=float, default=0.05)
    args = p.parse_args(argv)
    trace = [i * args.spacing for i in range(args.requests)]
    print(json.dumps(compare_all(trace, args.rate, args.burst, 1.0), indent=2))
    return 0
