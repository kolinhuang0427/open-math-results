"""Independent zero-float verifier for targets/morizumi-1602.08034-zsbp-lpoly/PROOF.md.

Written strictly from primary source (arXiv:1602.08034v1, corr1602.tex) and PROOF.md
before reading verify.py. Uses only Python stdlib int logic (zero floats, zero /).
"""

import random


def eval_zsbp(n: int, v_start: int, internal: dict, sinks: dict, x: tuple[int, ...]) -> int:
    """internal: u -> (var_idx in 0..n-1, d0, d1); sinks: u -> 0/1."""
    cur = v_start
    queried = set()
    steps = 0
    limit = len(internal) + len(sinks) + 1
    while cur in internal:
        steps += 1
        assert steps <= limit
        vi, d0, d1 = internal[cur]
        queried.add(vi)
        cur = d0 if x[vi] == 0 else d1
    assert cur in sinks
    if sinks[cur] != 1:
        return 0
    for i in range(n):
        if x[i] == 1 and i not in queried:
            return 0
    return 1


def eval_bp(v_start: int, internal: dict, sinks: dict, x: tuple[int, ...]) -> int:
    cur = v_start
    steps = 0
    limit = len(internal) + len(sinks) + 1
    while cur in internal:
        steps += 1
        assert steps <= limit
        vi, d0, d1 = internal[cur]
        cur = d0 if x[vi] == 0 else d1
    assert cur in sinks
    return sinks[cur]


def convert_thm1(n: int, v_start: int, internal: dict, sinks: dict):
    """Exact Theorem 1 sequential bypass construction from PROOF.md §2."""
    bot0 = ("bot0",)
    bot1 = ("bot1",)
    b_sinks = {bot0: 0, bot1: 1}
    b_int = {}
    g = {i: ("g", i) for i in range(n)}
    g[n] = bot1

    def phi0(u):
        if u in internal:
            return (0, u)
        return g[0] if sinks[u] == 1 else bot0

    def phii(i, u):
        if u in internal:
            vi = internal[u][0]
            return g[i + 1] if vi == i else (i + 1, u)
        return bot0

    for u, (vi, d0, d1) in internal.items():
        b_int[(0, u)] = (vi, phi0(d0), phi0(d1))
    for i in range(n):
        b_int[g[i]] = (i, g[i + 1], phii(i, v_start))
        for u, (vi, d0, d1) in internal.items():
            if vi != i:
                b_int[(i + 1, u)] = (vi, phii(i, d0), phii(i, d1))

    s_I = len(internal)
    s = s_I + len(sinks)
    total = len(b_int) + len(b_sinks)
    assert total == n * s_I + n + 2
    assert total <= (n + 1) * s + 1
    if s >= 2:
        assert total <= (n + 1) * s
    return phi0(v_start), b_int, b_sinks, total


def convert_cor2_layered(n: int, d: int, levels: dict, v_start: int, internal: dict, sinks: dict):
    """Exact Corollary 2 layered construction from PROOF.md §3."""
    D = (n + 1) * d + n
    bot0 = ("bot0",)
    bot1 = ("bot1",)
    b_sinks = {bot0: 0, bot1: 1}
    b_int = {}
    node_lvl = {bot0: D, bot1: D}

    q = {ell: ("q", ell) for ell in range(d, D)}
    q[D] = bot0
    for ell in range(d, D):
        node_lvl[q[ell]] = ell
        b_int[q[ell]] = (0, q[ell + 1], q[ell + 1])

    L_pos = {i: (i + 1) * (d + 1) - 1 for i in range(n + 1)}  # i=0 -> d, i=n -> D
    assert L_pos[0] == d and L_pos[n] == D
    g = {i: ("g", i) for i in range(n)}
    g[n] = bot1
    for i in range(n):
        node_lvl[g[i]] = L_pos[i]

    # Copy 0
    for u, (vi, d0, d1) in internal.items():
        node_lvl[(0, u)] = levels[u]
        t0 = (0, d0) if d0 in internal else (g[0] if sinks[d0] == 1 else q[d])
        t1 = (0, d1) if d1 in internal else (g[0] if sinks[d1] == 1 else q[d])
        b_int[(0, u)] = (vi, t0, t1)

    p_rail = {}
    for i in range(n):
        Li = L_pos[i]
        for r in range(1, d + 1):
            pr = ("p", i, r)
            p_rail[(i, r)] = pr
            node_lvl[pr] = Li + r
        p_rail[(i, d + 1)] = g[i + 1]
        for r in range(1, d + 1):
            b_int[p_rail[(i, r)]] = (0, p_rail[(i, r + 1)], p_rail[(i, r + 1)])

        def phip(i_loc, u):
            if u in internal:
                return p_rail[(i_loc, levels[u] + 1)] if internal[u][0] == i_loc else (i_loc + 1, u)
            return q[L_pos[i_loc + 1]]

        b_int[g[i]] = (i, p_rail[(i, 1)], phip(i, v_start))
        for u, (vi, d0, d1) in internal.items():
            if vi != i:
                node_lvl[(i + 1, u)] = Li + 1 + levels[u]
                b_int[(i + 1, u)] = (vi, phip(i, d0), phip(i, d1))

    # Verify strict consecutive-level edges & width <= w + 2
    for u, (_, t0, t1) in b_int.items():
        assert node_lvl[t0] == node_lvl[u] + 1
        assert node_lvl[t1] == node_lvl[u] + 1
    w_in = max(sum(1 for v, lv in levels.items() if lv == ell) for ell in range(d + 1))
    w_out = max(sum(1 for v, lv in node_lvl.items() if lv == ell) for ell in range(D + 1))
    assert w_out <= w_in + 2

    s_I = len(internal)
    s = s_I + len(sinks)
    total = len(b_int) + len(b_sinks)
    assert total == n * s_I + 2 * n * d + 2 * n + 2
    assert total <= n * (s + 2 * d + 1) + 2
    start_b = (0, v_start) if v_start in internal else (g[0] if sinks[v_start] == 1 else q[d])
    return start_b, b_int, b_sinks, total, w_out


def logspace_sim(n: int, v_start: int, internal: dict, sinks: dict, x: tuple[int, ...]) -> int:
    # Check copy 0
    u = v_start
    while u in internal:
        vi, d0, d1 = internal[u]
        u = d0 if x[vi] == 0 else d1
    if sinks[u] != 1:
        return 0
    # Check copies 1..n
    for i in range(n):
        if x[i] == 1:
            u = v_start
            found = False
            while u in internal:
                vi, d0, d1 = internal[u]
                if vi == i:
                    found = True
                    break
                u = d0 if x[vi] == 0 else d1
            if not found:
                return 0
    return 1


def check_all_inputs(n, v_start, internal, sinks):
    bs, bi, bsk, _ = convert_thm1(n, v_start, internal, sinks)
    for mask in range(1 << n):
        x = tuple((mask >> i) & 1 for i in range(n))
        z_val = eval_zsbp(n, v_start, internal, sinks, x)
        b_val = eval_bp(bs, bi, bsk, x)
        l_val = logspace_sim(n, v_start, internal, sinks, x)
        assert z_val == b_val == l_val


def main():
    rng = random.Random(160208034)
    # 1. Explicit corner cases incl. n=10, s=2, d=1 counterexample to Corollary 2's printed upper bound!
    corners = [
        (1, 0, {}, {0: 0}),
        (1, 0, {}, {0: 1}),
        (4, 0, {}, {0: 1}),
        (1, 0, {0: (0, 1, 2)}, {1: 0, 2: 1}),
        (3, 0, {0: (0, 1, 2), 1: (0, 2, 3), 2: (1, 3, 4)}, {3: 1, 4: 0}),
        (6, 0, {i: (i, i + 1, i + 1) for i in range(6)}, {6: 1}),  # f=1 chain
        (2, 0, {}, {0: 1, 1: 0}),  # s=2, start=sink, unreachable sibling
    ]
    for n, vs, intern, snk in corners:
        check_all_inputs(n, vs, intern, snk)
    # Verify exact Corollary 2 counterexample to printed (n+1)(s+2d)+2 and (n+1)s_I+2nd+n+2:
    n_ce, d_ce = 10, 1
    levels_ce = {0: 0, 1: 1}
    int_ce = {0: (0, 1, 1)}
    snk_ce = {1: 1}
    _, _, _, tot_ce, w_ce = convert_cor2_layered(n_ce, d_ce, levels_ce, 0, int_ce, snk_ce)
    assert tot_ce == 52 and w_ce == 3
    assert tot_ce > (n_ce + 1) * (2 + 2 * d_ce) + 2  # 52 > 46!
    assert tot_ce > (n_ce + 1) * 1 + 2 * n_ce * d_ce + n_ce + 2  # 52 > 43!
    assert tot_ce == n_ce * (2 + 2 * d_ce + 1) + 2  # 52 == 52 (tight!)
    print("  Corners + Corollary 2 counterexample (n=10, s=2, d=1: |V(B')|=52 > 46, >43, ==52): PASS")

    # 2. 1,000 random unordered read-many multi-sink ZSBPs (n=1..6, all 2^n inputs)
    for _ in range(1000):
        n = rng.randint(1, 6)
        s = rng.randint(1, 14)
        n_snk = rng.randint(1, min(3, s))
        n_int = s - n_snk
        intern = {}
        for u in range(n_int):
            vi = rng.randrange(n)
            d0 = rng.randint(u + 1, s - 1)
            d1 = rng.randint(u + 1, s - 1)
            intern[u] = (vi, d0, d1)
        snk = {u: rng.randint(0, 1) for u in range(n_int, s)}
        vs = rng.randrange(s)
        check_all_inputs(n, vs, intern, snk)
    print("  1,000 random unordered read-many multi-sink ZSBPs (all 2^n inputs): PASS")

    # 3. 300 random layered ZSBPs verifying Corollary 2 (exact size, width<=w+2, all 2^n inputs)
    for _ in range(300):
        n = rng.randint(1, 5)
        d = rng.randint(1, 5)
        layer_nodes = [[0]]
        nxt = 1
        for ell in range(1, d + 1):
            w_ell = rng.randint(1, 4)
            layer_nodes.append(list(range(nxt, nxt + w_ell)))
            nxt += w_ell
        levels = {v: ell for ell, vs in enumerate(layer_nodes) for v in vs}
        intern = {}
        for ell in range(d):
            for u in layer_nodes[ell]:
                vi = rng.randrange(n)
                d0 = rng.choice(layer_nodes[ell + 1])
                d1 = rng.choice(layer_nodes[ell + 1])
                intern[u] = (vi, d0, d1)
        snk = {v: rng.randint(0, 1) for v in layer_nodes[d]}
        bs, bi, bsk, _, _ = convert_cor2_layered(n, d, levels, 0, intern, snk)
        for mask in range(1 << n):
            x = tuple((mask >> i) & 1 for i in range(n))
            assert eval_zsbp(n, 0, intern, snk, x) == eval_bp(bs, bi, bsk, x)
    print("  300 random layered ZSBPs (Cor 2 exact width<=w+2, consecutive levels, all 2^n inputs): PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
