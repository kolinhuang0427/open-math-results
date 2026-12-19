#!/usr/bin/env python3
"""Zero-float exact verification of the K_7 metric weighted Facility Location
counterexample with no pure Nash equilibrium (arXiv:0809.4792, Section 8).

Checks:
  1. Complete graph K_7 metric axioms (zero diagonal, symmetry, strict
     positivity off-diagonal, and all 7^3 = 343 triangle inequalities).
  2. Positive integer weights w_i and facility opening costs beta_v.
  3. Strict domination of u_1..u_4 by v_1..v_3 (analytically and across all
     7^4 - 3^4 = 2320 profiles outside {v_1, v_2, v_3}^4).
  4. Exhaustive exact Fraction verification over all 7^4 = 2401 profiles in V^4:
     zero PNE, minimum additive improvement == 1/6, minimum multiplicative
     improvement ratio == 436/435.
  5. Independent verification of every single row of the 81-row witness table
     embedded in PROOF.md against exact Fraction evaluation.
  6. Sanity check: unweighted variant (w = [1, 1, 1, 1]) DOES admit a PNE, and
     a 2-agent restriction of our exact K_7 instance admits a PNE.
"""

from __future__ import annotations

import itertools
import re
from fractions import Fraction
from pathlib import Path

W = (1, 1, 1, 2)
# Vertices 0..3 = u_1..u_4 (agent residences), 4..6 = v_1..v_3 (candidate facilities)
BETA = (1000, 1000, 1000, 1000, 19, 41, 23)
D = (
    (0, 73, 54, 40, 51, 14, 55),
    (73, 0, 56, 53, 23, 78, 18),
    (54, 56, 0, 66, 79, 40, 38),
    (40, 53, 66, 0, 30, 26, 42),
    (51, 23, 79, 30, 0, 56, 41),
    (14, 78, 40, 26, 56, 0, 68),
    (55, 18, 38, 42, 41, 68, 0),
)


def cost(agent: int, profile: tuple[int, ...], weights: tuple[int, ...] = W) -> Fraction:
    loc = profile[agent]
    total_w = sum(weights[j] for j in range(len(weights)) if profile[j] == loc)
    assert total_w > 0
    wi = weights[agent]
    return wi * D[agent][loc] + Fraction(wi * BETA[loc], total_w)


def check_metric() -> None:
    n = len(D)
    assert n == 7
    assert all(len(row) == n for row in D)
    assert all(isinstance(D[x][y], int) for x in range(n) for y in range(n))
    for x in range(n):
        assert D[x][x] == 0
        for y in range(n):
            assert D[x][y] == D[y][x]
            if x != y:
                assert D[x][y] > 0
    tri_count = 0
    for x in range(n):
        for y in range(n):
            for z in range(n):
                assert D[x][z] <= D[x][y] + D[y][z], (x, y, z)
                tri_count += 1
    assert tri_count == 343
    # Verify D is the exact shortest-path closure of K_{4,3} bipartite distances
    for i in range(4):
        for k in range(4):
            if i != k:
                assert D[i][k] == min(D[i][j] + D[k][j] for j in (4, 5, 6))
    for j in (4, 5, 6):
        for l in (4, 5, 6):
            if j != l:
                assert D[j][l] == min(D[i][j] + D[i][l] for i in range(4))


def check_domination() -> None:
    w_tot = sum(W)
    assert w_tot == 5
    for i in range(4):
        lb_u = min(Fraction(W[i] * BETA[u], w_tot) + W[i] * D[i][u] for u in range(4))
        ub_v = max(Fraction(W[i] * BETA[v], W[i]) + W[i] * D[i][v] for v in (4, 5, 6))
        assert lb_u == 200 * W[i]
        assert ub_v <= 120 * W[i]
        assert lb_u > ub_v


def check_all_profiles() -> None:
    pne_count = 0
    min_diff = None
    min_ratio = None
    tightest_ratio_profile = None
    tightest_diff_profile = None

    for st in itertools.product(range(7), repeat=4):
        best_diff = Fraction(0)
        best_ratio = Fraction(1)
        for i in range(4):
            cur = cost(i, st)
            for v in range(7):
                if v == st[i]:
                    continue
                alt = st[:i] + (v,) + st[i + 1 :]
                nv = cost(i, alt)
                if nv < cur:
                    diff = cur - nv
                    ratio = cur / nv
                    if diff > best_diff:
                        best_diff = diff
                    if ratio > best_ratio:
                        best_ratio = ratio
        if best_diff == 0:
            pne_count += 1
        else:
            if min_diff is None or best_diff < min_diff:
                min_diff = best_diff
                tightest_diff_profile = st
            if min_ratio is None or best_ratio < min_ratio:
                min_ratio = best_ratio
                tightest_ratio_profile = st
            if any(x < 4 for x in st):
                assert best_diff >= 80, (st, best_diff)

    assert pne_count == 0, f"Found {pne_count} PNE!"
    assert min_diff == Fraction(1, 6), (min_diff, tightest_diff_profile)
    assert min_ratio == Fraction(436, 435), (min_ratio, tightest_ratio_profile)


def parse_frac(s: str) -> Fraction:
    s = s.strip().strip("$")
    return Fraction(s)


def check_proof_md_table() -> None:
    proof_path = Path(__file__).parent / "PROOF.md"
    text = proof_path.read_text(encoding="utf-8")
    pat = re.compile(
        r"^\|\s*\$\(v_([123]),v_([123]),v_([123]),v_([123])\)\$\s*"
        r"\|\s*\$\((\d+),(\d+),(\d+)\)\$\s*"
        r"\|\s*(\d+)\s*"
        r"\|\s*\$v_([123])\s*\\to\s*v_([123])\$\s*"
        r"\|\s*\$([0-9/]+)\$\s*"
        r"\|\s*\$([0-9/]+)\$\s*"
        r"\|\s*\$([0-9/]+)\$\s*\|$",
        re.MULTILINE,
    )
    matches = list(pat.finditer(text))
    assert len(matches) == 81, f"Expected 81 witness rows in PROOF.md, got {len(matches)}"
    seen = set()
    for m in matches:
        st = tuple(int(m.group(k)) + 3 for k in range(1, 5))
        assert st not in seen, f"Duplicate profile {st}"
        seen.add(st)
        w1, w2, w3 = int(m.group(5)), int(m.group(6)), int(m.group(7))
        for idx, fac in enumerate((4, 5, 6)):
            actual_w = sum(W[j] for j in range(4) if st[j] == fac)
            assert (w1, w2, w3)[idx] == actual_w
        agent = int(m.group(8)) - 1
        src = int(m.group(9)) + 3
        dst = int(m.group(10)) + 3
        assert st[agent] == src and src != dst
        cur_claimed = parse_frac(m.group(11))
        new_claimed = parse_frac(m.group(12))
        diff_claimed = parse_frac(m.group(13))
        cur_actual = cost(agent, st)
        new_actual = cost(agent, st[:agent] + (dst,) + st[agent + 1 :])
        assert cur_claimed == cur_actual, (st, cur_claimed, cur_actual)
        assert new_claimed == new_actual, (st, new_claimed, new_actual)
        assert diff_claimed == cur_actual - new_actual > 0, (st, diff_claimed)
    assert len(seen) == 81


def check_sanity_controls() -> None:
    # 1. Unweighted variant on the exact same K_7 instance HAS a PNE (potential game).
    unweighted = (1, 1, 1, 1)
    found_unweighted = False
    for st in itertools.product((4, 5, 6), repeat=4):
        if all(
            cost(i, st, unweighted) <= cost(i, st[:i] + (v,) + st[i + 1 :], unweighted)
            for i in range(4)
            for v in (4, 5, 6)
            if v != st[i]
        ):
            found_unweighted = True
            break
    assert found_unweighted, "Unweighted control must admit a PNE!"

    # 2. Check that every 2-agent restriction admits a PNE.
    for a, b in itertools.combinations(range(4), 2):
        w2 = (W[a], W[b])
        found2 = False
        for sa, sb in itertools.product((4, 5, 6), repeat=2):
            def c2(which: int, loc: int, other: int) -> Fraction:
                ag = a if which == 0 else b
                wi = w2[which]
                tw = wi + (w2[1 - which] if other == loc else 0)
                return wi * D[ag][loc] + Fraction(wi * BETA[loc], tw)
            if all(c2(0, sa, sb) <= c2(0, v, sb) for v in (4, 5, 6)) and all(
                c2(1, sb, sa) <= c2(1, v, sa) for v in (4, 5, 6)
            ):
                found2 = True
                break
        assert found2, f"2-agent control {(a, b)} must admit a PNE!"


def main() -> None:
    check_metric()
    check_domination()
    check_all_profiles()
    check_proof_md_table()
    check_sanity_controls()
    print(
        "PASS: K_7 strict integer metric (343 triangle inequalities), "
        "strict domination of u_1..u_4, all 7^4=2401 profiles (0 PNE, "
        "min diff=1/6, min ratio=436/435), all 81 PROOF.md table rows, "
        "and unweighted/2-player sanity controls verified."
    )


if __name__ == "__main__":
    main()
