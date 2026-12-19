"""Independent zero-float verifier for targets/prs-1306.1677-local-cost-poa/PROOF.md.

Written strictly from primary source (arXiv:1306.1677v1, FCT_7-6-13.tex) and PROOF.md
before reading verify.py. Uses only Python stdlib int/Fraction (zero floats, zero /).
"""

from collections import deque
from itertools import combinations


def degs_from_mask(n: int, pairs: list[tuple[int, int]], mask: int) -> list[int]:
    deg = [0] * n
    for idx, (u, v) in enumerate(pairs):
        if (mask >> idx) & 1:
            deg[u] += 1
            deg[v] += 1
    return deg


def is_connected(n: int, pairs: list[tuple[int, int]], mask: int) -> bool:
    adj = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(pairs):
        if (mask >> idx) & 1:
            adj[u].append(v)
            adj[v].append(u)
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == n


def is_ne_literal(n: int, pairs: list[tuple[int, int]], mask: int) -> bool:
    """Check NE literally via player profit gamma(u) = sum_{v in N(u)} deg(v) on all swaps."""
    adj = [set() for _ in range(n)]
    for idx, (u, v) in enumerate(pairs):
        if (mask >> idx) & 1:
            adj[u].add(v)
            adj[v].add(u)
    deg = [len(adj[u]) for u in range(n)]
    for u in range(n):
        gamma_u = sum(deg[v] for v in adj[u])
        non_nbrs = [w for w in range(n) if w != u and w not in adj[u]]
        for v in adj[u]:
            for w in non_nbrs:
                # Recompute gamma_u after swapping {u, v} for {u, w}
                new_gamma = sum(deg[z] for z in adj[u] if z != v) + (deg[w] + 1)
                assert new_gamma - gamma_u == deg[w] + 1 - deg[v]
                if new_gamma > gamma_u:
                    return False
    return True


def is_threshold_graph(n: int, pairs: list[tuple[int, int]], mask: int) -> bool:
    adj = [set() for _ in range(n)]
    for idx, (u, v) in enumerate(pairs):
        if (mask >> idx) & 1:
            adj[u].add(v)
            adj[v].add(u)
    alive = set(range(n))
    while len(alive) > 1:
        iso = [u for u in alive if all(w not in alive for w in adj[u])]
        if iso:
            alive.remove(iso[0])
            continue
        dom = [u for u in alive if all(w in adj[u] for w in alive if w != u)]
        if dom:
            alive.remove(dom[0])
            continue
        return False
    return True


def check_all_simple_graphs(n_max: int = 6):
    # Also explicitly check (4,4) and (4,5) mentioned in PROOF.md L78
    for n in range(2, n_max + 1):
        pairs = list(combinations(range(n), 2))
        ne_cnt = 0
        max_sw: dict[int, int] = {}
        min_ne_conn: dict[int, int] = {}
        min_ne_gen: dict[int, int] = {}
        for mask in range(1 << len(pairs)):
            m = mask.bit_count()
            deg = degs_from_mask(n, pairs, mask)
            sw = sum(d * d for d in deg)
            if m not in max_sw or sw > max_sw[m]:
                max_sw[m] = sw
            if is_ne_literal(n, pairs, mask):
                ne_cnt += 1
                assert is_threshold_graph(n, pairs, mask), f"n={n}, mask={mask} not threshold"
                if all(d >= 1 for d in deg) and m >= 1:
                    assert max(deg) == n - 1
                if m not in min_ne_gen or sw < min_ne_gen[m]:
                    min_ne_gen[m] = sw
                if is_connected(n, pairs, mask):
                    if m not in min_ne_conn or sw < min_ne_conn[m]:
                        min_ne_conn[m] = sw
        if n == 4:
            # Verify L78 exact values: (4,4) is 18 (NOT 20!), (4,5) is 26!
            assert max_sw[4] == 18 and min_ne_conn[4] == 18
            assert max_sw[5] == 26 and min_ne_conn[5] == 26
            print(f"  n=4 exact check: (4,4) SW={max_sw[4]} (L78 typo says 20!), (4,5) SW={max_sw[5]}")
        # Check exact integer upper bounds on all (n, m)
        for m in range(1, len(pairs) + 1):
            # General UB: PoA_gen^2 <= (27/16) * (n - 1)
            opt = max_sw[m]
            w_gen = min_ne_gen[m]
            assert 16 * opt * opt <= 27 * (n - 1) * w_gen * w_gen
            if m >= n - 1:
                w_conn = min_ne_conn[m]
                # Connected UB: (PoA_conn - 2)^3 <= (n - 1) / 2
                diff = opt - 2 * w_conn
                if diff > 0:
                    assert 2 * (diff ** 3) <= (n - 1) * (w_conn ** 3)
        print(f"  exhaustive n={n}: {1 << len(pairs)} graphs, {ne_cnt} NE (100% threshold + UB) PASS")


def check_all_threshold_lemma2_and_ubs(n_max: int = 12):
    # Every unlabeled threshold graph on n vertices is uniquely encoded by a binary string of len n-1
    # (0 = add isolated vertex, 1 = add dominating vertex).
    total = 0
    for n in range(2, n_max + 1):
        max_sw_ub_conn = {}
        for code in range(1 << (n - 1)):
            deg = [0]
            for step in range(n - 1):
                if (code >> step) & 1:
                    deg = [d + 1 for d in deg] + [step + 1]
                else:
                    deg.append(0)
            e = sum(deg) // 2
            sw = sum(d * d for d in deg)
            # Lemma 2 exact squared form:
            if e >= 3:
                assert 27 * sw * sw >= 64 * (e ** 3)
            elif e in (1, 2):
                assert sw * sw >= e ** 3
            # Connected UB check (if no isolated vertices & e >= n - 1)
            if e >= n - 1 and min(deg) >= 1:
                m_prime = e - (n - 1)
                opt_ub = 2 * e * (n - 1)
                diff = opt_ub - 2 * sw
                if diff > 0:
                    assert 2 * (diff ** 3) <= (n - 1) * (sw ** 3)
                # Also verify A + B >= 2^{4/3} (n-1)^{2/3} m' when m' >= 3
                if m_prime >= 3:
                    a = (n - 1) ** 2
                    # B = 8/(3 sqrt(3)) * m'^{3/2}, check (SW)^3 >= 16 (n-1)^2 m'^3
                    assert (sw ** 3) >= 16 * a * (m_prime ** 3)
            total += 1
    print(f"  threshold Lemma 2 & UB (n=2..{n_max}): {total} unlabeled threshold graphs PASS")


def icbrt_floor(x: int) -> int:
    lo, hi = 0, 1
    while hi * hi * hi <= x:
        hi <<= 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid * mid * mid <= x:
            lo = mid
        else:
            hi = mid
    return lo


def isqrt_floor(x: int) -> int:
    lo, hi = 0, 1
    while hi * hi <= x:
        hi <<= 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid * mid <= x:
            lo = mid
        else:
            hi = mid
    return lo


def check_connected_lb_family():
    # Verify exact G_{n, s} and G^*_{n, s} for s = 2..100
    for s in range(2, 101):
        # Choose n near (7 s^3)^{1/2}
        n = max(3 * s + 2, isqrt_floor(7 * s * s * s) + 1)
        m_prime = 3 * s * s - s
        m = (n - 1) + m_prime
        assert m <= n * (n - 1) // 2
        # Check exact degrees & NE inequalities for G_{n, s}
        du, da, db, dc, dl = n - 1, 3 * s, 2 * s, s + 1, 1
        assert dl + 1 - dc <= 0
        assert dc + 1 - db <= 0
        assert db + 1 - da <= 0
        assert da + 1 - du <= 0
        if s >= 3 and n >= 3 * s + 3:
            assert dc + 1 - db < 0 and da + 1 - du < 0  # strict NE!
        # Verify edge count from degrees
        l_sz = n - 1 - 3 * s
        assert l_sz >= 1
        sum_deg = du + s * da + s * db + s * dc + l_sz * dl
        assert sum_deg == 2 * m
        # Exact SW formula (L109)
        sw_direct = du * du + s * da * da + s * db * db + s * dc * dc + l_sz * dl * dl
        sw_formula = (n - 1) ** 2 + 14 * s ** 3 + 2 * s ** 2 - 2 * s + (n - 1)
        assert sw_direct == sw_formula

        # Construct maximal k for G^*_{n, s}
        k = 1
        while (k + 1) * (n - 1) - ((k + 1) * k) // 2 <= m:
            k += 1
        r = m - (k * (n - 1) - (k * (k - 1)) // 2)
        assert 0 <= r <= (n - 1) - k - 1
        assert k * (n - 1) > m_prime
        assert (k + 1) * (n - 1) > m_prime
        # Exact SW of G^*_{n, s}: k universal (n-1), 1 hub in (n-k)K_1 (k+r), r leaves (k+1), n-k-1-r vertices (k)
        if r > 0:
            degs_star_sum = k * (n - 1) + (k + r) + r * (k + 1) + (n - k - 1 - r) * k
            assert degs_star_sum == 2 * m
            sw_star = k * (n - 1) ** 2 + (k + r) ** 2 + r * (k + 1) ** 2 + (n - k - 1 - r) * k ** 2
        else:
            sw_star = k * (n - 1) ** 2 + (n - k) * k ** 2
        assert sw_star >= k * (n - 1) ** 2

        # Check upper bound on this explicit pair!
        diff = sw_star - 2 * sw_direct
        if diff > 0:
            assert 2 * (diff ** 3) <= (n - 1) * (sw_direct ** 3)
        # Check ratio at large s approaches 7^{-2/3} n^{1/3} => (SW*/SW)^3 / n -> 1/49
        if s == 100:
            assert (sw_star ** 3) * 49 >= (sw_direct ** 3) * n * 95 // 100
    # Also explicitly construct full adjacency matrix of G_{n, s} for s = 3, n = 14 and check literal NE
    s, n = 3, 14
    u0 = 0
    a_set = list(range(1, 1 + s))
    b_set = list(range(1 + s, 1 + 2 * s))
    c_set = list(range(1 + 2 * s, 1 + 3 * s))
    l_set = list(range(1 + 3 * s, n))
    pairs = list(combinations(range(n), 2))
    mask = 0
    for idx, (u, v) in enumerate(pairs):
        edge = False
        if u == u0 or v == u0:
            edge = True
        elif u in a_set and (v in a_set or v in b_set or v in c_set):
            edge = True
        elif u in b_set and v in b_set:
            edge = True
        if edge:
            mask |= 1 << idx
    assert is_connected(n, pairs, mask)
    assert is_ne_literal(n, pairs, mask)
    print(f"  connected LB family (s=2..100 + explicit literal NE s=3, n=14): PASS")


def check_general_lb_family():
    for c in range(3, 51):
        m = c * (c - 1) // 2
        n = m + 1
        assert n >= c
        sw_gc = c * (c - 1) ** 2
        sw_star = m * m + m
        assert sw_star == n * (n - 1)
        # General UB: 16 * (sw_star/sw_gc)^2 <= 27 * (n - 1)
        assert 16 * sw_star * sw_star <= 27 * (n - 1) * sw_gc * sw_gc
        # General LB: at c=50, (sw_star/sw_gc)^2 / n > 1/8 * 0.90
        if c == 50:
            assert 8 * sw_star * sw_star * 100 >= 90 * n * sw_gc * sw_gc
    print("  general LB family K_c + (n-c)K_1 vs K_{1,m} (c=3..50): PASS")


def main():
    print("1. Exhaustive all simple labeled graphs (n=2..6, literal profit NE):")
    check_all_simple_graphs(6)
    print("2. All unlabeled threshold graphs (n=2..12, Lemma 2 & connected UB):")
    check_all_threshold_lemma2_and_ubs(12)
    print("3. Connected lower-bound family G_{n,s} vs G^*_{n,s}:")
    check_connected_lb_family()
    print("4. General lower-bound family K_c + (n-c)K_1 vs K_{1,m}:")
    check_general_lb_family()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
