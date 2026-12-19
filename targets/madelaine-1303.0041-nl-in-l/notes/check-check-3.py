"""Independent zero-float verifier for targets/madelaine-1303.0041-nl-in-l/PROOF.md.

Written strictly from primary source (arXiv:1303.0041v1) and PROOF.md definitions
before reading verify.py. Uses only Python stdlib int arithmetic (zero floats, zero /).
"""

from collections import deque
from itertools import product
import random


def path_edges(k: int) -> set[tuple[int, int]]:
    es = {(0, 0)}
    for u in range(k):
        es.add((u, u + 1))
        es.add((u + 1, u))
    return es


def q_path_edges(k: int) -> set[tuple[int, int]]:
    es = {(0, 0)}
    for u in range(-k, k):
        es.add((u, u + 1))
        es.add((u + 1, u))
    return es


def cycle_edges(m: int, loops: set[int]) -> set[tuple[int, int]]:
    es = {(v, v) for v in loops}
    for u in range(m):
        v = (u + 1) % m
        es.add((u, v))
        es.add((v, u))
    return es


def pmaj_loop0(x: int, y: int, z: int) -> int:
    if x == y or x == z:
        return x
    if y == z:
        return y
    px, py, pz = x & 1, y & 1, z & 1
    if px == py == pz:
        return sorted((x, y, z))[1]
    q = 1 if (px + py + pz) >= 2 else 0
    return min(t for t in (x, y, z) if (t & 1) == q)


def h_lem6(x: int, y: int) -> int:
    if x <= y:
        return (1 if ((y - x + 1) & 1) == 0 else -1) * x
    if ((x - y) & 1) == 1:
        return y + 1
    return -y


def check_c0111_poly():
    tbl = "0000110121011101110111111111111121011111212221111101111121111113"
    assert len(tbl) == 64
    vals = [int(ch) for ch in tbl]
    assert all(0 <= v <= 3 for v in vals)

    def f(a, b, c):
        return vals[16 * a + 4 * b + c]

    # Idempotence
    for a in range(4):
        assert f(a, a, a) == a
    # Surjectivity in all 3 slots with c = 3
    assert {f(3, u, v) for u in range(4) for v in range(4)} == {0, 1, 2, 3}
    assert {f(u, 3, v) for u in range(4) for v in range(4)} == {0, 1, 2, 3}
    assert {f(u, v, 3) for u in range(4) for v in range(4)} == {0, 1, 2, 3}
    # Verify exact claimed witnesses from PROOF.md L179
    assert f(3, 0, 2) == f(0, 3, 2) == f(0, 0, 3) == 0
    assert f(3, 1, 1) == f(1, 3, 1) == f(1, 1, 3) == 1
    assert f(3, 2, 0) == f(2, 3, 0) == f(2, 2, 3) == 2
    assert f(3, 3, 3) == 3

    es = sorted(cycle_edges(4, {0, 1, 2}))
    assert len(es) == 11
    eset = set(es)
    cnt = 0
    for (a1, b1), (a2, b2), (a3, b3) in product(es, repeat=3):
        assert (f(a1, a2, a3), f(b1, b2, b3)) in eset
        cnt += 1
    assert cnt == 1331
    print(f"  C_0111 64-entry Hubie poly: idempotent, 3-slot surjective, {cnt}/{cnt} triples PASS")


def check_lemma3_pmaj():
    for k in range(1, 7):
        es = sorted(path_edges(k))
        eset = set(es)
        for x in range(k + 1):
            for y in range(k + 1):
                assert pmaj_loop0(x, x, y) == x
                assert pmaj_loop0(x, y, x) == x
                assert pmaj_loop0(y, x, x) == x
        for (a1, b1), (a2, b2), (a3, b3) in product(es, repeat=3):
            u = pmaj_loop0(a1, a2, a3)
            v = pmaj_loop0(b1, b2, b3)
            assert (u, v) in eset, f"k={k}: ({a1},{b1}),({a2},{b2}),({a3},{b3}) -> ({u},{v})"
        print(f"  Lemma 3 pmaj_loop0 k={k} (|E|={len(es)}, triples={len(es)**3}): PASS")


def check_lemma6_and_reductions():
    for k in range(2, 11):
        pk = path_edges(k)
        qk = q_path_edges(k)
        img = set()
        for x in range(k + 1):
            for y in range(k + 1):
                img.add(h_lem6(x, y))
        assert img == set(range(-k, k + 1))
        for x1, x2 in pk:
            for y1, y2 in pk:
                assert (h_lem6(x1, y1), h_lem6(x2, y2)) in qk

        # Even single-loop cycle C_{0^{2k-1} 1}
        ce = cycle_edges(2 * k, {0})
        assert {h_lem6(x, y) % (2 * k) for x in range(k + 1) for y in range(k + 1)} == set(range(2 * k))
        for x1, x2 in pk:
            for y1, y2 in pk:
                assert (h_lem6(x1, y1) % (2 * k), h_lem6(x2, y2) % (2 * k)) in ce
        fold_e = lambda j: min(j, 2 * k - j)
        assert {fold_e(j) for j in range(2 * k)} == set(range(k + 1))
        for u, v in ce:
            assert (fold_e(u), fold_e(v)) in pk

        # Odd 1-loop and 2-loop cycles m = 2k + 1
        m_odd = 2 * k + 1
        co1 = cycle_edges(m_odd, {0})
        co2 = cycle_edges(m_odd, {0, 1})
        assert {h_lem6(x, y) % m_odd for x in range(k + 1) for y in range(k + 1)} == set(range(m_odd))
        for x1, x2 in pk:
            for y1, y2 in pk:
                assert (h_lem6(x1, y1) % m_odd, h_lem6(x2, y2) % m_odd) in co1
        assert co1 <= co2
        def g_odd(j, i=k):
            if j <= 1:
                return 0
            if j <= i + 1:
                return j - 1
            return 2 * i + 1 - j
        assert {g_odd(j) for j in range(m_odd)} == set(range(k + 1))
        for u, v in co2:
            assert (g_odd(u), g_odd(v)) in pk

    # Even irreflexive cycles C_{0^{2k}}, k=2..5
    for k in range(2, 6):
        m = 2 * k
        cm = cycle_edges(m, set())
        k2 = {(0, 1), (1, 0)}
        verts = list(product((0, 1), repeat=k))
        def phi(t):
            b0 = t[0]
            r = 0
            for idx in range(1, k):
                r = (r << 1) | (t[idx] ^ b0)
            if r < k:
                return 2 * r + b0
            return b0
        assert {phi(t) for t in verts} == set(range(m))
        for t1 in verts:
            t2 = tuple(1 - b for b in t1)
            assert (phi(t1), phi(t2)) in cm
        assert {j % 2 for j in range(m)} == {0, 1}
        for u, v in cm:
            assert (u % 2, v % 2) in k2
    print("  Lemma 6 + even/odd/irreflexive cycle homs (k=2..10, K2^k k=2..5): PASS")


def uf_elim(n: int, quants: list[str], edges: list[tuple[int, int]], eqs: list[tuple[int, int]]):
    adj = [[] for _ in range(n)]
    for u, v in eqs:
        adj[u].append(v)
        adj[v].append(u)
    rep = [0] * n
    for r in range(n):
        seen = {r}
        q = deque([r])
        while q:
            cur = q.popleft()
            for nb in adj[cur]:
                if nb not in seen:
                    seen.add(nb)
                    q.append(nb)
        mn = min(seen)
        rep[r] = mn
    for r in range(n):
        if quants[r] == "A" and rep[r] < r:
            return None
    reps = sorted(set(rep))
    rmap = {old: new for new, old in enumerate(reps)}
    n2 = len(reps)
    q2 = [quants[old] for old in reps]
    e2 = [(rmap[rep[u]], rmap[rep[v]]) for u, v in edges]
    return n2, q2, e2


def exact_qcsp(dom_size: int, eset: set[tuple[int, int]], n: int, quants, edges, eqs) -> bool:
    assign = [0] * n

    def check_partial(pos: int) -> bool:
        for u, v in eqs:
            if u <= pos and v <= pos and assign[u] != assign[v]:
                return False
        for u, v in edges:
            if u <= pos and v <= pos and (assign[u], assign[v]) not in eset:
                return False
        return True

    def rec(pos: int) -> bool:
        if pos == n:
            return True
        if quants[pos] == "E":
            for val in range(dom_size):
                assign[pos] = val
                if check_partial(pos) and rec(pos + 1):
                    return True
            return False
        else:
            for val in range(dom_size):
                assign[pos] = val
                if not check_partial(pos) or not rec(pos + 1):
                    return False
            return True

    return rec(0)


def bfs_reach(adj, start):
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return seen


def csp_p0k1_walk_algo(k: int, n_v: int, edges_g: list[tuple[int, int]], pins: dict[int, int]) -> bool:
    adj = [[] for _ in range(n_v)]
    for u, v in edges_g:
        adj[u].append(v)
        if u != v:
            adj[v].append(u)
    # Check all walks of length L in 0..2k between pinned vertices
    # Using DP: reach[L] = set of pairs (x1, v) reachable in exactly L steps (pure int!)
    p_verts = sorted(pins.keys())
    if not p_verts:
        return True
    reach = {(x, x) for x in p_verts}
    for L in range(2 * k + 1):
        for x1, v in reach:
            if v in pins:
                a, b = pins[x1], pins[v]
                if L < abs(a - b):
                    return False
                if L <= a + b and ((L - (a - b)) & 1) == 1:
                    return False
        if L < 2 * k:
            nxt = set()
            for x1, v in reach:
                for w in adj[v]:
                    nxt.add((x1, w))
            reach = nxt
    return True


def build_blowup(n, quants, edges, s_list, dom_size, pin_c=None):
    vmap = {}
    pins = {}
    p = len(s_list)
    for r in range(n):
        pref_len = sum(1 for sj in s_list if sj <= r)
        for pref in product(range(dom_size), repeat=pref_len):
            vid = len(vmap)
            vmap[(r, pref)] = vid
            if r in s_list:
                pins[vid] = pref[-1]
            elif pin_c is not None and quants[r] == "A":
                pins[vid] = pin_c
    ge = []
    for u, v in edges:
        pu = sum(1 for sj in s_list if sj <= u)
        pv = sum(1 for sj in s_list if sj <= v)
        for tau in product(range(dom_size), repeat=p):
            ge.append((vmap[(u, tau[:pu])], vmap[(v, tau[:pv])]))
    return len(vmap), ge, pins


def algo_p0k1(k, n, quants, edges, eqs):
    red = uf_elim(n, quants, edges, eqs)
    if red is None:
        return False
    n2, q2, e2 = red
    us = [i for i, q in enumerate(q2) if q == "A"]
    if not us:
        return True
    if len(us) == 1:
        subsets = [us]
    else:
        subsets = [[us[i], us[j]] for i in range(len(us)) for j in range(i + 1, len(us))]
    for s in subsets:
        nv, ge, pins = build_blowup(n2, q2, e2, s, k + 1, pin_c=None)
        if not csp_p0k1_walk_algo(k, nv, ge, pins):
            return False
    return True


def algo_k2(n, quants, edges, eqs):
    red = uf_elim(n, quants, edges, eqs)
    if red is None:
        return False
    n2, q2, e2 = red
    adj = [[] for _ in range(n2)]
    for u, v in e2:
        if u == v:
            return False
        adj[u].append(v)
        adj[v].append(u)
    # (a) no universal reachable from any strictly earlier variable
    for u in range(n2):
        if q2[u] == "A":
            comp = bfs_reach(adj, u)
            if any(z < u for z in comp):
                return False
    # (b) bipartite via G x K_2
    adj2 = [[] for _ in range(2 * n2)]
    for u, v in e2:
        adj2[2 * u].append(2 * v + 1)
        adj2[2 * v + 1].append(2 * u)
        adj2[2 * u + 1].append(2 * v)
        adj2[2 * v].append(2 * u + 1)
    for v in range(n2):
        if (2 * v + 1) in bfs_reach(adj2, 2 * v):
            return False
    return True


def algo_c011_c001(n, quants, edges, eqs):
    red = uf_elim(n, quants, edges, eqs)
    if red is None:
        return False
    _, q2, e2 = red
    return all(not (q2[u] == "A" and q2[v] == "A") for u, v in e2)


def algo_c0011(n, quants, edges, eqs):
    red = uf_elim(n, quants, edges, eqs)
    if red is None:
        return False
    n2, q2, e2 = red
    earlier_u = [set() for _ in range(n2)]
    for u, v in e2:
        if q2[u] == "A" and q2[v] == "A":
            return False
        if q2[u] == "E" and q2[v] == "A" and u < v:
            return False
        if q2[v] == "E" and q2[u] == "A" and v < u:
            return False
        if q2[u] == "A" and q2[v] == "E" and u < v:
            earlier_u[v].add(u)
        if q2[v] == "A" and q2[u] == "E" and v < u:
            earlier_u[u].add(v)
    return all(len(s) <= 1 for s in earlier_u)


def csp_c0111_algo(nv, ge, pins):
    eset = cycle_edges(4, {0, 1, 2})
    for u, v in ge:
        if u in pins and v in pins and (pins[u], pins[v]) not in eset:
            return False
    adj = [[] for _ in range(nv)]
    for u, v in ge:
        adj[u].append(v)
        if u != v:
            adj[v].append(u)
    r_set = {v for v in range(nv) if v not in pins and any(pins.get(w) == 3 for w in adj[v])}
    adj_r = {v: [w for w in adj[v] if w in r_set] for v in r_set}
    seen_all = set()
    for v in r_set:
        if v in seen_all:
            continue
        comp = bfs_reach(adj_r, v)
        seen_all |= comp
        has0 = any(pins.get(w) == 0 for x in comp for w in adj[x])
        has2 = any(pins.get(w) == 2 for x in comp for w in adj[x])
        if has0 and has2:
            return False
    return True


def algo_c0111(n, quants, edges, eqs):
    red = uf_elim(n, quants, edges, eqs)
    if red is None:
        return False
    n2, q2, e2 = red
    us = [i for i, q in enumerate(q2) if q == "A"]
    if len(us) <= 2:
        subsets = [us]
    else:
        subsets = [[us[i], us[j]] for i in range(len(us)) for j in range(i + 1, len(us))]
    for s in subsets:
        nv, ge, pins = build_blowup(n2, q2, e2, s, 4, pin_c=3)
        if not csp_c0111_algo(nv, ge, pins):
            return False
    return True


def check_algos_vs_exact():
    rng = random.Random(20261213)
    specs = [
        ("C001", 3, cycle_edges(3, {2}), algo_c011_c001, 160),
        ("C011", 3, cycle_edges(3, {1, 2}), algo_c011_c001, 160),
        ("C0000/K2", 2, {(0, 1), (1, 0)}, algo_k2, 160),
        ("C0011", 4, cycle_edges(4, {2, 3}), algo_c0011, 200),
        ("C0111", 4, cycle_edges(4, {0, 1, 2}), algo_c0111, 160),
        ("P01 (k=1)", 2, path_edges(1), lambda n, q, e, eq: algo_p0k1(1, n, q, e, eq), 160),
        ("P001 (k=2)", 3, path_edges(2), lambda n, q, e, eq: algo_p0k1(2, n, q, e, eq), 140),
        ("P0001 (k=3)", 4, path_edges(3), lambda n, q, e, eq: algo_p0k1(3, n, q, e, eq), 90),
    ]
    total = 0
    for name, ds, eset, algo, trials in specs:
        trues = 0
        for t in range(trials):
            n = rng.randint(1, 5)
            quants = [rng.choice(("A", "E")) for _ in range(n)]
            if t % 5 == 0 and n >= 3:
                quants = ["A", "A", "A"] + quants[3:]
            m_e = rng.randint(0, n + 2)
            edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(m_e)]
            m_eq = rng.randint(0, 2)
            eqs = [(rng.randrange(n), rng.randrange(n)) for _ in range(m_eq)]
            got = algo(n, quants, edges, eqs)
            exp = exact_qcsp(ds, eset, n, quants, edges, eqs)
            assert got == exp, f"{name} trial {t}: n={n} q={quants} e={edges} eq={eqs} got={got} exp={exp}"
            if got:
                trues += 1
        total += trials
        print(f"  QCSP-L {name}: {trials}/{trials} exact matches (TRUE={trues}) PASS")
    print(f"  Total randomized QCSP-L vs exact minimax: {total}/{total} PASS")


def main():
    print("1. C_0111 64-entry Hubie polymorphism:")
    check_c0111_poly()
    print("2. Lemma 3 majority polymorphism on P_{0^k 1} (k=1..6):")
    check_lemma3_pmaj()
    print("3. Lemma 6 & cycle surjective homomorphisms:")
    check_lemma6_and_reductions()
    print("4. Logspace decision algorithms vs exact minimax QCSP solver:")
    check_algos_vs_exact()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
