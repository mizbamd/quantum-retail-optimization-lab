# Quantum Retail Optimization Lab

[![CI](https://github.com/mizbamd/quantum-retail-optimization-lab/actions/workflows/ci.yml/badge.svg)](./.github/workflows/ci.yml)

> **Simulator-only** QUBO formulation for microspace shelf allocation — compared against a classical greedy baseline. Ties to [`microspace-planogram-platform`](https://github.com/mizbamd/microspace-planogram-platform); not a production quantum claim.

## Problem

Given a fixed fixture with limited facings and a candidate item set, choose which SKUs to place to maximize expected revenue subject to:

- At most one SKU per facing slot
- Minimum facings for priority vendors
- Penalty for splitting a vendor block

This is a **binary quadratic** assignment — a credible retail use case for QAOA/simulated annealing exploration without buzzword baggage.

## What you can run

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python scripts/demo.py
```

Optional Qiskit path (heavier deps):

```bash
pip install -r requirements-qiskit.txt
python scripts/demo.py --qiskit
```

## Layout

| Path | Role |
|---|---|
| `optimization/qubo.py` | Build QUBO matrix from fixture + SKU revenue |
| `optimization/greedy.py` | Classical baseline allocator |
| `optimization/evaluate.py` | Score a placement vs constraints |
| `scripts/demo.py` | Run greedy vs simulated QUBO sampler |

## Related

- [microspace-planogram-platform](https://github.com/mizbamd/microspace-planogram-platform) — planogram data pipelines (#4)
- [item-cost-ledger-platform](https://github.com/mizbamd/item-cost-ledger-platform) — margin inputs (#5)
