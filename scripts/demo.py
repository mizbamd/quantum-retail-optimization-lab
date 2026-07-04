#!/usr/bin/env python3
"""Compare classical greedy shelf allocation vs QUBO random search."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from optimization.evaluate import compare_methods
from optimization.qubo import Sku


def demo_skus() -> list[Sku]:
    return [
        Sku("SKU-A1", revenue_score=8.5, vendor="V1", min_facings=1),
        Sku("SKU-A2", revenue_score=7.2, vendor="V1"),
        Sku("SKU-B1", revenue_score=9.1, vendor="V2", min_facings=1),
        Sku("SKU-C1", revenue_score=6.4, vendor="V3"),
        Sku("SKU-D1", revenue_score=5.8, vendor="V4"),
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slots", type=int, default=4)
    parser.add_argument("--qiskit", action="store_true", help="Reserved for QAOA path (optional deps)")
    args = parser.parse_args()

    result = compare_methods(args.slots, demo_skus())
    if args.qiskit:
        result["qiskit"] = "optional — install requirements-qiskit.txt for QAOA experiments"
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
