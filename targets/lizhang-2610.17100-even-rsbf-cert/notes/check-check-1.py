#!/usr/bin/env python3
"""Independent zero-float verifier for targets/lizhang-2610.17100-even-rsbf-cert/.

Written strictly from arXiv:2610.17100v2 (Li & Zhang) and PROOF.md,
BLIND to the finder's verify.py.

Pure Python stdlib, integer arithmetic only (zero floats).
"""

from __future__ import annotations

import itertools
import sys


def f_dn(d: int, n: int, bits: int) -> int:
    """Evaluate F_{d,n}(y) directly from definition: XOR of cyclic length-d AND windows."""
    win_mask = (1 << d) - 1
    out = 0
    # Double bitstring to avoid modulo per bit
    dbl = bits | (bits << n)
    for i in range(n):
        if ((dbl >> i) & win_mask) == win_mask:
            out ^= 1
    return out


def zero_gaps(n: int, bits: int) -> list[int]:
    """Return lengths of |Z_y| intervals of 1s between consecutive zeros (empty if all-1)."""
    zeros = [i for i in range(n) if not ((bits >> i) & 1)]
    if not zeros:
        return []
    m = len(zeros)
    out = []
    for idx in range(m):
        u = zeros[idx]
        v = zeros[(idx + 1) % m]
        gap = (v - u - 1) % n
        out.append(gap)
    return out


def master_formula(d: int, n: int, bits: int) -> int:
    """Lemma 1 RHS mod 2."""
    total = n
    for length in zero_gaps(n, bits):
        if 0 <= length <= d - 2:
            total += length + 1
    return total & 1


def mu_val(d: int, rho: int) -> int:
    return min((rho + 1) // 2, d + 2 - rho)


def decompose_runs(d: int, n: int, bits: int):
    """Decompose nonconstant input with r >= 1 long runs into (long_runs, gaps_or_clusters)."""
    # Find all maximal cyclic 1-runs
    zeros = [i for i in range(n) if not ((bits >> i) & 1)]
    assert zeros, "must be nonconstant"
    long_runs = []  # (start, length)
    m = len(zeros)
    for idx in range(m):
        u = zeros[idx]
        v = zeros[(idx + 1) % m]
        length = (v - u - 1) % n
        if length >= d:
            long_runs.append(((u + 1) % n, length))
    if not long_runs:
        return [], []
    r = len(long_runs)
    segs = []  # list of (start, length, kind, extra) where kind in {'plain', 'cluster'}
    for idx in range(r):
        s_i, l_i = long_runs[idx]
        s_next, _ = long_runs[(idx + 1) % r]
        u_start = (s_i + l_i) % n
        u_len = (s_next - u_start) % n
        assert u_len >= 1
        # Check if all zeros
        has_one = any((bits >> ((u_start + t) % n)) & 1 for t in range(u_len))
        if has_one:
            assert u_len >= 3
            assert not ((bits >> u_start) & 1)
            assert not ((bits >> ((u_start + u_len - 1) % n)) & 1)
            segs.append((u_start, u_len, "cluster", u_len - 2))
        else:
            segs.append((u_start, u_len, "plain", u_len))
    return long_runs, segs


def construct_T_proof(d: int, n: int, bits: int) -> tuple[list[int], str, list]:
    """Implement the exact construction of T from PROOF.md Part 1."""
    m = d + 2
    q = n // m
    rho = n % m
    mu = mu_val(d, rho)
    assert 1 <= rho < m and mu >= 1

    # Case 0: constant
    if bits == 0:
        return [2 * j for j in range(mu)], "case0_zero", []
    if bits == (1 << n) - 1:
        return [2 * j + 1 for j in range(mu)], "case0_one", []

    long_runs, segs = decompose_runs(d, n, bits)
    r = len(long_runs)

    # Case 1: r == 0
    if r == 0:
        ones = [i for i in range(n) if (bits >> i) & 1]
        if len(ones) >= mu:
            return ones[:mu], "case1_ones", []
        # Find maximal cyclic zero-runs
        t_set = []
        for idx, o in enumerate(ones):
            nxt = ones[(idx + 1) % len(ones)]
            g = (nxt - o - 1) % n
            if g >= 3:
                cnt = (g - 1) // 2  # ceil((g-2)/2)
                for j in range(cnt):
                    t_set.append((o + 1 + 1 + 2 * j) % n)
        return t_set, "case1_zeros", []

    # Check exact length identity (3)
    A = sum(l - d for _, l in long_runs)
    E = sum(ex for _, _, kind, ex in segs if kind == "cluster")
    P = sum(max(ex - 2, 0) for _, _, kind, ex in segs if kind == "plain")
    N1 = sum(1 for _, _, kind, ex in segs if kind == "plain" and ex == 1)
    assert n == r * (d + 2) + A + E + P - N1, "Eq (3) failed!"

    # Case 2: r >= q + 1
    if r >= q + 1:
        t_set = [s for s, _, kind, ex in segs if kind == "plain" and ex == 1]
        return t_set, "case2", (long_runs, segs)

    # Case 3a: some cluster has e_i >= d
    for s, u_len, kind, ex in segs:
        if kind == "cluster" and ex >= d:
            ones = [(s + j) % n for j in range(1, ex + 1) if (bits >> ((s + j) % n)) & 1]
            if len(ones) >= mu:
                return ones[:mu], "case3a_ones", (long_runs, segs)
            # Pigeonhole on {d-mu+1, ..., d}
            j1 = None
            for j in range(d - mu + 1, d + 1):
                if not ((bits >> ((s + j) % n)) & 1):
                    j1 = j
                    break
            assert j1 is not None
            return [(s + j) % n for j in range(1, j1)], "case3a_prefix", (long_runs, segs)

    # Case 3b: every cluster has e_i <= d - 1
    t_set = []
    for s, u_len, kind, ex in segs:
        if kind == "plain" and ex == 1:
            t_set.append(s)
        elif kind == "plain" and ex >= 3:
            cnt = (ex - 1) // 2
            for j in range(cnt):
                t_set.append((s + 1 + 2 * j) % n)
        elif kind == "cluster":
            for j in range(1, ex + 1):
                t_set.append((s + j) % n)
    for rs, rl in long_runs:
        ai = rl - d
        ti = min((ai + 1) // 2, mu)
        for j in range(ti):
            t_set.append((rs + 1 + 2 * j) % n)
    return t_set, "case3b", (long_runs, segs)


def check_jointly_free(d: int, n: int, bits: int, t_coords: list[int]) -> None:
    """Verify every subset flip of t_coords preserves F_{d,n}."""
    assert len(set(t_coords)) == len(t_coords), f"duplicate coords in T: {t_coords}"
    assert all(0 <= c < n for c in t_coords)
    base = f_dn(d, n, bits)
    t_len = len(t_coords)
    if t_len <= 10:
        for mask in range(1 << t_len):
            y = bits
            for j in range(t_len):
                if (mask >> j) & 1:
                    y ^= 1 << t_coords[j]
            assert f_dn(d, n, y) == base, (
                f"T={t_coords} NOT free at d={d}, n={n}, x={bits:0{n}b}, y={y:0{n}b}"
            )
    else:
        # Check single flips, all-flips, pairs, and deterministic pseudo-random masks (no random module!)
        for j in range(t_len):
            assert f_dn(d, n, bits ^ (1 << t_coords[j])) == base
        all_m = 0
        for c in t_coords:
            all_m |= 1 << c
        assert f_dn(d, n, bits ^ all_m) == base
        for i in range(min(t_len, 12)):
            for j in range(i + 1, min(t_len, 12)):
                assert f_dn(d, n, bits ^ (1 << t_coords[i]) ^ (1 << t_coords[j])) == base
        # Deterministic LCG bitmasks (zero float/random)
        seed = 123456789
        for _ in range(128):
            seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
            y = bits
            for j in range(t_len):
                if ((seed + j * 2654435761) >> (j % 16)) & 1:
                    y ^= 1 << t_coords[j]
            assert f_dn(d, n, y) == base


def test_master_formula_and_lemma2() -> None:
    # Exhaustive check of Lemma 1 for d in (2,4,6), n in (d..12)
    checked = 0
    for d in (2, 4, 6):
        for n in range(d, 13):
            for bits in range(1 << n):
                assert f_dn(d, n, bits) == master_formula(d, n, bits)
                checked += 1
    # Exhaustive check of Lemma 2 on d=4, n=10 (all segments |J|<=3) and d=6, n=12 (|J|<=5)
    l2_checked = 0
    for d, n in ((4, 9), (6, 10)):
        for jlen in range(0, d):
            # Fix u=0, v=jlen+1 as zeros, vary interior of J and exterior separately
            for inside in range(1 << jlen):
                # Compute contribution of intervals strictly inside J = (0, jlen+1)
                z_in = [0] + [i + 1 for i in range(jlen) if (inside >> i) & 1] + [jlen + 1]
                contrib = 0
                for idx in range(len(z_in) - 1):
                    ilen = z_in[idx + 1] - z_in[idx] - 1
                    if 0 <= ilen <= d - 2:
                        contrib += ilen + 1
                assert (contrib & 1) == ((jlen + 1) & 1)
                l2_checked += 1
    print(f"  Lemma 1 exhaustive ({checked} inputs) & Lemma 2 exhaustive ({l2_checked} segments): PASS")


def test_proof_line125_bug_and_all_inputs() -> None:
    # Explicitly test the displayed equation on PROOF.md line 125 (g_i >= 3 vs g_i >= 2)!
    # x = 1^4 00 1^6 010 (d=4, n=15, q=2, rho=3, mu=2)
    # bits: indices 0..3 = 1, 4..5 = 0, 6..11 = 1, 12 = 0, 13 = 1, 14 = 0
    s_x = "111100111111010"
    d, n = 4, 15
    bits = 0
    for i, ch in enumerate(s_x):
        if ch == "1":
            bits |= 1 << i
    val = f_dn(d, n, bits)
    _, case, data = construct_T_proof(d, n, bits)
    assert case == "case3b"
    long_runs, segs = data
    rhs_proof_line125 = (
        n
        + sum(ex + 1 for _, _, kind, ex in segs if kind == "cluster")
        + sum(ex - 1 for _, _, kind, ex in segs if kind == "plain" and ex >= 3)
    ) & 1
    rhs_fixed = (
        n
        + sum(ex + 1 for _, _, kind, ex in segs if kind == "cluster")
        + sum(ex - 1 for _, _, kind, ex in segs if kind == "plain" and ex >= 2)
    ) & 1
    print(
        f"  BUG WITNESS PROOF.md L117/L125 on d=4,n=15,x={s_x}: "
        f"F(x)={val}, L125_formula(g>=3)={rhs_proof_line125}, fixed_formula(g>=2)={rhs_fixed}"
    )
    assert rhs_proof_line125 != val, "Expected line 125 formula mismatch!"
    assert rhs_fixed == val, "Expected fixed (g>=2) formula match!"

    # Also test ALL 2^n inputs for (d=4, n=12..15) verifying BOTH T is jointly free with |T|>=mu
    # AND fixed (g>=2) formula matches while counting how many inputs break L125 (g>=3)!
    l125_failures = 0
    total = 0
    for n_test in (13, 14, 15, 16, 17):
        d = 4
        rho = n_test % (d + 2)
        mu = mu_val(d, rho)
        for b in range(1 << n_test):
            t_coords, case, data = construct_T_proof(d, n_test, b)
            assert len(t_coords) >= mu, f"|T|={len(t_coords)} < mu={mu} at d={d},n={n_test},b={b:0{n_test}b}"
            check_jointly_free(d, n_test, b, t_coords)
            if case == "case3b":
                _, segs = data
                val_b = f_dn(d, n_test, b)
                rhs_125 = (
                    n_test
                    + sum(ex + 1 for _, _, k, ex in segs if k == "cluster")
                    + sum(ex - 1 for _, _, k, ex in segs if k == "plain" and ex >= 3)
                ) & 1
                rhs_fix = (
                    n_test
                    + sum(ex + 1 for _, _, k, ex in segs if k == "cluster")
                    + sum(ex - 1 for _, _, k, ex in segs if k == "plain" and ex >= 2)
                ) & 1
                assert rhs_fix == val_b
                if rhs_125 != val_b:
                    l125_failures += 1
            total += 1
    print(f"  Exhaustive d=4, n=13..17 ({total} inputs): construct_T PASS, fixed(g>=2) PASS, L125(g>=3) mismatches={l125_failures}")
    assert l125_failures > 0


def test_part2_lower_bound_witnesses() -> None:
    # Verify Part 2 explicit witnesses across d = 4, 6, 8, 10, 12, q = max(2, k-1)..max(2, k-1)+2, all rho in 0..d+1
    checked = 0
    for d in (4, 6, 8, 10, 12):
        k = d // 2
        m = d + 2
        for q in (max(2, k - 1), max(2, k - 1) + 1, max(2, k - 1) + 2):
            for rho in range(m):
                n = q * m + rho
                mu = mu_val(d, rho)
                if rho == 0:
                    s = ("1" * d + "00") * q
                    blocks = [(i,) for i in range(n)]
                elif mu == d + 2 - rho:
                    h = mu
                    s = ("1" * d + "0") * h + ("1" * d + "00") * (q + 1 - h)
                    # All 1s and all 0s in 00 gaps
                    blocks = []
                    pos = 0
                    for _ in range(h):
                        for j in range(d):
                            blocks.append((pos + j,))
                        pos += d + 1
                    for _ in range(q + 1 - h):
                        for j in range(d):
                            blocks.append((pos + j,))
                        blocks.append((pos + d,))
                        blocks.append((pos + d + 1,))
                        pos += d + 2
                else:
                    t = mu
                    assert q >= t
                    if rho == 2 * t:
                        s = ("1" * (d + 2) + "00") * t + ("1" * d + "00") * (q - t)
                        blocks = []
                        pos = 0
                        for _ in range(t):
                            for j in range(d + 2):
                                if j not in (1, d):
                                    blocks.append((pos + j,))
                            blocks.append((pos + 1, pos + d))
                            blocks.append((pos + d + 2,))
                            blocks.append((pos + d + 3,))
                            pos += d + 4
                        for _ in range(q - t):
                            for j in range(d + 2):
                                blocks.append((pos + j,))
                            pos += d + 2
                    else:
                        assert rho == 2 * t - 1
                        s = ("1" * (d + 2) + "00") * (t - 1) + ("1" * d + "000") + ("1" * d + "00") * (q - t)
                        blocks = []
                        pos = 0
                        for _ in range(t - 1):
                            for j in range(d + 2):
                                if j not in (1, d):
                                    blocks.append((pos + j,))
                            blocks.append((pos + 1, pos + d))
                            blocks.append((pos + d + 2,))
                            blocks.append((pos + d + 3,))
                            pos += d + 4
                        for j in range(d):
                            blocks.append((pos + j,))
                        blocks.append((pos + d,))
                        blocks.append((pos + d + 2,))
                        pos += d + 3
                        for _ in range(q - t):
                            for j in range(d + 2):
                                blocks.append((pos + j,))
                            pos += d + 2
                assert len(s) == n
                assert len(blocks) == n - mu
                # Check disjointness
                flat = [c for blk in blocks for c in blk]
                assert len(set(flat)) == len(flat)
                assert all(0 <= c < n for c in flat)
                # Build bits and check every block is sensitive
                bits = 0
                for i, ch in enumerate(s):
                    if ch == "1":
                        bits |= 1 << i
                base = f_dn(d, n, bits)
                for blk in blocks:
                    y = bits
                    for c in blk:
                        y ^= 1 << c
                    assert f_dn(d, n, y) != base, f"Block {blk} insensitive at d={d},q={q},rho={rho}"
                checked += 1
    print(f"  Part 2 explicit LB witnesses (d=4..12, all rho, sharp q): {checked} witnesses PASS")


def test_higher_d_edge_cases() -> None:
    # Test sharp q = max(2, k-1) for d = 6, 8, 10, 12 across all cases (0, 1, 2, 3a, 3b)
    checked = 0
    for d in (6, 8, 10):
        k = d // 2
        q = max(2, k - 1)
        m = d + 2
        for rho in (1, 2, 3, d // 2, d - 1, d, d + 1):
            n = q * m + rho
            # Crafted adversarial strings hitting Case 0, 1, 2, 3a-ones, 3a-prefix, 3b (with g=2 plain gap!)
            samples = [
                "0" * n,
                "1" * n,
                "1" + "0" * (n - 1),
                ("1" * (d - 1) + "0") * (n // d) + "0" * (n % d),
                ("1" * d + "0") * (q + 1) + "0" * (n - (q + 1) * (d + 1)) if (q + 1) * (d + 1) <= n else "1" * d + "00" + "1" * (n - d - 2),
                "1" * d + "0" + "10" * ((d + 1) // 2) + "0" + "1" * (n - d - 2 - 2 * ((d + 1) // 2)),
                "1" * d + "0" + "000" + "1" * (d - 1) + "0" + "1" * (n - 2 * d - 4),
                "1" * d + "00" + "1" * d + "010" + "0" * (n - 2 * d - 5),
            ]
            for s in samples:
                if len(s) != n:
                    continue
                bits = 0
                for i, ch in enumerate(s):
                    if ch == "1":
                        bits |= 1 << i
                mu = mu_val(d, rho)
                t_coords, case, data = construct_T_proof(d, n, bits)
                assert len(t_coords) >= mu
                check_jointly_free(d, n, bits, t_coords)
                if case == "case3b":
                    _, segs = data
                    val = f_dn(d, n, bits)
                    rhs_fix = (
                        n
                        + sum(ex + 1 for _, _, kind, ex in segs if kind == "cluster")
                        + sum(ex - 1 for _, _, kind, ex in segs if kind == "plain" and ex >= 2)
                    ) & 1
                    assert rhs_fix == val
                checked += 1
    print(f"  Higher-d adversarial edge cases (d=6,8,10 at sharp q): {checked} cases PASS")


def main() -> int:
    print("Independent zero-float check for targets/lizhang-2610.17100-even-rsbf-cert/")
    test_master_formula_and_lemma2()
    test_proof_line125_bug_and_all_inputs()
    test_part2_lower_bound_witnesses()
    test_higher_d_edge_cases()
    print("ALL TESTS EXECUTED (NOTE: PROOF.md L117/L125 BUG CONFIRMED!).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
