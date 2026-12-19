#!/usr/bin/env python3
"""Independent zero-float exact verifier for lockhart-1605.03564-subgraphdc-npc.

Written from scratch directly from arXiv:1605.03564v1 (main.tex App. A)
and PROOF.md without reading the author's verify.py.

Pure Python stdlib (zero floating point, exact int/Fraction).
Run with:
    .venv/bin/python -B -W error -u targets/lockhart-1605.03564-subgraphdc-npc/notes/check-2-verify.py
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import random
import sys


# Sparse singleton matrix: dict[(row, col), int] + support (frozenset({r1,r2}), frozenset({c1,c2}))
def outer_diff(r1: int, r2: int, c1: int, c2: int, sign: int = 1) -> tuple[dict[tuple[int, int], int], tuple[frozenset[int], frozenset[int]]]:
    assert r1 != r2 and c1 != c2
    mat = {
        (r1, c1): sign,
        (r1, c2): -sign,
        (r2, c1): -sign,
        (r2, c2): sign,
    }
    return mat, (frozenset((r1, r2)), frozenset((c1, c2)))


def make_bundle(u_list: list[int], p_list: list[int], q_list: list[int], sign: int = 1) -> list[tuple[dict[tuple[int, int], int], tuple[frozenset[int], frozenset[int]]]]:
    k = len(u_list)
    assert k >= 2 and len(p_list) == k and len(q_list) == k
    assert 0 not in u_list and 0 not in p_list and 0 not in q_list
    assert len(set(p_list)) == k and len(set(q_list)) == k
    assert not (set(p_list) & set(u_list)) and not (set(q_list) & set(u_list))
    mats = []
    for a in range(k):
        ua, pa, qa = u_list[a], p_list[a], q_list[a]
        mats.append(outer_diff(ua, pa, ua, qa, sign))  # A_a
        mats.append(outer_diff(pa, 0, ua, qa, sign))   # B_a
        mats.append(outer_diff(ua, pa, qa, 0, sign))   # C_a
    for a in range(1, k):
        mats.append(outer_diff(p_list[0], p_list[a], q_list[a - 1], q_list[a], sign))  # E_a
        mats.append(outer_diff(p_list[a], 0, q_list[a - 1], 0, sign))                  # F_a
    mats.append(outer_diff(p_list[0], 0, q_list[k - 1], 0, sign))                      # G
    assert len(mats) == 5 * k - 1
    supports = [sp for _, sp in mats]
    assert len(set(supports)) == 5 * k - 1, "Duplicate 2x2 support inside bundle!"
    return mats


def check_lemma1() -> None:
    # Exhaustive check over ALL 2^{5k-1} binary subsets for k=2 (512) and k=3 (16384), both signs, incl. repeated u_a!
    for u_list, sign in [([1, 2], 1), ([1, 1], -1), ([1, 2, 3], 1), ([1, 1, 2], -1)]:
        k = len(u_list)
        mx_u = max(u_list)
        p_list = [mx_u + 1 + i for i in range(k)]
        q_list = [mx_u + 1 + i for i in range(k)]
        p_set, q_set = set(p_list), set(q_list)
        bundle = make_bundle(u_list, p_list, q_list, sign=sign)
        num_m = len(bundle)
        # Precompute private-cell contributions as sparse tuples for speed
        priv_cells = sorted({cell for mat, _ in bundle for cell in mat if cell[0] in p_set or cell[1] in q_set})
        priv_idx = {c: idx for idx, c in enumerate(priv_cells)}
        n_priv = len(priv_cells)
        m_priv = [[0] * n_priv for _ in range(num_m)]
        for mi, (mat, _) in enumerate(bundle):
            for cell, v in mat.items():
                if cell in priv_idx:
                    m_priv[mi][priv_idx[cell]] = v

        # Recursive search for ALL subsets vanishing on all private cells (fast bit/array prune not needed for 2^14!)
        cur = [0] * n_priv
        vanishing_masks = []
        for mask in range(1 << num_m):
            if mask == 0:
                vanishing_masks.append(0)
                continue
            # Incremental? Simple direct check (16384 * 14 * ~2 fast enough? Just sum nonzero cols per cell!)
            ok = True
            for ci in range(n_priv):
                s = 0
                mm = mask
                while mm:
                    lsb = mm & -mm
                    s += m_priv[lsb.bit_length() - 1][ci]
                    mm ^= lsb
                if s != 0:
                    ok = False
                    break
            if ok:
                vanishing_masks.append(mask)
        assert vanishing_masks == [0, (1 << num_m) - 1], f"Unexpected vanishing subsets: {vanishing_masks}"

        # Check exact base-grid sum identity
        total: dict[tuple[int, int], int] = defaultdict(int)
        for mat, _ in bundle:
            for cell, v in mat.items():
                total[cell] += v
        expected: dict[tuple[int, int], int] = defaultdict(int)
        for ua in u_list:
            m_u, _ = outer_diff(ua, 0, ua, 0, sign)
            for cell, v in m_u.items():
                expected[cell] += v
        assert {c: v for c, v in total.items() if v != 0} == {c: v for c, v in expected.items() if v != 0}

    # Check k=4..8 support distinctness & base sum identity
    for k in range(4, 9):
        u_list = list(range(1, k + 1))
        p_list = [k + 1 + i for i in range(k)]
        q_list = [k + 1 + i for i in range(k)]
        bundle = make_bundle(u_list, p_list, q_list, sign=1)
        total = defaultdict(int)
        for mat, _ in bundle:
            for cell, v in mat.items():
                total[cell] += v
        expected = defaultdict(int)
        for ua in u_list:
            m_u, _ = outer_diff(ua, 0, ua, 0, 1)
            for cell, v in m_u.items():
                expected[cell] += v
        assert {c: v for c, v in total.items() if v != 0} == {c: v for c, v in expected.items() if v != 0}

    print("CHECK 1 PASS: Lemma 1 exhaustive on all 2^9/2^14 subsets (k=2,3, both signs, repeated u_a) + base-grid identity for k=2..8")


def x3c_bruteforce(q: int, triples: list[tuple[int, int, int]]) -> list[int] | None:
    target = (1 << (3 * q)) - 1
    t_masks = [((1 << (a - 1)) | (1 << (b - 1)) | (1 << (c - 1))) for a, b, c in triples]
    for comb in combinations(range(len(triples)), q):
        u = 0
        for idx in comb:
            u |= t_masks[idx]
        if u == target:
            return list(comb)
    return None


def is_psd_exact(mat: dict[tuple[int, int], int], verts: list[tuple[int, int]]) -> bool:
    """Exact symmetric rational PSD test via Schur complement (zero floats)."""
    n = len(verts)
    if n == 0:
        return True
    idx = {v: i for i, v in enumerate(verts)}
    a = [[Fraction(0)] * n for _ in range(n)]
    for (r, c), v in mat.items():
        if v != 0:
            a[idx[r]][idx[c]] = Fraction(v)
    active = list(range(n))
    while active:
        # Check diagonal entries
        for i in active:
            if a[i][i] < 0:
                return False
        # Handle zero diagonal entries
        zero_piv = [i for i in active if a[i][i] == 0]
        if zero_piv:
            for i in zero_piv:
                for j in active:
                    if a[i][j] != 0:
                        return False  # 2x2 minor -a_ij^2 < 0
            active = [i for i in active if a[i][i] != 0]
            continue
        p = active[0]
        piv = a[p][p]
        rest = active[1:]
        for i in rest:
            f = a[i][p] / piv
            for j in rest:
                a[i][j] -= f * a[p][j]
        active = rest
    return True


def check_x3c_reduction(q: int, triples: list[tuple[int, int, int]]) -> None:
    t = len(triples)
    # Build grid indices: 0, 1..3q (U), then P_j/Q_j (size 3 each), then P_0/Q_0 (size 3q)
    nxt = 3 * q + 1
    bundles = []
    for j, (u1, u2, u3) in enumerate(triples):
        pj = [nxt, nxt + 1, nxt + 2]
        qj = [nxt, nxt + 1, nxt + 2]
        nxt += 3
        bundles.append((make_bundle([u1, u2, u3], pj, qj, sign=1), set(pj), set(qj)))
    p0 = [nxt + i for i in range(3 * q)]
    q0 = [nxt + i for i in range(3 * q)]
    nxt += 3 * q
    assert nxt == 6 * q + 3 * t + 1
    bundles.append((make_bundle(list(range(1, 3 * q + 1)), p0, q0, sign=-1), set(p0), set(q0)))

    # Verify global distinctness of 2x2 supports (no duplicates, no criss-crosses)
    all_mats = [m for b, _, _ in bundles for m in b]
    assert len(all_mats) == 14 * t + 15 * q - 1
    all_sups = [sp for _, sp in all_mats]
    assert len(set(all_sups)) == len(all_mats)

    # Check exact X3C truth against all nonempty bundle subsets (justified by Lemma 1(2))
    bf_sol = x3c_bruteforce(q, triples)
    found_witness = None
    for mask in range(1, 1 << (t + 1)):
        chosen_mats = []
        for bi in range(t + 1):
            if (mask >> bi) & 1:
                chosen_mats.extend(bundles[bi][0])
        # Compute sum of A_e
        csum: dict[tuple[int, int], int] = defaultdict(int)
        for mat, _ in chosen_mats:
            for cell, v in mat.items():
                csum[cell] += v
        is_zero = all(v == 0 for v in csum.values())
        if is_zero:
            found_witness = (mask, chosen_mats)
            break

    assert (found_witness is not None) == (bf_sol is not None)

    # Verify L_R^{Gamma_A} row-sum identity & exact PSD criterion!
    def build_l_pt(mats: list) -> tuple[dict[tuple[tuple[int, int], tuple[int, int]], int], list[tuple[int, int]], dict[tuple[int, int], int]]:
        lpt: dict[tuple[tuple[int, int], tuple[int, int]], int] = defaultdict(int)
        rsum: dict[tuple[int, int], int] = defaultdict(int)
        vset: set[tuple[int, int]] = set()
        for mat, _ in mats:
            pos = [cell for cell, v in mat.items() if v == 1]
            neg = [cell for cell, v in mat.items() if v == -1]
            assert len(pos) == 2 and len(neg) == 2
            (r1, c1), (r2, c2) = pos
            # Partial transpose on A of 2|psi_e><psi_e|: diag +1 at (r1,c1),(r2,c2); offdiag -1 at (r2,c1)-(r1,c2)
            lpt[((r1, c1), (r1, c1))] += 1
            lpt[((r2, c2), (r2, c2))] += 1
            lpt[((r2, c1), (r1, c2))] -= 1
            lpt[((r1, c2), (r2, c1))] -= 1
            vset |= {(r1, c1), (r2, c2), (r2, c1), (r1, c2)}
        for (u, v), val in lpt.items():
            rsum[u] += val
        return lpt, sorted(vset), rsum

    if found_witness is not None:
        _, w_mats = found_witness
        lpt, verts, rsum = build_l_pt(w_mats)
        assert all(v == 0 for v in rsum.values())
        # Gershgorin diagonal dominance check
        for u in verts:
            diag = lpt[(u, u)]
            off = sum(abs(val) for (a, b), val in lpt.items() if a == u and b != u)
            assert diag >= off
        # Exact Schur-complement PSD check (only when small enough)
        if len(verts) <= 45:
            assert is_psd_exact(lpt, verts)
    else:
        # Check a sample nonempty subset (all triples + master) fails row-sum == 0 and fails PSD!
        lpt, verts, rsum = build_l_pt(all_mats)
        assert any(v != 0 for v in rsum.values())
        # Rayleigh quotient <1| L_R^{Gamma_A} |1> == sum of all entries == sum(rsum) — wait:
        # <1|L^Gamma_A|1> = 0, so test small perturbation v = 1 + eps * e_u! Actually verify <1|rsum|1>=0
        # and verify for a specific u with rsum[u] != 0 that (1 + s*e_u) gives < 0 for s = -sgn(rsum[u]) / (deg+1)!
        u_bad = next(u for u, v in rsum.items() if v != 0)
        # v^T L^Gamma_A v = 2 * s * rsum[u_bad] + s^2 * lpt[(u_bad, u_bad)]
        ru = rsum[u_bad]
        du = lpt[(u_bad, u_bad)]
        s = Fraction(-ru, du + 1)
        rq = 2 * s * ru + s * s * du
        assert rq < 0


def main() -> int:
    check_lemma1()
    rng = random.Random(20261212)
    yes_cnt = 0
    no_cnt = 0
    # Crafted instances + random X3C instances for q=1, 2
    crafted = [
        (1, [(1, 2, 3)]),
        (2, [(1, 2, 3), (4, 5, 6), (1, 3, 5), (2, 4, 6)]),
        (2, [(1, 2, 3), (1, 2, 4), (3, 5, 6), (4, 5, 6)]),  # NO (near miss!)
        (2, [(1, 2, 3), (2, 3, 4), (3, 4, 5), (4, 5, 6)]),  # NO
        (2, [(1, 2, 3), (4, 5, 6), (1, 2, 4), (3, 5, 6)]),  # YES (2 covers?)
    ]
    for q, triples in crafted:
        check_x3c_reduction(q, triples)
        if x3c_bruteforce(q, triples) is not None:
            yes_cnt += 1
        else:
            no_cnt += 1

    for _ in range(20):
        q = rng.choice((1, 2))
        all_3 = list(combinations(range(1, 3 * q + 1), 3))
        t = rng.randint(1, min(len(all_3), 5))
        triples = rng.sample(all_3, t)
        check_x3c_reduction(q, triples)
        if x3c_bruteforce(q, triples) is not None:
            yes_cnt += 1
        else:
            no_cnt += 1

    # One q=3 instance (YES with 4 triples, exact size m=n=28, |S|=100)
    t_q3 = [(1, 2, 3), (4, 5, 6), (7, 8, 9), (1, 4, 7)]
    check_x3c_reduction(3, t_q3)
    yes_cnt += 1

    print(
        f"CHECK 2 PASS: Full X3C reduction verified on {yes_cnt + no_cnt} instances "
        f"(yes={yes_cnt}, no={no_cnt}, zero dup/criss-cross supports, exact L^{{Gamma_A}} row sums, "
        f"Gershgorin + Schur PSD, negative Rayleigh quotient on NO)"
    )
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
