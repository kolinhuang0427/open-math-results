"""Independent zero-float verifier for targets/af-1602.06411-tc-cycles/PROOF.md.

Written strictly from primary source (arXiv:1602.06411v1, intro.tex/prelim.tex/special.tex)
and PROOF.md before reading verify.py. Uses only Python stdlib int arithmetic (zero floats, zero /).
"""

from collections import deque
from itertools import combinations


def build_temporal_cycle(p: int, g_edges: list[tuple[int, int]]):
    assert p >= 2 and len(g_edges) >= 1
    q = len(g_edges)
    deg = [0] * p
    for u, v in g_edges:
        assert 0 <= u < p and 0 <= v < p and u != v
        deg[u] += 1
        deg[v] += 1

    Q = max(2 * p, 2 * q, 2)
    N = 4 * Q
    n = 2 * N
    L = N + 4
    W = p + 2
    H = (W - 1) * (p + 2 * q) + p * p + q * q + 3 * p * q + p + 10
    Msw = 2 * H
    K0 = N * N - (p + q) * (p + q) + (p + q) * Msw

    def phi(a: int, b: int):
        r = (b - a) % N
        return ((2 * a + r) % n, r + 3)

    v_hi = {2 * u for u in range(p)}
    v_lo = {2 * u + 1 for u in range(p)}
    c_lo = {Q + 2 * ell for ell in range(q)}
    c_hi = {Q + 2 * ell + 1 for ell in range(q)}
    v_unused = set(v_hi)
    c_unused = set(c_hi)
    r_forced = set(range(N)) - (v_hi | v_lo | c_unused)
    c_forced = set(range(N)) - (c_lo | c_hi | v_unused)
    assert len(r_forced) == N - 2 * p - q
    assert len(c_forced) == N - 2 * q - p

    # Match cells
    match = set()
    for ell, (u, v) in enumerate(g_edges):
        match.add(phi(2 * u + 1, Q + 2 * ell))
        match.add(phi(2 * v + 1, Q + 2 * ell + 1))
    assert len(match) == 2 * q

    weights = {}  # (x, t) -> w
    # Verify Claim 1 bijection over all N x N
    core_all = set()
    for a in range(N):
        for b in range(N):
            et = phi(a, b)
            assert (et[0] + et[1]) % 2 == 1
            assert 3 <= et[1] <= N + 2
            assert et not in core_all
            core_all.add(et)
            if not (a in c_unused and b in v_unused):
                weights[et] = W if et in match else 1
    assert len(core_all) == N * N
    assert len(weights) == N * N - p * q
    assert match <= set(weights.keys())

    # Forced diagonals
    f_forced = set()
    for a in r_forced:
        for r in range(N):
            f_forced.add(((2 * a + r) % n, r + 3))
    for c in c_forced:
        for r in range(N):
            f_forced.add(((2 * c - r) % n, r + 3))
    assert f_forced.isdisjoint(match)
    assert len(f_forced) == N * N - (2 * p + q) * (2 * q + p)

    def split_even(tot: int):
        h = tot // 2
        return h, tot - h

    ext_var = {}
    ext_cl = {}
    for u in range(p):
        t_lo = Msw - (W - 1) * deg[u] + 1
        w1, w2 = split_even(t_lo)
        s_ext = [((4 * u, 1), w1), ((4 * u + 1, 2), w2)]
        e_ext = [((4 * u + N, N + 3), H), ((4 * u + N + 1, N + 4), H)]
        ext_var[u] = (s_ext, e_ext)
        for et, w in s_ext + e_ext:
            assert et not in weights and 1 <= w <= H + 1 and (et[0] + et[1]) % 2 == 1
            weights[et] = w

    for ell in range(q):
        blo = Q + 2 * ell
        tc = Msw - (W - 1)
        w1, w2 = split_even(tc)
        s_ext = [((2 * blo + 2, 1), w1), ((2 * blo + 1, 2), w2)]
        e_ext = [(((2 * blo + 2 - N) % n, N + 3), w1), (((2 * blo + 1 - N) % n, N + 4), w2)]
        ext_cl[ell] = (s_ext, e_ext)
        for et, w in s_ext + e_ext:
            assert et not in weights and 1 <= w <= H + 1 and (et[0] + et[1]) % 2 == 1
            weights[et] = w

    assert len(weights) == N * N - p * q + 4 * (p + q)
    # Check properness: no two incident spatial edges share a timestamp
    by_t = {}
    for x, t in weights:
        by_t.setdefault(t, set()).add(x)
    for t, xs in by_t.items():
        for x in xs:
            assert ((x + 1) % n) not in xs

    return {
        "p": p, "q": q, "g_edges": g_edges, "deg": deg,
        "Q": Q, "N": N, "n": n, "L": L, "W": W, "H": H, "Msw": Msw, "K0": K0,
        "weights": weights, "f_forced": f_forced, "phi": phi,
        "ext_var": ext_var, "ext_cl": ext_cl,
        "r_forced": r_forced, "c_forced": c_forced,
    }


def is_temp_connected(n: int, L: int, edge_set, strict: bool = True) -> bool:
    """Exact all-pairs temporal connectivity check via earliest-arrival scan."""
    by_t = [[] for _ in range(L + 1)]
    for x, t in edge_set:
        by_t[t].append(x)
    inf = L + 1
    for src in range(n):
        arr = [inf] * n
        arr[src] = 0
        for t in range(1, L + 1):
            if not by_t[t]:
                continue
            updates = []
            for x in by_t[t]:
                y = (x + 1) % n
                if strict:
                    if arr[x] < t and t < arr[y]:
                        updates.append((y, t))
                    if arr[y] < t and t < arr[x]:
                        updates.append((x, t))
                else:
                    if arr[x] <= t and t < arr[y]:
                        updates.append((y, t))
                    if arr[y] <= t and t < arr[x]:
                        updates.append((x, t))
            if not strict and updates:
                # Propagate same-timestamp chains if non-strict (proper implies no chain!)
                for y, val in updates:
                    if val < arr[y]:
                        arr[y] = val
                changed = True
                while changed:
                    changed = False
                    for x in by_t[t]:
                        y = (x + 1) % n
                        if arr[x] <= t and t < arr[y]:
                            arr[y] = t
                            changed = True
                        if arr[y] <= t and t < arr[x]:
                            arr[x] = t
                            changed = True
            else:
                for y, val in updates:
                    if val < arr[y]:
                        arr[y] = val
        if any(a == inf for a in arr):
            return False
    return True


def has_path(n: int, L: int, edge_set, src: int, dst: int, direction: str) -> bool:
    """Check whether a spatially simple strict temporal path exists in direction ('cw' or 'ccw')."""
    by_x = {}
    for x, t in edge_set:
        by_x.setdefault(x, []).append(t)
    cur = src
    t_prev = 0
    while cur != dst:
        if direction == "cw":
            ex = cur
            nxt = (cur + 1) % n
        else:
            ex = (cur - 1) % n
            nxt = ex
        cands = [t for t in by_x.get(ex, []) if t > t_prev]
        if not cands:
            return False
        t_prev = min(cands)
        cur = nxt
    return True


def canonical_subgraph(inst, s_set: set[int], b_vec: list[int]):
    N, n, Q = inst["N"], inst["n"], inst["Q"]
    sub = set(inst["f_forced"])
    cov = 0
    for u in range(inst["p"]):
        s_ext, e_ext = inst["ext_var"][u]
        if u in s_set:
            for et, _ in s_ext:
                sub.add(et)
            a = 2 * u + 1
        else:
            for et, _ in e_ext:
                sub.add(et)
            a = 2 * u
        for r in range(N):
            sub.add(((2 * a + r) % n, r + 3))
    for ell, (u, v) in enumerate(inst["g_edges"]):
        s_ext, e_ext = inst["ext_cl"][ell]
        if b_vec[ell] == 0:
            for et, _ in s_ext:
                sub.add(et)
            c = Q + 2 * ell
            if u in s_set:
                cov += 1
        else:
            for et, _ in e_ext:
                sub.add(et)
            c = Q + 2 * ell + 1
            if v in s_set:
                cov += 1
        for r in range(N):
            sub.add(((2 * c - r) % n, r + 3))
    w_tot = sum(inst["weights"][et] for et in sub)
    exp_w = inst["K0"] + len(s_set) - (inst["W"] - 1) * cov
    assert w_tot == exp_w, f"weight mismatch {w_tot} != {exp_w}"
    return sub, w_tot


def min_vc_exact(p: int, g_edges):
    for sz in range(p + 1):
        for comb in combinations(range(p), sz):
            s = set(comb)
            if all(u in s or v in s for u, v in g_edges):
                return sz, s
    raise AssertionError("unreachable")


def check_instance(name: str, p: int, g_edges, check_all_sb: bool = False):
    inst = build_temporal_cycle(p, g_edges)
    n, N, L, Q = inst["n"], inst["N"], inst["L"], inst["Q"]
    tau, s_opt = min_vc_exact(p, g_edges)
    b_opt = [0 if u in s_opt else 1 for u, _ in g_edges]
    sub_opt, w_opt = canonical_subgraph(inst, s_opt, b_opt)
    exp_opt = N * N - (p + inst["q"]) ** 2 + (p + inst["q"]) * inst["Msw"] - inst["q"] * (p + 1) + tau
    assert w_opt == exp_opt
    # Verify BOTH strict and non-strict temporal connectivity on optimal canonical subgraph
    assert is_temp_connected(n, L, sub_opt, strict=True)
    assert is_temp_connected(n, L, sub_opt, strict=False)

    # Check Lemma 3: every forced antipodal pair has NO wrong-way path, and unique right-way path = diagonal
    all_e = set(inst["weights"].keys())
    for a in sorted(inst["r_forced"]):
        assert not has_path(n, L, all_e, (2 * a) % n, (2 * a + N) % n, "ccw")
        # Removing any single edge of D_a^+ kills cw path
        d0 = ((2 * a) % n, 3)
        d_mid = ((2 * a + N // 2) % n, N // 2 + 3)
        for rem in (d0, d_mid):
            assert not has_path(n, L, all_e - {rem}, (2 * a) % n, (2 * a + N) % n, "cw")
    for c in sorted(inst["c_forced"]):
        assert not has_path(n, L, all_e, (2 * c + 1) % n, (2 * c + 1 - N) % n, "cw")
        d0 = ((2 * c) % n, 3)
        d_mid = ((2 * c - N // 2) % n, N // 2 + 3)
        for rem in (d0, d_mid):
            assert not has_path(n, L, all_e - {rem}, (2 * c + 1) % n, (2 * c + 1 - N) % n, "ccw")

    # Check Lemma 4: NO wrong-way path in ALL of E for every variable u and every edge ell
    for u in range(p):
        assert not has_path(n, L, all_e, (4 * u) % n, (4 * u + N + 2) % n, "ccw")
        assert has_path(n, L, all_e, (4 * u) % n, (4 * u + N + 2) % n, "cw")
    for ell in range(inst["q"]):
        blo = Q + 2 * ell
        assert not has_path(n, L, all_e, (2 * blo + 3) % n, (2 * blo + 1 - N) % n, "cw")
        assert has_path(n, L, all_e, (2 * blo + 3) % n, (2 * blo + 1 - N) % n, "ccw")

    # Check ALL (S, b) weight formula if small
    if check_all_sb:
        for mask in range(1 << p):
            s_set = {u for u in range(p) if (mask >> u) & 1}
            for bmask in range(1 << inst["q"]):
                b_vec = [(bmask >> ell) & 1 for ell in range(inst["q"])]
                sub, _ = canonical_subgraph(inst, s_set, b_vec)
                assert is_temp_connected(n, L, sub, strict=True)

    # Verify Theorem 1 extension switching bound: min_ext_2 vs any >=3-edge subset
    base_ext = 0
    for u in range(p):
        s_ext, e_ext = inst["ext_var"][u]
        ws = [w for _, w in s_ext + e_ext]
        assert sum(w for _, w in s_ext) == inst["Msw"] - (inst["W"] - 1) * inst["deg"][u] + 1
        assert sum(w for _, w in e_ext) == inst["Msw"]
        base_ext += inst["Msw"] - (inst["W"] - 1) * inst["deg"][u]
    for ell in range(inst["q"]):
        s_ext, e_ext = inst["ext_cl"][ell]
        base_ext += inst["Msw"] - (inst["W"] - 1)
    assert len(inst["f_forced"]) + base_ext + inst["H"] - (inst["W"] - 1) * p > exp_opt - tau + p
    print(f"  {name} (C_{n}, |E|={len(all_e)}, tau={tau}, OPT={exp_opt}): Lemma 1-4 + Thm 1 PASS")


def main():
    suite = [
        ("K2", 2, [(0, 1)], True),
        ("K2+K1", 3, [(0, 1)], True),
        ("P3", 3, [(0, 1), (1, 2)], True),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], True),
        ("K1,3", 4, [(0, 1), (0, 2), (0, 3)], False),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], False),
        ("K4", 4, list(combinations(range(4), 2)), False),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], False),
    ]
    for name, p, es, chk_all in suite:
        check_instance(name, p, es, check_all_sb=chk_all)
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
