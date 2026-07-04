"""Classical greedy shelf allocator baseline."""
from __future__ import annotations

from optimization.qubo import FixtureSlot, Sku


def greedy_allocate(slots: list[FixtureSlot], skus: list[Sku]) -> dict[str, str | None]:
    ranked = sorted(skus, key=lambda s: s.revenue_score, reverse=True)
    used_vendors: set[str] = set()
    assignment: dict[str, str | None] = {slot.slot_id: None for slot in slots}

    sku_iter = iter(ranked)
    for slot in slots:
        while True:
            try:
                sku = next(sku_iter)
            except StopIteration:
                break
            if sku.vendor in used_vendors and sku.min_facings == 0:
                continue
            assignment[slot.slot_id] = sku.sku_id
            used_vendors.add(sku.vendor)
            break
    return assignment


def total_revenue(assignment: dict[str, str | None], skus: list[Sku]) -> float:
    by_id = {s.sku_id: s for s in skus}
    return sum(by_id[sku_id].revenue_score for sku_id in assignment.values() if sku_id)
