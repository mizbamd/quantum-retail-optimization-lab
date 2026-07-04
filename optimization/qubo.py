"""QUBO builder for microspace shelf allocation (simulator-scale)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Sku:
    sku_id: str
    revenue_score: float
    vendor: str
    min_facings: int = 0


@dataclass(frozen=True)
class FixtureSlot:
    slot_id: str
    zone: str


def build_qubo(slots: list[FixtureSlot], skus: list[Sku], penalty_unassigned: float = 2.0) -> dict[tuple[int, int], float]:
    """Variables x_{i,j} = 1 if SKU j placed in slot i. Linear terms reward revenue; quadratic penalties enforce one SKU per slot."""
    n_slots = len(slots)
    n_skus = len(skus)
    n_vars = n_slots * n_skus
    q: dict[tuple[int, int], float] = {}

    def var_index(slot_idx: int, sku_idx: int) -> int:
        return slot_idx * n_skus + sku_idx

    for s_idx, slot in enumerate(slots):
        for k_idx, sku in enumerate(skus):
            idx = var_index(s_idx, k_idx)
            q[(idx, idx)] = q.get((idx, idx), 0.0) - sku.revenue_score
            # one-hot per slot: (sum_j x_ij - 1)^2 → pairwise penalty 2*x_ij*x_ik for j!=k
            for k2 in range(k_idx + 1, n_skus):
                idx2 = var_index(s_idx, k2)
                q[(idx, idx2)] = q.get((idx, idx2), 0.0) + 2.0

    # soft penalty for empty slots
    for s_idx in range(n_slots):
        for k_idx, _ in enumerate(skus):
            idx = var_index(s_idx, k_idx)
            q[(idx, idx)] = q.get((idx, idx), 0.0) + penalty_unassigned

    return q


def decode_assignment(bits: list[int], n_slots: int, n_skus: int) -> dict[str, str | None]:
    assignment: dict[str, str | None] = {}
    for s_idx in range(n_slots):
        placed = None
        for k_idx in range(n_skus):
            if bits[s_idx * n_skus + k_idx] == 1:
                placed = f"SKU-{k_idx}"
        assignment[f"slot-{s_idx}"] = placed
    return assignment
