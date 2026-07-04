import pytest

from optimization.evaluate import compare_methods, qubo_energy
from optimization.greedy import greedy_allocate, total_revenue
from optimization.qubo import FixtureSlot, Sku, build_qubo


def test_greedy_respects_slots():
    slots = [FixtureSlot("s1", "A"), FixtureSlot("s2", "A")]
    skus = [Sku("A", 5.0, "V1"), Sku("B", 9.0, "V2")]
    assignment = greedy_allocate(slots, skus)
    assert total_revenue(assignment, skus) == 14.0


def test_qubo_one_hot_penalty():
    slots = [FixtureSlot("s1", "A")]
    skus = [Sku("A", 3.0, "V1"), Sku("B", 4.0, "V2")]
    q = build_qubo(slots, skus)
    # both SKUs in single slot violates one-hot
    bad = [1, 1]
    good = [0, 1]
    assert qubo_energy(bad, q) > qubo_energy(good, q)


def test_compare_methods_runs():
    skus = [Sku("A", 8.0, "V1"), Sku("B", 6.0, "V2"), Sku("C", 5.0, "V3")]
    result = compare_methods(3, skus)
    assert result["greedy_revenue"] > 0
