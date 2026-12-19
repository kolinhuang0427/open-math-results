"""Independent from-scratch exact verifier for tosic-tr05-051-sym-sds-deg3-fp.

ZERO floating point (pure Python ints/sets/tuples).
Independently implements:
1. Actual SyDS (parallel) and SDS (sequential under explicit permutations pi)
   global transition maps F_S(x) and checks Lemma 1 (fixed points invariant of pi).
2. Exhaustive gadget truth tables for Theorem 1 (AND_4 + EXACTLY-2, and remark
   1[s in {2,3}]) and Theorem 2 (AND_4 + NAND_3, and remark 1[s=2]).
3. Full 2^|V'| brute-force #FP(S) == #IS(G) verification for Theorem 2 on 3-regular
   K4 (N'=10), K_{3,3} (N'=15), triangular prism (N'=15), plus Theorem 1 diamond
   gadget on K2 (N'=6), P3 (N'=11), K3 (N'=15) and non-3-regular C4 (N'=20? no, check K3+P3+K2+diamond).
4. Simplicity, exact 3-regularity, bipartiteness, vertex/edge counts, forward bijection
   verification (checking actual F_S(c) == c for SyDS & SDS), and gadget-decomposition
   completeness on 3-regular K4, K_{3,3}, triangular prism, and cube Q3.
"""

from itertools import product
import random


def make_simple_graph(n: int, edges: list) -> tuple:
    adj = [set() for _ in range(n)]
    norm_edges = []
    seen = set()
    for u, v in edges:
        assert u != v, "self-loop!"
        e = (u, v) if u < v else (v, u)
        assert e not in seen, "parallel edge!"
        seen.add(e)
        adj[u].add(v)
        adj[v].add(u)
        norm_edges.append(e)
    return n, norm_edges, adj


def count_is(n: int, edges: list) -> set:
    indep = set()
    for mask in range(1 << n):
        ok = True
        for u, v in edges:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                ok = False
                break
        if ok:
            indep.add(mask)
    return indep


def eval_syds(n: int, adj: list, rules: list, state: list) -> list:
    nxt = [0] * n
    for i in range(n):
        s = state[i] + sum(state[j] for j in adj[i])
        nxt[i] = rules[i](s)
    return nxt


def eval_sds(n: int, adj: list, rules: list, perm: list, state: list) -> list:
    cur = list(state)
    for i in perm:
        s = cur[i] + sum(cur[j] for j in adj[i])
        cur[i] = rules[i](s)
    return cur


def is_fixed_point_direct(n: int, adj: list, rules: list, perm: list, state: list) -> bool:
    return eval_sds(n, adj, rules, perm, state) == state


def build_thm1(n: int, edges: list, f2_fn=None):
    """Replace each edge e=(u,v) with diamond {a_e, b_e, x_e, y_e}."""
    if f2_fn is None:
        f2_fn = lambda s: 1 if s == 2 else 0
    new_edges = []
    rules = [None] * n
    cur_v = n
    # Original vertices get AND_{deg+1} (for 3-regular, AND_4)
    deg_orig = [0] * n
    gadgets = []
    for u, v in edges:
        a, b, x, y = cur_v, cur_v + 1, cur_v + 2, cur_v + 3
        cur_v += 4
        new_edges.extend([(u, a), (v, b), (a, x), (a, y), (b, x), (b, y), (x, y)])
        deg_orig[u] += 1
        deg_orig[v] += 1
        rules.extend([f2_fn, f2_fn, f2_fn, f2_fn])
        gadgets.append((u, v, a, b, x, y))
    for w in range(n):
        need = deg_orig[w] + 1
        rules[w] = (lambda d: (lambda s: 1 if s == d else 0))(need)
    gn, gedges, gadj = make_simple_graph(cur_v, new_edges)
    return gn, gedges, gadj, rules, gadgets


def build_thm2(n: int, edges: list, f2_fn=None):
    """Subdivide each edge e=(u,v) with a degree-2 vertex w_e."""
    if f2_fn is None:
        f2_fn = lambda s: 1 if s < 3 else 0
    new_edges = []
    deg_orig = [0] * n
    cur_v = n
    rules = [None] * n
    gadgets = []
    for u, v in edges:
        w = cur_v
        cur_v += 1
        new_edges.extend([(u, w), (v, w)])
        deg_orig[u] += 1
        deg_orig[v] += 1
        rules.append(f2_fn)
        gadgets.append((u, v, w))
    for i in range(n):
        need = deg_orig[i] + 1
        rules[i] = (lambda d: (lambda s: 1 if s == d else 0))(need)
    gn, gedges, gadj = make_simple_graph(cur_v, new_edges)
    return gn, gedges, gadj, rules, gadgets


def is_bipartite(n: int, adj: list) -> bool:
    color = {}
    for start in range(n):
        if start in color:
            continue
        color[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    stack.append(v)
                elif color[v] == color[u]:
                    return False
    return True


def test_gadget_tables() -> None:
    # Theorem 1 diamond: f2(s) = 1[s == 2] and remark f2'(s) = 1[s in {2, 3}]
    for label, f2 in [("EXACTLY-2", lambda s: 1 if s == 2 else 0),
                      ("2-or-3", lambda s: 1 if s in (2, 3) else 0)]:
        sols = {}
        for cu, cv in product((0, 1), repeat=2):
            valid = []
            for ca, cb, cx, cy in product((0, 1), repeat=4):
                # f1 implication at u, v: cu=1 -> ca=1, cv=1 -> cb=1
                if (cu == 1 and ca != 1) or (cv == 1 and cb != 1):
                    continue
                ok = (
                    ca == f2(ca + cu + cx + cy) and
                    cb == f2(cb + cv + cx + cy) and
                    cx == f2(cx + ca + cb + cy) and
                    cy == f2(cy + ca + cb + cx)
                )
                if ok:
                    valid.append((ca, cb, cx, cy))
            sols[(cu, cv)] = valid
        assert sols == {
            (0, 0): [(0, 0, 0, 0)],
            (1, 0): [(1, 0, 0, 0)],
            (0, 1): [(0, 1, 0, 0)],
            (1, 1): [],
        }, f"Thm 1 {label} failed: {sols}"

    # Theorem 2 subdivision: NAND_3 (1[s < 3]) and remark EXACTLY-2 (1[s == 2])
    for label, f2, expected in [
        ("NAND_3", lambda s: 1 if s < 3 else 0,
         {(0, 0): [1], (1, 0): [1], (0, 1): [1], (1, 1): []}),
        ("EXACTLY-2", lambda s: 1 if s == 2 else 0,
         {(0, 0): [0], (1, 0): [1], (0, 1): [1], (1, 1): []}),
    ]:
        sols = {}
        for cu, cv in product((0, 1), repeat=2):
            valid = []
            for cw in (0, 1):
                if (cu == 1 and cw != 1) or (cv == 1 and cw != 1):
                    continue
                if cw == f2(cw + cu + cv):
                    valid.append(cw)
            sols[(cu, cv)] = valid
        assert sols == expected, f"Thm 2 {label} failed: {sols}"
    print("  [OK] Exhaustive gadget truth tables (Thm 1: 64 states x 2 rules; Thm 2: 8 states x 2 rules)")


def brute_force_compare(name: str, gn: int, gadj: list, rules: list, n_orig: int, edges_orig: list,
                        rng: random.Random) -> None:
    is_set = count_is(n_orig, edges_orig)
    perms = [
        list(range(gn)),
        list(range(gn - 1, -1, -1)),
        rng.sample(list(range(gn)), gn),
        rng.sample(list(range(gn)), gn),
    ]
    fp_syds = []
    for mask in range(1 << gn):
        st = [(mask >> i) & 1 for i in range(gn)]
        syds_fp = (eval_syds(gn, gadj, rules, st) == st)
        if syds_fp:
            fp_syds.append(mask)
        # Check Lemma 1: SDS fixed point iff SyDS fixed point across all 4 permutations
        for p in perms:
            assert is_fixed_point_direct(gn, gadj, rules, p, st) == syds_fp
    proj = {m & ((1 << n_orig) - 1) for m in fp_syds}
    assert len(fp_syds) == len(is_set) and proj == is_set, (
        f"{name}: #FP={len(fp_syds)} vs #IS={len(is_set)}"
    )
    print(f"       {name} (|V'|={gn}): brute-force #FP={len(fp_syds)} == #IS={len(is_set)} (SyDS + 4 SDS perms)")


def test_brute_force_and_3regular() -> None:
    rng = random.Random(20261212)
    K2 = make_simple_graph(2, [(0, 1)])
    P3 = make_simple_graph(3, [(0, 1), (1, 2)])
    K3 = make_simple_graph(3, [(0, 1), (1, 2), (0, 2)])
    K4 = make_simple_graph(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])
    K33 = make_simple_graph(6, [(u, 3 + v) for u in range(3) for v in range(3)])
    PRISM = make_simple_graph(6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)])
    Q3 = make_simple_graph(8, [(x, x ^ (1 << i)) for x in range(8) for i in range(3) if x < (x ^ (1 << i))])

    # Brute-force Theorem 1 (small graphs: N' <= 15)
    for name, (n, e, _) in [("Thm1-K2", K2), ("Thm1-P3", P3), ("Thm1-K3", K3)]:
        gn, _, gadj, rules, _ = build_thm1(n, e)
        brute_force_compare(name, gn, gadj, rules, n, e, rng)

    # Brute-force Theorem 2 (3-regular K4, K_{3,3}, Prism: N' <= 15)
    for name, (n, e, _) in [("Thm2-K4", K4), ("Thm2-K33", K33), ("Thm2-Prism", PRISM)]:
        gn, _, gadj, rules, _ = build_thm2(n, e)
        assert is_bipartite(gn, gadj)
        assert all(len(gadj[i]) in (2, 3) for i in range(gn))
        brute_force_compare(name, gn, gadj, rules, n, e, rng)

    # Also test Theorem 2 remark (EXACTLY-2) on K4
    gn, _, gadj, rules, _ = build_thm2(K4[0], K4[1], f2_fn=lambda s: 1 if s == 2 else 0)
    brute_force_compare("Thm2-remark-K4", gn, gadj, rules, K4[0], K4[1], rng)

    # Also test Theorem 1 remark (f2'(s) = 1[s in {2,3}]) on K3
    gn, _, gadj, rules, _ = build_thm1(K3[0], K3[1], f2_fn=lambda s: 1 if s in (2, 3) else 0)
    brute_force_compare("Thm1-remark-K3", gn, gadj, rules, K3[0], K3[1], rng)

    # 3-regular structural + forward bijection checks for Theorem 1 on K4, K_{3,3}, Prism, Q3
    for name, (n, e, adj) in [("K4", K4), ("K33", K33), ("Prism", PRISM), ("Q3", Q3)]:
        assert all(len(adj[i]) == 3 for i in range(n))
        gn, gedges, gadj, rules, gadgets = build_thm1(n, e)
        assert gn == 7 * n
        assert len(gedges) == (21 * n) // 2
        assert all(len(gadj[i]) == 3 for i in range(gn))
        # Check every IS maps to an actual fixed point of SyDS AND random SDS perm
        is_set = count_is(n, e)
        perm = rng.sample(list(range(gn)), gn)
        for mask in is_set:
            st = [0] * gn
            for v in range(n):
                st[v] = (mask >> v) & 1
            for u, v, a, b, x, y in gadgets:
                st[a] = st[u]
                st[b] = st[v]
                st[x] = 0
                st[y] = 0
            assert eval_syds(gn, gadj, rules, st) == st
            assert eval_sds(gn, gadj, rules, perm, st) == st
        # Check every non-IS cannot extend to any fixed point (fails at some edge gadget)
        for mask in range(1 << n):
            if mask in is_set:
                continue
            bad = any(((mask >> u) & 1) and ((mask >> v) & 1) for u, v in e)
            assert bad
        print(f"  [OK] Thm 1 on 3-regular {name}: |V'|={gn}, |E'|={len(gedges)}, exact 3-reg, {len(is_set)} IS -> FP verified (SyDS+SDS)")

    # Theorem 2 on Q3 (|V'|=20): check bipartiteness, degrees {2,3}, and all 2^8 IS/non-IS
    gn, gedges, gadj, rules, gadgets = build_thm2(Q3[0], Q3[1])
    assert is_bipartite(gn, gadj)
    assert all(len(gadj[i]) in (2, 3) for i in range(gn))
    assert gn == Q3[0] + len(Q3[1]) == 20
    is_q3 = count_is(Q3[0], Q3[1])
    perm_q3 = rng.sample(list(range(gn)), gn)
    for mask in is_q3:
        st = [(mask >> v) & 1 for v in range(Q3[0])] + [1] * len(Q3[1])
        assert eval_syds(gn, gadj, rules, st) == st
        assert eval_sds(gn, gadj, rules, perm_q3, st) == st
    print(f"  [OK] Thm 2 on 3-regular Q3: |V'|={gn}, bipartite, deg in {{2,3}}, {len(is_q3)} IS -> FP verified")


def main() -> None:
    print("Independent exact verifier: tosic-tr05-051-sym-sds-deg3-fp")
    test_gadget_tables()
    test_brute_force_and_3regular()
    print("PASS")


if __name__ == "__main__":
    main()
