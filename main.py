"""Fast exact 0/1 knapsack solver.

Reads a batch of cases from /input/<id>.in (or stdin when no /input file
is present) and writes one answer per case to /output/<id>.out (or stdout).

Per case, usable items are those with weight <= W and value > 0. The method
is picked per case from the four bounds the task guarantees:
  * every usable item fits -> answer is the sum of their values;
  * n <= 30 -> meet in the middle;
  * otherwise the cheaper of a DP over capacities (n*W small) and a DP over
    values (n*total_value small), both done with list comprehensions so the
    inner loop runs at C speed instead of in Python bytecode.
"""

import os
import sys
from bisect import bisect_right


def solve_cap(items, W):
    """DP over capacities: dp[w] = best value with weight exactly <= w."""
    dp = [0] * (W + 1)
    for wi, vi in items:
        if wi > W:
            continue
        prev = dp
        cand = [x + vi for x in prev[:W + 1 - wi]]
        dp = prev[:wi] + [a if a >= b else b for a, b in zip(prev[wi:], cand)]
    return dp[W]


def solve_val(items, W, total_v):
    """DP over values: dp[v] = least weight achieving value v.

    Updated in place, scanning values from high to low, so each item is
    used at most once and no per-item copy of the table is allocated.
    """
    INF = 10 ** 30
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for wi, vi in items:
        if vi == 0:
            continue
        for v in range(total_v, vi - 1, -1):
            cand = dp[v - vi] + wi
            if cand < dp[v]:
                dp[v] = cand
    best = 0
    for v in range(total_v, -1, -1):
        if dp[v] <= W:
            best = v
            break
    return best


def _subsets(items):
    """All (weight, value) pairs of a half, pruned to non-dominated ones."""
    pairs = [(0, 0)]
    for wi, vi in items:
        pairs += [(w + wi, v + vi) for w, v in pairs]
    pairs.sort()
    pruned = []
    best_v = -1
    for w, v in pairs:
        if v > best_v:
            pruned.append((w, v))
            best_v = v
    return pruned


def solve_mitm(items, W):
    """Meet in the middle for n <= 30."""
    half = len(items) // 2
    left = _subsets(items[:half])
    right = _subsets(items[half:])
    r_weights = [w for w, _ in right]
    r_values = [v for _, v in right]
    best = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect_right(r_weights, W - w) - 1
        if i >= 0 and v + r_values[i] > best:
            best = v + r_values[i]
    return best


def solve_case(items, W):
    """items: list of (weight, value) already filtered to usable ones."""
    if not items or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for wi, vi in items:
        total_w += wi
        total_v += vi
    if total_w <= W:
        return total_v
    n = len(items)
    if n <= 30:
        return solve_mitm(items, W)
    cost_cap = n * (W + 1)
    cost_val = n * (total_v + 1)
    if cost_cap <= cost_val:
        return solve_cap(items, W)
    return solve_val(items, W, total_v)


def main():
    in_path = None
    out_path = None
    if os.path.isdir("/input"):
        ins = [f for f in os.listdir("/input") if f.endswith(".in")]
        if ins:
            in_path = os.path.join("/input", ins[0])
            out_path = os.path.join(
                "/output", os.path.splitext(ins[0])[0] + ".out"
            )
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        answers = []
    else:
        t = nums[0]
        pos = 1
        answers = []
        for _ in range(t):
            n = nums[pos]
            W = nums[pos + 1]
            pos += 2
            items = []
            for _ in range(n):
                wi = nums[pos]
                vi = nums[pos + 1]
                pos += 2
                if wi <= W and vi > 0:
                    items.append((wi, vi))
            answers.append(solve_case(items, W))
    out = "\n".join(str(a) for a in answers)
    if out:
        out += "\n"
    if out_path is not None:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w") as f:
            f.write(out)
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
