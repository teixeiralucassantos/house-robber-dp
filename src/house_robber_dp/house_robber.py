"""Maximizing the total value collected from a row of houses
without ever robbing two adjacent houses, built from scratch via
bottom-up dynamic programming in O(1) extra space - the classic
"House Robber" problem, which is really just maximizing a sum over
a non-adjacent subset of a sequence."""

from __future__ import annotations

__all__ = ["max_robbery_value"]


def max_robbery_value(house_values: list[int]) -> int:
    """Returns the maximum total value obtainable by choosing a
    subset of `house_values` with no two chosen houses adjacent in
    the list.

    For each house in order, two running totals are tracked:
    `rob_this` is the best total achievable *if this house is
    robbed* (which forces the previous house to be skipped, so it
    is the best total excluding the previous house, plus this
    house's own value), and `skip_this` is the best total
    achievable *if this house is not robbed* (which is simply the
    best of the two totals from the previous house, since skipping
    imposes no constraint on what happened before). After
    processing every house, the answer is the better of the two
    final totals - whichever decision ends up winning for the very
    last house in the row.
    """
    rob_this, skip_this = 0, 0

    for value in house_values:
        rob_this, skip_this = skip_this + value, max(rob_this, skip_this)

    return max(rob_this, skip_this)
