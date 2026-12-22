# house-robber-dp

Maximizing the total value collected from a row of houses without
ever robbing two adjacent houses, built entirely from scratch via
bottom-up dynamic programming in O(1) extra space - the classic
"House Robber" problem.

## Decisions worth knowing

- **Two running totals are tracked per house, not one**: `rob_this`
  is the best total achievable *if this house is robbed* (which
  forces the previous house to be skipped, so it's the best total
  excluding the previous house, plus this house's own value), and
  `skip_this` is the best total achievable *if this house is not
  robbed* (simply the best of the two totals from the previous
  house, since skipping imposes no constraint on earlier choices).
- **The final answer is the better of the two final totals** -
  whichever decision (rob or skip) ends up winning for the very
  last house in the row, since either could be optimal depending
  on the specific values involved.
- **Only two scalar variables are needed, not a full DP array** -
  each house's pair of totals depends only on the immediately
  preceding house's pair, giving O(1) extra space instead of the
  O(n) a full table would use.
- **This is really just "maximum sum over a non-adjacent subset of
  a sequence"**, stripped of its house-and-burglar framing - worth
  naming explicitly, since the same recurrence applies to any
  problem with that same adjacency constraint.

## Usage

```python
from house_robber_dp import max_robbery_value

max_robbery_value([1, 2, 3, 1])     # 4  (rob houses 0 and 2, or 1 and 3)
max_robbery_value([2, 7, 9, 3, 1])  # 12 (rob houses 0, 2, and 4)
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a house-robbery
scenario, degenerate cases (empty, single house, two houses,
all-zero values), and 150 random lists matched against an
independent exhaustive subset-enumeration brute-force reference.

- `test_many_random_lists_match_an_exhaustive_subset_search` is
  the strongest available correctness check - confirming the
  `rob_this`/`skip_this` recurrence correctly explores the same
  decision space as checking every valid non-adjacent subset
  directly, across many random lists.

## Known limitations

- Only solves the linear (non-circular) version of the problem;
  the well-known variant where the houses are arranged in a circle
  (the first and last houses are also considered adjacent) would
  need two separate calls to this function on different sub-ranges,
  which this project does not implement.
- Assumes house values are non-negative in its demo and typical
  usage, though the algorithm itself works correctly with negative
  values too (it would simply tend to skip them).
