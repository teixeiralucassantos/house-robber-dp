import random
from itertools import combinations

from house_robber_dp import max_robbery_value


def _brute_force(values):
    n = len(values)
    best = 0
    for size in range(n + 1):
        for combo in combinations(range(n), size):
            if all(combo[i + 1] - combo[i] > 1 for i in range(len(combo) - 1)):
                best = max(best, sum(values[i] for i in combo))
    return best


class TestMaxRobberyValue:
    def test_a_classic_example(self):
        assert max_robbery_value([1, 2, 3, 1]) == 4

    def test_a_larger_example(self):
        assert max_robbery_value([2, 7, 9, 3, 1]) == 12

    def test_an_empty_list(self):
        assert max_robbery_value([]) == 0

    def test_a_single_house(self):
        assert max_robbery_value([5]) == 5

    def test_two_houses_takes_only_the_larger(self):
        assert max_robbery_value([5, 1]) == 5

    def test_all_zero_values(self):
        assert max_robbery_value([0, 0, 0]) == 0


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_match_an_exhaustive_subset_search(self):
        """The core correctness property: the O(1)-space rolling-
        variable DP must match a brute-force reference that
        exhaustively checks every subset of indices with no two
        adjacent, taking the maximum sum - confirming the rob_this/
        skip_this recurrence correctly explores the same decision
        space, across many random lists."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(0, 10)
            values = [rng.randint(0, 30) for _ in range(n)]
            assert max_robbery_value(values) == _brute_force(values)
