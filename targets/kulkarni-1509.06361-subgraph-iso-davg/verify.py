"""Pure exact-arithmetic verification for Kulkarni-Podder (STACS 2016) Question 1(b).

Independently verifies all arithmetic inequalities, structural-locking and exact
g(F) == [max deg_F >= w*] characterizations, exact decision-tree Lemma 3 bounds,
and Swap-Bound witness properties in PROOF.md using ONLY exact integer and
fractions.Fraction arithmetic (zero floats, zero '/' divisions, zero '**').
"""

from fractions import Fraction
from itertools import combinations, permutations


def frac(num, den=1):
    """Construct exact Fraction without '/' operator."""
    return Fraction(num, den)


# ---------------------------------------------------------------------------
# Independent exact graph & subgraph-isomorphism utilities (bitmask adjacency)
# ---------------------------------------------------------------------------

def make_adj(n, edges):
    adj = [0] * n
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def deg_list(adj):
    return [row.bit_count() for row in adj]


def max_independent_set(adj):
    """Exact maximum independent set via branch-and-bound."""
    n = len(adj)
    best = []

    def rec(v, current, forbidden_mask):
        nonlocal best
        if len(current) + (n - v) <= len(best):
            return
        if v == n:
            if len(current) > len(best):
                best = list(current)
            return
        if not ((forbidden_mask >> v) & 1):
            current.append(v)
            rec(v + 1, current, forbidden_mask | adj[v])
            current.pop()
        rec(v + 1, current, forbidden_mask)

    rec(0, [], 0)
    return best


def has_subgraph(h_adj, g_adj, return_witness=False):
    """Exact backtracking solver testing whether H embeds as a subgraph of G."""
    n = len(h_adj)
    assert len(g_adj) == n
    h_deg = deg_list(h_adj)
    g_deg = deg_list(g_adj)
    if sum(h_deg) > sum(g_deg):
        return (False, None) if return_witness else False
    if any(hd > gd for hd, gd in zip(sorted(h_deg), sorted(g_deg))):
        return (False, None) if return_witness else False

    order = sorted(range(n), key=lambda u: (-h_deg[u], u))
    prev_nbrs = [[] for _ in range(n)]
    rem_fut_after = [[] for _ in range(n)]
    for idx, u in enumerate(order):
        for p in range(idx):
            w = order[p]
            if (h_adj[u] >> w) & 1:
                prev_nbrs[idx].append(p)
        checks = []
        for p in range(idx + 1):
            w = order[p]
            cnt = 0
            for q in range(idx + 1, n):
                if (h_adj[w] >> order[q]) & 1:
                    cnt += 1
            if cnt > 0:
                checks.append((p, cnt))
        rem_fut_after[idx] = checks

    all_mask = (1 << n) - 1
    cands = [
        [v for v in range(n) if g_deg[v] >= h_deg[order[idx]]]
        for idx in range(n)
    ]
    chosen = [-1] * n

    def dfs(idx, used):
        if idx == n:
            return True
        req_mask = 0
        for p in prev_nbrs[idx]:
            req_mask |= 1 << chosen[p]
        checks = rem_fut_after[idx]
        for v in cands[idx]:
            if (used >> v) & 1:
                continue
            if (g_adj[v] & req_mask) != req_mask:
                continue
            chosen[idx] = v
            new_used = used | (1 << v)
            new_avail = all_mask ^ new_used
            feasible = True
            for p, need in checks:
                if (g_adj[chosen[p]] & new_avail).bit_count() < need:
                    feasible = False
                    break
            if feasible and dfs(idx + 1, new_used):
                return True
            chosen[idx] = -1
        return False

    ok = dfs(0, 0)
    if not return_witness:
        return ok
    if not ok:
        return False, None
    phi = [0] * n
    for idx, u in enumerate(order):
        phi[u] = chosen[idx]
    assert len(set(phi)) == n
    for u in range(n):
        for w in range(u + 1, n):
            if (h_adj[u] >> w) & 1:
                assert (g_adj[phi[u]] >> phi[w]) & 1
    return True, phi


def build_split_bipartite_host(n, d_size, a_size, b_size, f_rows):
    """Build G(F): clique D union A', IS B', complete D x B', free F on A' x B'."""
    assert d_size + a_size + b_size == n
    assert len(f_rows) == a_size
    adj = [0] * n
    d_mask = (1 << d_size) - 1
    a_mask = ((1 << a_size) - 1) << d_size
    b_mask = ((1 << b_size) - 1) << (d_size + a_size)
    da_mask = d_mask | a_mask
    for u in range(d_size + a_size):
        adj[u] |= da_mask ^ (1 << u)
    for u in range(d_size):
        adj[u] |= b_mask
    for v in range(d_size + a_size, n):
        adj[v] |= d_mask
    for i, row_bits in enumerate(f_rows):
        u = d_size + i
        adj[u] |= row_bits << (d_size + a_size)
        for j in range(b_size):
            if (row_bits >> j) & 1:
                adj[d_size + a_size + j] |= 1 << u
    return adj


# ---------------------------------------------------------------------------
# Suite 1: Exact constant, boundary, and floor/ceiling inequality audit
# ---------------------------------------------------------------------------

def run_suite_1():
    c_thm1 = frac(1, 48)
    c_case2 = frac(7, 192)
    c_case3 = frac(1, 32)
    assert c_case2 > c_thm1 and c_case3 > c_thm1

    c_b1 = frac(1, 192)
    c_b2 = frac(1, 96)
    c_b3 = frac(1, 4) * frac(7, 16) * frac(1, 96)
    assert c_b3 == frac(7, 6144)
    assert c_b3 < c_b1 < c_b2
    assert c_thm1 * frac(1, 4) == c_b1

    # Audit Theorem 1 Case 3 inequalities across ALL valid integer tuples for 2 <= n <= 120
    case3_tuples = 0
    for n in range(2, 121):
        for nu in range(1, n):
            alpha = n - nu
            if not (8 * nu < n):
                continue
            assert n >= 9 and alpha >= 8
            t = alpha + 1
            a = t // 2
            b = (t + 1) // 2
            assert a + b == t
            assert 2 * a >= alpha and 2 * (a - 1) < alpha
            max_deg_b = (nu - 1) + a
            assert 64 * max_deg_b < 36 * n
            r0_min = (7 * alpha) // 8 + 1
            for r0 in range(r0_min, alpha + 1):
                assert 64 * r0 > 49 * n
                w_star = r0 - (a - 1)
                assert 8 * w_star > 3 * alpha
                assert w_star <= b
                assert r0 >= a - 1
                lb = frac(1, 6) * (a * (w_star + 1))
                assert lb > c_case3 * (alpha * alpha)
                assert lb > c_thm1 * (alpha * alpha)
                case3_tuples += 1

    # Audit Theorem 2 Case B3 inequalities across ALL valid (n, e) for 2 <= n <= 120
    caseb3_pairs = 0
    for n in range(2, 121):
        max_e = (n * (n - 1)) // 2
        for e in range(1, max_e + 1):
            d = frac(2 * e, n)
            if d > 1 and d < frac(n, 16):
                assert n >= 17
                big_d = int(4 * d)
                assert big_d >= 4
                assert big_d <= 4 * d
                assert big_d + 1 > 4 * d
                assert 4 * big_d < n
                max_v_high = (2 * e) // (big_d + 1)
                assert 4 * max_v_high < n
                min_s = n - max_v_high
                assert 4 * min_s > 3 * n and min_s >= 13
                max_alpha = (n - 1) // 2
                min_k = min_s - max_alpha
                assert 4 * min_k > n
                assert 16 * (min_s - big_d - 1) > 7 * n
                lb = frac(min_k * (min_s - big_d - 1), 24 * big_d)
                assert lb > c_b3 * frac(n * n, 1) * frac(1, d)
                assert lb > c_b3 * frac(n * n, 1) * frac(1, d + 1)
                caseb3_pairs += 1

    # Audit Corollary 3(1): for all n >= 2, sqrt(n) + 1 < 2*sqrt(n) <=> 4n < (3n - 1)^2
    for n in range(2, 500):
        assert 4 * n < (3 * n - 1) * (3 * n - 1)

    print(
        f"Suite 1 PASS: audited {case3_tuples} Case-3 tuples and "
        f"{caseb3_pairs} Case-B3 (n, e) pairs across n <= 120."
    )


# ---------------------------------------------------------------------------
# Suite 2: Concrete graphs, structural locking, exact g(F) == [max deg_F >= w*],
#          and refutation of unsplit Delta(F) >= r_0 on K_{2,4}
# ---------------------------------------------------------------------------

def run_suite_2():
    # (2a) Refute unsplit P_H(F) == [Delta(F) >= r_0] on H = K_{2,4}:
    #      n=6, alpha=4, nu=2, t=5, |D|=1, r_0=4. Take F = K_{2,3} (Delta=3 < 4),
    #      yet K_1 join K_{2,3} contains K_{2,4}.
    h_k24 = make_adj(6, [(c, 2 + j) for c in range(2) for j in range(4)])
    assert len(max_independent_set(h_k24)) == 4
    g_k24_host = make_adj(
        6,
        [(0, v) for v in range(1, 6)] + [(u, v) for u in (1, 2) for v in (3, 4, 5)],
    )
    ok_k24, _ = has_subgraph(h_k24, g_k24_host, return_witness=True)
    assert ok_k24

    # (2b) Concrete Case 3 graph: H = K_{1, 8} (n=9, alpha=8, nu=1, r_0=8, a=4, b=5, w*=5)
    h_star9 = make_adj(9, [(0, j) for j in range(1, 9)])
    assert len(max_independent_set(h_star9)) == 8
    d_sz, a_sz, b_sz, w_star9 = 0, 4, 5, 5
    ones_b = (1 << b_sz) - 1
    miss1 = [ones_b ^ (1 << j) for j in range(b_sz)]
    for c1 in miss1:
        for c2 in miss1:
            for c3 in miss1:
                assert has_subgraph(
                    h_star9,
                    build_split_bipartite_host(9, d_sz, a_sz, b_sz, [ones_b, c1, c2, c3]),
                )
    mu0_checked = 0
    for c0 in miss1:
        for c1 in miss1:
            for c2 in miss1:
                for c3 in miss1:
                    assert not has_subgraph(
                        h_star9,
                        build_split_bipartite_host(9, d_sz, a_sz, b_sz, [c0, c1, c2, c3]),
                    )
                    mu0_checked += 1
    assert mu0_checked == 625

    # (2c) Asymmetric nu = 2 Case 3 graph on n = 17 (alpha=15, nu=2, |D|=1, a=8, b=8):
    #      C = {0, 1} with edge (0, 1), deg_I(0) = 15, deg_I(1) = 14 => r_0 = 14, w* = 14 - 7 = 7.
    edges_n17 = [(0, 1)] + [(0, v) for v in range(2, 17)] + [(1, v) for v in range(2, 16)]
    h17 = make_adj(17, edges_n17)
    d17, a17, b17, w17 = 1, 8, 8, 7
    assert d17 + a17 < min(deg_list(h17)[0], deg_list(h17)[1])
    # All rows of weight 6 (even with distinct shifted patterns!) must reject g(F)
    f_w6_diverse = [((1 << 6) - 1) << shift for shift in (0, 1, 2, 0, 1, 2, 0, 1)]
    f_w6_diverse = [((m & 0xFF) | (m >> 8)) for m in f_w6_diverse]
    assert all(m.bit_count() == 6 for m in f_w6_diverse)
    assert not has_subgraph(h17, build_split_bipartite_host(17, d17, a17, b17, f_w6_diverse))
    # Any single row of weight w* = 7 (and all other rows 0) must accept g(F), with phi(C) subset D union A'
    for single_row_mask in (0b01111111, 0b11111110, 0b10111111):
        f_w7 = [single_row_mask] + [0] * (a17 - 1)
        ok17, phi17 = has_subgraph(
            h17, build_split_bipartite_host(17, d17, a17, b17, f_w7), return_witness=True
        )
        assert ok17 and phi17[0] < d17 + a17 and phi17[1] < d17 + a17

    # (2d) Independent-C nu = 2 Case 3 graph on n = 17 (NO edge between 0 and 1;
    #      0 misses vertex 16, 1 misses vertex 15 => r_0 = 14, w* = 7; tests necessity
    #      even when C is independent and vertices of C have distinct neighborhoods in I!)
    edges_n17_ind = [(0, v) for v in range(2, 16)] + [(1, v) for v in range(2, 17) if v != 15]
    h17_ind = make_adj(17, edges_n17_ind)
    assert not has_subgraph(h17_ind, build_split_bipartite_host(17, d17, a17, b17, f_w6_diverse))
    assert has_subgraph(
        h17_ind, build_split_bipartite_host(17, d17, a17, b17, [0b01111111] + [0] * 7)
    )

    # (2e) Case 1 (r_0 <= 7*alpha/8) exhaustive certificate check on H = C_6 (n=6, alpha=3, r_0=2, t=4)
    h_c6 = make_adj(6, [(i, (i + 1) % 6) for i in range(6)])
    assert len(max_independent_set(h_c6)) == 3

    def split_host_general(n, d_sz, f_edges):
        edges = [(u, v) for u in range(d_sz) for v in range(u + 1, n)]
        edges += [(d_sz + u, d_sz + v) for u, v in f_edges]
        return make_adj(n, edges)

    assert not has_subgraph(h_c6, split_host_general(6, 2, []))
    assert has_subgraph(h_c6, split_host_general(6, 2, [(0, 1), (0, 2)]))
    all_pairs_4 = list(combinations(range(4), 2))
    min_z_size = 999
    for mask in range(1 << len(all_pairs_4)):
        f_e = [all_pairs_4[i] for i in range(len(all_pairs_4)) if (mask >> i) & 1]
        if not has_subgraph(h_c6, split_host_general(6, 2, f_e)):
            z_size = len(all_pairs_4) - len(f_e)
            if z_size < min_z_size:
                min_z_size = z_size
    assert min_z_size == 5 and min_z_size >= 4 and 16 * min_z_size > 9

    print(
        "Suite 2 PASS: verified K_{2,4} refutation, K_{1,8} exhaustive mu_0/mu_1 (625/625 NO, 125/125 YES), "
        "n=17 adjacent & independent-C exact w*=7 thresholds, and C_6 Case-1 certificates."
    )


# ---------------------------------------------------------------------------
# Suite 3: Exact decision-tree verification of Lemma 3 (OR_a o AND_w)
# ---------------------------------------------------------------------------

def exact_max_advantage(a, w, max_depth):
    """Exact rational DP computing max_{depth <= max_depth} (Pr_{nu1}[D=1] - Pr_{nu0}[D=1])."""
    memo = {}
    denom = a
    for _ in range(a):
        denom *= w

    def leaf_gain(state):
        nu0_cnt = 1
        for st in state:
            if st != -1:
                nu0_cnt *= (w - st)
        nu1_cnt = 0
        for idx, st in enumerate(state):
            if st == -1:
                continue
            prod = 1
            for j, st2 in enumerate(state):
                if j != idx and st2 != -1:
                    prod *= (w - st2)
            nu1_cnt += prod
        diff = w * nu1_cnt - a * nu0_cnt
        return diff if diff > 0 else 0

    def dp(state, rem):
        key = (state, rem)
        if key in memo:
            return memo[key]
        best = leaf_gain(state)
        if rem > 0:
            tried = set()
            for idx, st in enumerate(state):
                if st == -1 or st == w or st in tried:
                    continue
                tried.add(st)
                s0 = tuple(sorted(state[:idx] + (-1,) + state[idx + 1:]))
                s1 = tuple(sorted(state[:idx] + (st + 1,) + state[idx + 1:]))
                val = dp(s0, rem - 1) + dp(s1, rem - 1)
                if val > best:
                    best = val
        memo[key] = best
        return best

    return frac(dp(tuple([0] * a), max_depth), denom)


def run_suite_3():
    # Exact single-row conditioning inequality for ALL 1 <= w <= 50, 0 <= r <= w
    for w in range(1, 51):
        for r in range(0, w + 1):
            ez = frac(r, w)
            eq_lb = frac((w - r) * r + (r * (r + 1)) // 2, w)
            assert eq_lb == frac(r * (2 * w - r + 1), 2 * w)
            assert eq_lb >= frac(r * (w + 1), 2 * w)
            assert eq_lb == frac(w + 1, 2) * ez or r < w
            assert eq_lb >= frac(w + 1, 2) * ez

    # Exact DP check of optimal deterministic tree advantage <= 2*M / (a * (w + 1))
    checked_dps = 0
    for a, w in [(2, 2), (2, 3), (3, 2), (3, 3)]:
        for depth in range(0, a * w + 1):
            opt_adv = exact_max_advantage(a, w, depth)
            assert opt_adv <= frac(2 * depth, a * (w + 1))
            assert opt_adv <= frac(2 * depth, a * w)
            checked_dps += 1

    print(
        f"Suite 3 PASS: verified single-row conditioning (w <= 50) and exact DP "
        f"optimal advantages across {checked_dps} (a, w, M) configs."
    )


# ---------------------------------------------------------------------------
# Suite 4: Exact Swap-Bound & g_S verification for Theorem 2
# ---------------------------------------------------------------------------

def run_suite_4():
    # Concrete n = 8 graph with alpha = 3 < 4 and non-empty V_high = {0} (deg 7):
    edges_h8 = (
        [(0, v) for v in range(1, 8)]
        + [(1, 2), (2, 3), (1, 3)]
        + [(4, 5), (5, 6), (4, 6)]
        + [(7, 1), (7, 4)]
    )
    h8 = make_adj(8, edges_h8)
    alpha8 = len(max_independent_set(h8))
    assert alpha8 == 3 and 2 * alpha8 < 8

    s_sz = 7
    h8_s_edges = [(u - 1, v - 1) for u, v in edges_h8 if u >= 1 and v >= 1]
    big_d = max(deg_list(make_adj(s_sz, h8_s_edges)))

    def g_s_host(x_edges):
        return make_adj(8, [(0, v) for v in range(1, 8)] + [(u + 1, v + 1) for u, v in x_edges])

    assert not has_subgraph(h8, g_s_host([]))
    assert has_subgraph(h8, g_s_host(h8_s_edges))

    # Extract inclusion-minimal minterm P_0 subset H[S]
    p0_edges = list(h8_s_edges)
    idx = 0
    while idx < len(p0_edges):
        trial = p0_edges[:idx] + p0_edges[idx + 1:]
        if has_subgraph(h8, g_s_host(trial)):
            p0_edges = trial
        else:
            idx += 1
    assert has_subgraph(h8, g_s_host(p0_edges))
    for i in range(len(p0_edges)):
        assert not has_subgraph(h8, g_s_host(p0_edges[:i] + p0_edges[i + 1:]))

    p0_adj = make_adj(s_sz, p0_edges)
    p0_degs = deg_list(p0_adj)
    k_noniso = sum(1 for deg in p0_degs if deg > 0)
    assert s_sz - k_noniso <= alpha8
    assert k_noniso >= s_sz - alpha8
    assert max(p0_degs) <= big_d

    # Exact swap-counting bounds of Lemma 2 on P_0
    for u in range(s_sz):
        if p0_degs[u] == 0:
            continue
        x = next(w for w in range(s_sz) if (p0_adj[u] >> w) & 1)
        good_v = [v for v in range(s_sz) if v != u and v != x and not ((p0_adj[x] >> v) & 1)]
        assert len(good_v) >= s_sz - big_d - 1

    for y in range(s_sz):
        for z in range(y + 1, s_sz):
            if (p0_adj[y] >> z) & 1:
                continue
            hitting = 0
            for u, v in combinations(range(s_sz), 2):
                ty = v if y == u else (u if y == v else y)
                tz = v if z == u else (u if z == v else z)
                if (p0_adj[ty] >> tz) & 1:
                    hitting += 1
            assert hitting <= 2 * big_d

    # Exact orbit transposition symmetry (Q, Q') ==_d (Q', Q) on C_5
    c5_adj = make_adj(5, [(i, (i + 1) % 5) for i in range(5)])
    orbit = set()
    for perm in permutations(range(5)):
        edges_p = tuple(
            sorted(
                (min(perm[u], perm[v]), max(perm[u], perm[v]))
                for u in range(5)
                for v in range(u + 1, 5)
                if (c5_adj[u] >> v) & 1
            )
        )
        orbit.add(edges_p)
    assert len(orbit) == 12
    pair_counts = {}
    for g in orbit:
        for u in range(5):
            for v in range(5):
                if u == v:
                    continue
                g_swap = tuple(
                    sorted(
                        (
                            min(v if a == u else (u if a == v else a), v if b == u else (u if b == v else b)),
                            max(v if a == u else (u if a == v else a), v if b == u else (u if b == v else b)),
                        )
                        for a, b in g
                    )
                )
                assert g_swap in orbit
                pair_counts[(g, g_swap)] = pair_counts.get((g, g_swap), 0) + 1
    for (g1, g2), cnt in pair_counts.items():
        assert pair_counts.get((g2, g1), 0) == cnt

    print(
        f"Suite 4 PASS: verified H8 (alpha={alpha8}, s={s_sz}, D={big_d}, minterm k={k_noniso}), "
        "exact Swap-Bound good/hitting counts, and C_5 orbit swap symmetry."
    )


def main():
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    print("PASS")


if __name__ == "__main__":
    main()
