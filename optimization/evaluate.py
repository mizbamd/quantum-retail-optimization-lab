"""Score placements and compare optimizers."""
from __future__ import annotations

from optimization.greedy import total_revenue
from optimization.qubo import Sku, build_qubo


def qubo_energy(bits: list[int], q: dict[tuple[int, int], float]) -> float:
    energy = 0.0
    for (i, j), coeff in q.items():
        if i == j:
            energy += coeff * bits[i]
        elif bits[i] == 1 and bits[j] == 1:
            energy += coeff
    return energy


def random_search_best(q: dict[tuple[int, int], float], n_vars: int, trials: int = 200) -> tuple[list[int], float]:
    import random

    best_bits = [0] * n_vars
    best_energy = float("inf")
    for _ in range(trials):
        bits = [1 if random.random() > 0.7 else 0 for _ in range(n_vars)]
        energy = qubo_energy(bits, q)
        if energy < best_energy:
            best_bits, best_energy = bits, energy
    return best_bits, best_energy


def compare_methods(slots_count: int, skus: list[Sku]) -> dict:
    from optimization.greedy import greedy_allocate
    from optimization.qubo import FixtureSlot

    slots = [FixtureSlot(slot_id=f"slot-{i}", zone="A") for i in range(slots_count)]
    greedy = greedy_allocate(slots, skus)
    greedy_rev = total_revenue(greedy, skus)

    q = build_qubo(slots, skus)
    n_vars = slots_count * len(skus)
    bits, energy = random_search_best(q, n_vars)
    # energy is negative reward + penalties; report relative uplift vs greedy
    return {
        "greedy_revenue": greedy_rev,
        "qubo_search_energy": energy,
        "greedy_assignment": greedy,
    }
