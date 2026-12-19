#!/usr/bin/env python3
"""Independent zero-float exact verifier for chakrabarti-1712.01330-memory-rand-eq.

Written from scratch directly from arXiv:1712.01330v2 (blind.tex, concl.tex)
and PROOF.md without reading the author's verify.py.

Pure integer / Fraction arithmetic (zero floating point).
Run with:
    .venv/bin/python -B -W error -u targets/chakrabarti-1712.01330-memory-rand-eq/notes/check-2-verify.py
"""

from collections import defaultdict
from fractions import Fraction
from itertools import permutations
import random
import sys


def count_pm(adj: list[int], m: int) -> int:
    """Exact permanent / perfect matching count of m x m bipartite graph (adj[i] is right bitmask)."""
    dp = [0] * (1 << m)
    dp[0] = 1
    for i in range(m):
        row = adj[i]
        ndp = [0] * (1 << m)
        for mask in range(1 << m):
            cnt = dp[mask]
            if cnt == 0:
                continue
            avail = row & ~mask
            while avail:
                lsb = avail & -avail
                ndp[mask | lsb] += cnt
                avail ^= lsb
        dp = ndp
    return dp[(1 << m) - 1]


def list_pm(adj: list[int], m: int) -> list[tuple[int, ...]]:
    out: list[tuple[int, ...]] = []
    cur = [-1] * m

    def dfs(i: int, used: int) -> None:
        if i == m:
            out.append(tuple(cur))
            return
        avail = adj[i] & ~used
        while avail:
            lsb = avail & -avail
            j = lsb.bit_length() - 1
            cur[i] = j
            dfs(i + 1, used | lsb)
            avail ^= lsb

    dfs(0, 0)
    return out


def check_lemma3() -> None:
    rng = random.Random(20261212)
    edges_checked = 0
    for trial in range(60):
        m = rng.randint(3, 9)
        d = rng.randint(0, (m - 1) // 2)
        # Build random bipartite graph with every left & right vertex having <= d non-neighbors
        full = (1 << m) - 1
        adj = [full] * m
        r_non = [0] * m
        for i in range(m):
            cands = [j for j in range(m) if r_non[j] < d]
            rng.shuffle(cands)
            k_del = rng.randint(0, min(d, len(cands)))
            for j in cands[:k_del]:
                adj[i] ^= 1 << j
                r_non[j] += 1
        # Verify non-neighbor bound on both sides
        for i in range(m):
            assert (full ^ adj[i]).bit_count() <= d
        for j in range(m):
            assert sum(1 for i in range(m) if not ((adj[i] >> j) & 1)) <= d

        pm_total = count_pm(adj, m)
        for i in range(m):
            for j in range(m):
                if not ((adj[i] >> j) & 1):
                    continue
                # Build H - {i, j}
                sub_adj = []
                for ii in range(m):
                    if ii == i:
                        continue
                    row = adj[ii]
                    # remove bit j and shift down bits > j
                    lo = row & ((1 << j) - 1)
                    hi = row >> (j + 1)
                    sub_adj.append(lo | (hi << j))
                m1 = count_pm(sub_adj, m - 1)
                assert m1 * (m - 2 * d) <= pm_total
                if pm_total > 0:
                    assert Fraction(m1, pm_total) <= Fraction(1, m - 2 * d)
                edges_checked += 1

        # Directly verify |S| double count on small m <= 5
        if m <= 5 and pm_total > 0:
            pms = list_pm(adj, m)
            assert len(pms) == pm_total
            pm_set = set(pms)
            for i in range(m):
                for j in range(m):
                    if not ((adj[i] >> j) & 1):
                        continue
                    s_pairs = set()
                    m1_list = [p for p in pms if p[i] == j]
                    for p in m1_list:
                        for u in range(m):
                            if u == i:
                                continue
                            v = p[u]
                            if ((adj[i] >> v) & 1) and ((adj[u] >> j) & 1):
                                q = list(p)
                                q[i] = v
                                q[u] = j
                                qt = tuple(q)
                                assert qt in pm_set and qt[i] != j
                                s_pairs.add((p, qt))
                    assert len(s_pairs) >= (m - 1 - 2 * d) * len(m1_list)
                    assert len(s_pairs) <= pm_total - len(m1_list)

    print(f"CHECK 1 PASS: Lemma 3 verified across 60 graphs ({edges_checked} edges) + exact |S| double-count for m<=5")


def simulate_oracle_all_perms(n: int, tau: int, q_max: int) -> tuple[int, int]:
    """Run threshold-reveal oracle A' on ALL n! permutations with forced tau, verifying
    exact conditional uniformity over M(H_t) and Invariants 1-3 at EVERY reachable history."""
    full_perms = list(permutations(range(n)))
    # Group permutations by transcript (history) at each step t = 0..q_max
    # State tuple: (u_l_mask, u_r_mask, frozenset(N), frozenset(P), tuple(c), b_l_mask, b_r_mask, transcript)
    # Deterministic adaptive strategy: pick smallest (i, j) in U_L x U_R not in N
    def step_state(pi: tuple[int, ...], state: tuple) -> tuple | None:
        ul, ur, n_set, p_set, c_tup, bl, br, trans = state
        # Find first query (i, j) in E(H)
        query = None
        for i in range(n):
            if not ((ul >> i) & 1):
                continue
            for j in range(n):
                if not ((ur >> j) & 1):
                    continue
                if (i, j) not in n_set:
                    query = (i, j)
                    break
            if query is not None:
                break
        if query is None:
            return None
        i, j = query
        c_list = list(c_tup)
        c_list[i] += 1
        c_list[n + j] += 1
        n_new = set(n_set)
        p_new = set(p_set)
        ul_new, ur_new, bl_new, br_new = ul, ur, bl, br
        if pi[i] == j:
            p_new.add((i, j))
            ul_new ^= 1 << i
            ur_new ^= 1 << j
            n_new = {(a, b) for (a, b) in n_new if a != i and b != j}
            if c_list[i] == tau:
                bl_new |= 1 << i
            if c_list[n + j] == tau:
                br_new |= 1 << j
            ev = ("Y", i, j)
        else:
            n_new.add((i, j))
            rev = []
            if c_list[i] == tau:
                bl_new |= 1 << i
                v = pi[i]
                assert (ur_new >> v) & 1
                p_new.add((i, v))
                ul_new ^= 1 << i
                ur_new ^= 1 << v
                n_new = {(a, b) for (a, b) in n_new if a != i and b != v}
                rev.append(("L", i, v))
            if c_list[n + j] == tau and ((ur_new >> j) & 1):
                br_new |= 1 << j
                u = pi.index(j)
                assert (ul_new >> u) & 1
                p_new.add((u, j))
                ul_new ^= 1 << u
                ur_new ^= 1 << j
                n_new = {(a, b) for (a, b) in n_new if a != u and b != j}
                rev.append(("R", u, j))
            ev = ("N", i, j, tuple(rev))
        return (ul_new, ur_new, frozenset(n_new), frozenset(p_new), tuple(c_list), bl_new, br_new, trans + (ev,))

    init_state = ((1 << n) - 1, (1 << n) - 1, frozenset(), frozenset(), tuple([0] * (2 * n)), 0, 0, ())
    cur = {pi: init_state for pi in full_perms}
    hist_checked = 0
    both_triggered = 0
    for t in range(1, q_max + 1):
        buckets: dict[tuple, list[tuple[int, ...]]] = defaultdict(list)
        nxt = {}
        for pi in full_perms:
            st = step_state(pi, cur[pi])
            if st is None:
                st = cur[pi]
            nxt[pi] = st
            buckets[st].append(pi)
        cur = nxt

        # Verify Invariant 1 & Invariant 4 (exact uniformity over M(H_t)) for EVERY reachable history!
        for st, grp in buckets.items():
            ul, ur, n_set, p_set, c_tup, bl, br, trans = st
            if trans and trans[-1][0] == "N" and len(trans[-1][3]) == 2:
                both_triggered += 1
            # Invariant 1: every vertex in U_L U U_R has c <= tau - 1 and <= tau - 1 non-neighbors
            ul_list = [i for i in range(n) if (ul >> i) & 1]
            ur_list = [j for j in range(n) if (ur >> j) & 1]
            assert len(ul_list) == len(ur_list)
            for i in ul_list:
                assert c_tup[i] <= tau - 1
                assert sum(1 for j in ur_list if (i, j) in n_set) <= tau - 1
            for j in ur_list:
                assert c_tup[n + j] <= tau - 1
                assert sum(1 for i in ul_list if (i, j) in n_set) <= tau - 1
            # Invariant 2: |B_L| * tau <= t and |B_R| * tau <= t
            assert bl.bit_count() * tau <= t
            assert br.bit_count() * tau <= t
            # Invariant 4: realized restrictions equal EXACT set M(H_t) with count 1 each!
            m_cur = len(ul_list)
            r_pos = {j: idx for idx, j in enumerate(ur_list)}
            adj_t = []
            for i in ul_list:
                mask = 0
                for j in ur_list:
                    if (i, j) not in n_set:
                        mask |= 1 << r_pos[j]
                adj_t.append(mask)
            expected_pms = set(list_pm(adj_t, m_cur))
            got_pms = [tuple(r_pos[pi[i]] for i in ul_list) for pi in grp]
            assert len(got_pms) == len(set(got_pms)) == len(expected_pms)
            assert set(got_pms) == expected_pms
            hist_checked += 1
    return hist_checked, both_triggered


def check_step5_and_invariants() -> None:
    # Exact uniformity over ALL 6! = 720 permutations with forced tau = 2, q_max = 4
    # (exercises Y, N with 0 triggers, N with 1 trigger, AND N with 2 simultaneous triggers!)
    hc, bt = simulate_oracle_all_perms(n=6, tau=2, q_max=4)
    assert hc > 0 and bt > 0

    # Arithmetic checks for n = 1..500
    for n in range(1, 501):
        tau = (n + 7) // 8
        d = n // 8
        assert tau * 8 >= n and d * 8 <= n and tau - 1 <= d
        q_val = (n * n) // 64
        assert q_val + 1 > Fraction(n * n, 64)
        if n >= 9:
            assert Fraction(2, 3) / 4 + Fraction(4, n) < Fraction(2, 3)
        if n >= 11:
            assert Fraction(1, 2) / 4 + Fraction(4, n) < Fraction(1, 2)
        if n >= 16:
            assert Fraction(1, 4) + Fraction(4, n) <= Fraction(1, 2)
            # Las Vegas: E[Q] < n^2/128 => Pr[Q > floor(n^2/64)] < 1/2
            assert Fraction(n * n, 128) / (q_val + 1) < Fraction(1, 2)
            # Bounded error 2/3: E[Q] < n^2/384 => Pr[Q > floor(n^2/64)] < 1/6
            assert Fraction(n * n, 384) / (q_val + 1) < Fraction(1, 6)
            assert Fraction(2, 3) - Fraction(1, 6) == Fraction(1, 2)
    assert Fraction(16, 3) / Fraction(2, 3) == 8
    assert Fraction(16, 3) / Fraction(1, 2) == Fraction(32, 3)
    assert 64 * 6 == 384

    print(
        f"CHECK 2 PASS: Exact conditional uniformity verified over ALL 6!=720 perms "
        f"({hc} reachable histories, {bt} double-trigger histories); Steps 1-5 exact for n=1..500"
    )


def main() -> int:
    check_lemma3()
    check_step5_and_invariants()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
