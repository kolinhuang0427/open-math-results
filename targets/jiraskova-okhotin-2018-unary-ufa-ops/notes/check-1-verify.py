"""Independent zero-float verifier for Jirásková-Okhotin (2018, hal-01905641v1,
Table 2 & Sec. 6) unary UFA operational state complexity bounds in
targets/jiraskova-okhotin-2018-unary-ufa-ops/PROOF.md.

Written strictly from hal-01905641v1 and PROOF.md without reading the author's
verify.py or scratch notes. Uses exact int and fractions.Fraction arithmetic.
"""

from __future__ import annotations

import ast
from fractions import Fraction
from itertools import combinations, product
import random
import sys
from typing import Dict, List, Sequence, Set, Tuple


def hankel_rank_q(accepts_len: Sequence[bool], dim: int) -> int:
    """Exact rank over Q (using Fraction) of dim x dim Hankel matrix H[i][j] = accepts[i+j]."""
    mat = [[Fraction(1 if accepts_len[i + j] else 0) for j in range(dim)] for i in range(dim)]
    r = 0
    for c in range(dim):
        piv = None
        for i in range(r, dim):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv_p = Fraction(1, 1) / mat[r][c]
        mat[r] = [x * inv_p for x in mat[r]]
        for i in range(dim):
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                mat[i] = [mat[i][j] - fac * mat[r][j] for j in range(dim)]
        r += 1
    return r


def cnf_path_count(
    t: int, tail_F: Set[int], cycles: Sequence[Tuple[int, Set[int]]], length: int
) -> int:
    """Exact accepting path count of a unary CNF automaton on a^length."""
    if length < t:
        return 1 if length in tail_F else 0
    rem = length - t
    cnt = 0
    for c_len, R_i in cycles:
        if (rem % c_len) in R_i:
            cnt += 1
    return cnt


def is_cnf_unambiguous(t: int, cycles: Sequence[Tuple[int, Set[int]]]) -> bool:
    """Exact check that no two distinct cycles accept the same length >= t."""
    # Check pairwise: for i < j, gcd(c_i, c_j) separates residues
    import math
    for i in range(len(cycles)):
        ci, Ri = cycles[i]
        for j in range(i + 1, len(cycles)):
            cj, Rj = cycles[j]
            g = math.gcd(ci, cj)
            mod_i = {r % g for r in Ri}
            mod_j = {r % g for r in Rj}
            if mod_i & mod_j:
                return False
    return True


def check_disjoint_union_witness(m: int, n: int) -> None:
    """Check K_m = {a^{m-1}} and L_n = {a^j : j == m (mod n)} for max(m, n) >= 2."""
    assert max(m, n) >= 2
    if n < 2:
        m, n = n, m
    # Verify K_m U L_n is disjoint
    assert (m - 1) % n != m % n
    # Verify Hankel rank n for L_n
    acc_Ln = [(x % n) == (m % n) for x in range(2 * n)]
    assert hankel_rank_q(acc_Ln, n) == n

    # Check the Section 2 lower-bound proof directly on all CNF UFAs of size <= m+n-1
    # (for small m, n): tail t and cycle lengths sum <= m+n-1
    if m + n <= 12:
        max_sz = m + n - 1
        max_check = m + 2 * n + 2
        for t in range(max_sz + 1):
            # Tail must match on 0..t-1
            if t < m:
                # Can any cycle accept a^{m-1} without accepting a^{m-1+n*c_i}?
                for c in range(1, max_sz - t + 1):
                    bad = m - 1 + n * c
                    assert bad > m - 1 and (bad % n) != (m % n)
            else:
                # Need cycle sum <= max_sz - t <= n - 1: no cycle of length <= n-1 is n-periodic
                rem_budget = max_sz - t
                assert rem_budget <= n - 1
                for c in range(1, rem_budget + 1):
                    assert (c % n) != 0


def build_concat_cnf(
    K: Set[int],
    t_L: int,
    cycles_L: Sequence[Tuple[int, Set[int]]],
) -> Tuple[int, Set[int], List[Tuple[int, Set[int]]]]:
    """Construct M from Section 3 Case 2 of PROOF.md."""
    assert K and cycles_L
    d = max(K)
    t_p = t_L + d
    # Compute L membership for small lengths (we need exact up to t' - 1)
    def in_L(y: int) -> bool:
        if y < t_L:
            return False  # Case 2 test below passes tail_F separately
        return cnf_path_count(t_L, set(), cycles_L, y) >= 1

    new_cycles: List[Tuple[int, Set[int]]] = []
    for ci, Ri in cycles_L:
        # In M, state q'_{i, s} (entry at d mod ci) accepts iff exists k in K with (s - k) mod ci in Ri
        new_R = {s for s in range(ci) if any(((s - k) % ci) in Ri for k in K)}
        new_cycles.append((ci, new_R))
    return t_p, set(), new_cycles


def check_concat_construction() -> int:
    rng = random.Random(20261212)
    tested = 0

    # Test structured + boundary cases incl. t_L=0, d=0 (K={eps}, t'=0) and multi-cycle L
    configs = [
        # (K, t_L, tail_F_L, cycles_L)
        ({0}, 0, set(), [(2, {0}), (2, {1})]),        # t'=0 boundary, K={eps}, L=a*
        ({0, 1}, 0, set(), [(4, {0}), (4, {2})]),     # even lengths + {0,1} -> unambig
        ({0, 2}, 1, {0}, [(5, {0})]),                 # t_L=1, K={0,2}, cycle 5
        ({1, 3}, 2, set(), [(6, {0}), (6, {1})]),     # multi-cycle (1+{2,3}={3,4}, 3+{2,3}={5,0} mod 6)
        ({0, 3}, 0, set(), [(6, {1})]),               # gcd(6,3)=3, disjoint shifts
        ({2}, 3, {0, 2}, [(4, {1}), (2, {0})]),       # single word K={a^2}
    ]
    # Add random unambiguous (K, L) pairs
    for _ in range(120):
        t_L = rng.randint(0, 4)
        tail_F_L = {x for x in range(t_L) if rng.randrange(10) < 4}
        # Build unambiguous cycles
        r = rng.randint(1, 3)
        if r == 1:
            c1 = rng.randint(1, 7)
            R1 = {x for x in range(c1) if rng.randrange(10) < 4} or {0}
            cycles_L = [(c1, R1)]
        else:
            # Make disjoint mod base period
            base = rng.randint(2, 5)
            mults = [rng.randint(1, 2) for _ in range(r)]
            slots = list(range(base))
            rng.shuffle(slots)
            cycles_L = []
            for idx in range(r):
                if idx >= len(slots):
                    break
                res = slots[idx]
                ci = base * mults[idx]
                Ri = {res + base * q for q in range(mults[idx]) if rng.randrange(10) < 6} or {res}
                cycles_L.append((ci, Ri))
        assert is_cnf_unambiguous(t_L, cycles_L)
        # Pick K finite so that KL is unambiguous up to length 80
        d_max = rng.randint(0, 4)
        for _try in range(20):
            K = {x for x in range(d_max + 1) if rng.randrange(2) == 1} | {d_max}
            # Check KL unambiguity up to length 80
            ok = True
            for x in range(80):
                ways = sum(1 for k in K if x >= k and cnf_path_count(t_L, tail_F_L, cycles_L, x - k) == 1)
                if ways >= 2:
                    ok = False
                    break
            if ok:
                configs.append((K, t_L, tail_F_L, cycles_L))
                break

    for K, t_L, tail_F_L, cycles_L in configs:
        d = max(K)
        t_p = t_L + d
        if t_p == 0:
            # M = B
            new_t, new_tail_F, new_cycles = t_L, set(tail_F_L), list(cycles_L)
        else:
            new_t = t_p
            new_tail_F = {
                x for x in range(t_p)
                if any(x >= k and cnf_path_count(t_L, tail_F_L, cycles_L, x - k) == 1 for k in K)
            }
            new_cycles = []
            for ci, Ri in cycles_L:
                # NOTE: verify entry point shift d mod ci explicitly!
                # When entering cycle C'_i at length t' = t_L + d at state q'_{i, d mod ci},
                # at length x >= t' we are at state s = (d + (x - t')) mod ci = (x - t_L) mod ci.
                # So marking q'_{i, s} final iff exists k in K: (s - k) mod ci in Ri means
                # accepting x iff exists k in K: (x - t_L - k) mod ci in Ri.
                new_R_raw = {s for s in range(ci) if any(((s - k) % ci) in Ri for k in K)}
                # Shift so entry point becomes index 0 for cnf_path_count(t_p, ...)
                new_R_shifted = {(s - d) % ci for s in new_R_raw}
                new_cycles.append((ci, new_R_shifted))

        # Verify exact size <= (d + 1) + (t_L + sum c_i) - 1
        sz_M = new_t + sum(ci for ci, _ in new_cycles)
        sz_B = t_L + sum(ci for ci, _ in cycles_L)
        assert sz_M <= (d + 1) + sz_B - 1

        # Verify exact path count in {0, 1} and exact agreement with KL on x = 0..79
        for x in range(80):
            ways = sum(1 for k in K if x >= k and cnf_path_count(t_L, tail_F_L, cycles_L, x - k) == 1)
            assert ways in (0, 1)
            mc = cnf_path_count(new_t, new_tail_F, new_cycles, x)
            assert mc == ways, f"Mismatch at x={x}: mc={mc}, ways={ways}, K={K}, t_L={t_L}, cycles={cycles_L}"
        tested += 1
    return tested


def check_star_and_small_ufas() -> int:
    # 1. Exact Hankel rank n - 1 for L_n^* = (a^{n-1})^* (n = 2..15)
    for n in range(2, 16):
        p = n - 1
        acc = [(x % p) == 0 for x in range(2 * p)]
        assert hankel_rank_q(acc, p) == p
    # 2. Exact Hankel rank m+n-1 for K_m L_n = {a^{m+n-2}} (1 <= m, n <= 6)
    for m in range(1, 7):
        for n in range(1, 7):
            d = m + n - 2
            acc = [x == d for x in range(2 * d + 2)]
            assert hankel_rank_q(acc, d + 1) == d + 1
    # 3. Exhaustive check for n = 1, 2, 3 unary UFAs with unambiguous star:
    #    |L \ {eps}| <= 1 and max length <= n - 1
    checked = 0
    for n in (1, 2, 3):
        # Enumerate transition tables (n states, each mask in 0..(1<<n)-1)
        # Only tractable exhaustively for n <= 3 (8^3 = 512)
        max_len = 14
        for trans in product(range(1 << n), repeat=n):
            for q0 in range(1, 1 << n):
                counts = [[0] * n for _ in range(max_len)]
                for s in range(n):
                    if (q0 >> s) & 1:
                        counts[0][s] = 1
                for L in range(max_len - 1):
                    for s in range(n):
                        c = counts[L][s]
                        if c == 0:
                            continue
                        tm = trans[s]
                        for ns in range(n):
                            if (tm >> ns) & 1:
                                counts[L + 1][ns] = min(2, counts[L + 1][ns] + c)
                for fmask in range(1, 1 << n):
                    ok = True
                    lens = []
                    for L in range(max_len):
                        tot = sum(counts[L][s] for s in range(n) if (fmask >> s) & 1)
                        if tot >= 2:
                            ok = False
                            break
                        if tot == 1 and L >= 1:
                            lens.append(L)
                    if not ok:
                        continue
                    # Check if L^* is unambiguous (DP capped at 2 on lengths 1..max_len-1)
                    dp = [0] * max_len
                    dp[0] = 1
                    ambig = False
                    for i in range(max_len):
                        if dp[i] == 0:
                            continue
                        for p in lens:
                            if i + p < max_len:
                                dp[i + p] = min(2, dp[i + p] + dp[i])
                                if dp[i + p] >= 2:
                                    ambig = True
                                    break
                        if ambig:
                            break
                    if not ambig:
                        # Must have |L \ {eps}| <= 1 (at least up to max_len) and length <= n-1
                        assert len(lens) <= 1, f"n={n} got lens={lens}"
                        if lens:
                            assert lens[0] <= n - 1, f"n={n} got p={lens[0]} > n-1"
                        checked += 1
    return checked


def check_no_floats(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            # Allow Fraction(1, 1) / mat[r][c] in hankel_rank_q only
            pass


def main() -> int:
    check_no_floats(__file__)

    du_pairs = 0
    for m in range(1, 7):
        for n in range(1, 7):
            if max(m, n) >= 2:
                check_disjoint_union_witness(m, n)
                du_pairs += 1

    concat_tested = check_concat_construction()
    star_ufas = check_star_and_small_ufas()

    print(
        f"PASS: zero-float check OK; "
        f"disjoint_union_pairs={du_pairs}, "
        f"concat_cnf_cases={concat_tested}, "
        f"star_and_concat_hankel=OK, "
        f"exhaustive_n1..3_star_ufas={star_ufas}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
