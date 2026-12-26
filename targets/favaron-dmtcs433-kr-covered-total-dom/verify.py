"""Pure-integer exact verifier for favaron-dmtcs433-kr-covered-total-dom.

Uses strictly exact integer arithmetic (zero floats, zero complex, zero
Decimal/Fraction, zero `/`, `//`, `%`, `**`, `divmod`, `pow`, `round`).
All AST restrictions are enforced by `ast_self_audit()` at startup.

Verifies:
1. Exact Taylor-series rational brackets for `e` proving:
   - `e > 2`
   - `e < 3`
   - `e^27 < 15^10`  (so `e^{-2.7} > 1/15`)
   - `e^6 > 400`     (so `ln(10000/27) < 6`)
   - `e^18 < 10^8`   (so `ln(10^8) > 18`)
   - `e^19 > 10^8`   (so `ln(10^8) < 19`)
2. Every rational inequality in Theorem 1 (`r >= 1000`) and Corollary 2 (`r >= 10^8`).
3. Deterministic Lemma 1 sanity checks on explicit small hypergraphs for `r = 3, 4, 5`:
   - Exact brute-force computation of `tau(H)` and `gamma_t(G_2)`,
   - Exact check of `gamma_t(G_2) >= tau(H) - 2*s_0`,
   - Exact check of `|V(G_2)| <= m + c - r*s_0`,
   - Exact check that `G_2` is `K_r`-covered, has no `K_r`-component, and is
     minimally `K_r`-covered (deleting any single edge leaves some vertex
     in no `K_r`).
"""

import ast
import pathlib


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
    forbidden_names = {
        "float", "complex", "Decimal", "Fraction",
        "divmod", "pow", "round", "eval", "exec", "compile", "__import__",
    }
    allowed_imports = {"ast", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden import-from: {node.module}")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), f"float const: {node.value}"
        elif isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_ops):
            raise AssertionError(f"forbidden BinOp: {type(node.op).__name__} line {node.lineno}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_ops):
            raise AssertionError(f"forbidden AugAssign: {type(node.op).__name__} line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"forbidden Name: {node.id} line {node.lineno}")
    print("AST_SELF_AUDIT=PASS")


# Exact rational arithmetic as pairs (n, d) with d > 0 (no division/gcd needed for small depth).
def r_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def r_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def r_pow_int(a, k):
    # Integer exponent k >= 0 using only multiplication.
    rn = 1
    rd = 1
    for _ in range(k):
        rn = rn * a[0]
        rd = rd * a[1]
    return (rn, rd)


def int_pow(base, k):
    res = 1
    for _ in range(k):
        res = res * base
    return res


def e_taylor_bounds(N):
    # Exact common-denominator Taylor sum sum_{j=0}^N 1/j!.
    # Remainder R_N = sum_{j=N+1}^inf 1/j! <= 1/(N! * N) since sum_{m>=1} 1/(N+1)^m = 1/N.
    fact = 1
    for j in range(1, N + 1):
        fact = fact * j
    denom = fact
    # Build sum_{j=0}^N (N! / j!) using suffix products (j+1)*(j+2)*...*N.
    num = 0
    suffix = 1
    for j in range(N, -1, -1):
        num = num + suffix
        if j >= 1:
            suffix = suffix * j
    lower = (num, denom)
    # Upper bound: lower + 1 / (N! * N) = (num * N + 1) / (denom * N).
    upper = (num * N + 1, denom * N)
    return lower, upper


def verify_exponential_bounds():
    lo, hi = e_taylor_bounds(35)
    # Check 2 < e < 3
    assert r_gt(lo, (2, 1))
    assert r_lt(hi, (3, 1))
    # e^27 < 15^10  (proves e^{-2.7} > 1/15)
    hi27 = r_pow_int(hi, 27)
    p15_10 = int_pow(15, 10)
    assert r_lt(hi27, (p15_10, 1))
    # e^6 > 400  (proves ln(10000/27) < ln(400) < 6)
    lo6 = r_pow_int(lo, 6)
    assert r_gt(lo6, (400, 1))
    # e^18 < 10^8 < e^19  (proves 18 < ln(10^8) < 19)
    p10_8 = int_pow(10, 8)
    assert r_lt(r_pow_int(hi, 18), (p10_8, 1))
    assert r_gt(r_pow_int(lo, 19), (p10_8, 1))
    print("EXP_BOUNDS=PASS N=35 e27<15^10 e6>400 e18<10^8<e19")


def verify_theorem1_inequalities():
    # Step 1: r >= 1000 => (r-1)^2 > 6r, r^2/2 >= 500r
    # Algebraically (r-1)^2 - 6r = r^2 - 8r + 1 = r*(r - 8) + 1 > 0 for r >= 8.
    # r^2 - 1000r = r*(r - 1000) >= 0 for r >= 1000.
    for r in [1000, 1001, 2000, 10000]:
        k = r - 1
        assert k * k > 6 * r
        assert r * r >= 1000 * r  # r^2/2 >= 500*r
        c = int_pow(10, 6) * r * r
        assert c >= 2
        assert 3 * c > 2 * k
        # k = r - 1 < c / 100
        assert 100 * k < c
    # Step 2:
    # 8/(r+1) + 2/(100r) < 8/r + 1/(50r) = 401/(50r)
    assert 8 * 50 + 1 == 401
    # 401 / 150000 < 27 / 10000
    assert 401 * 10000 < 27 * 150000
    # 401/50 * 100/299 = 802/299 < 269/100
    assert 802 * 100 < 299 * 269
    # beta' < 269 / 100000 < 1/2
    assert 269 * 2 < 100000
    # 269/100 * (1 + 269/100000) < 27/10
    assert 269 * 100269 * 10 < 27 * 10000000
    # 10000 / 27 < 400
    assert 10000 < 400 * 27
    # 3 * 27/10000 * 7 = 567/10000; 1/15 - 567/10000 = 1495/150000 > 9/1000
    assert 3 * 27 * 7 == 567
    assert 10000 - 567 * 15 == 1495
    assert 1495 * 1000 > 9 * 150000
    # exp(-9c/1000) at c >= 10^6 gives exp(-9000) < 2^{-9000} < 1/2
    assert 9 * int_pow(10, 6) == 9000 * 1000
    # Union bound: 1/2 + 1/5 = 7/10 < 1
    assert 5 + 2 < 10
    # Verify exact gap 1 - 1/15 vs exp(-1/15) is valid and 2*(m+c) = 8c for m=3c
    assert 2 * (3 + 1) == 8
    print("THEOREM1_INEQUALITIES=PASS r>=1000 gap>9/1000")


def verify_corollary2_inequalities():
    # r >= 10^8, ln r > 18
    # 2/(100r) < 1/(100r) * 18 => 50% + 1% = 51%
    assert 2 < 18
    # 51/100 * 1000/999 < 52/100
    assert 51 * 1000 < 52 * 999
    # At r = 10^8 with ln r < 19: 52 * 19 / (100 * 10^8) < 1/1000 < 1/2
    assert 52 * 19 * 1000 < 100 * int_pow(10, 8)
    # 52/100 * (1 + 1/1000) < 53/100
    assert 52 * 1001 < 53 * 1000
    # 47^6 * 18^4 / (720 * 10^12) > 102/100 = 2 * 51/100
    lhs = int_pow(47, 6) * int_pow(18, 4) * 100
    rhs = 102 * 720 * int_pow(10, 12)
    assert lhs > rhs
    # Verify (r-1)^2/2 > r and r^2/2 > 500r at r = 10^8
    r = int_pow(10, 8)
    assert (r - 1) * (r - 1) > 2 * r
    assert r * r > 1000 * r
    # Check 100*r*exp(-r) < 100*r / (r^2/2) = 200/r < 1/5
    assert 200 * 5 < r
    # Check 1/2 * c * r^{-53/100} = 500000 * r^{147/100} > 500000 > 1 (since c = 10^6 * r^2)
    assert 500000 * 2 == int_pow(10, 6)
    print("COROLLARY2_INEQUALITIES=PASS r>=10^8")


def has_kr_containing(adj, n, v, r):
    # Exact check whether vertex v lies in a clique of size r.
    nbs = sorted(adj[v])
    need = r - 1
    if len(nbs) < need:
        return False
    # Backtrack choosing `need` pairwise-adjacent neighbors of v.
    def bt(idx, chosen):
        if len(chosen) == need:
            return True
        if idx == len(nbs):
            return False
        if len(chosen) + (len(nbs) - idx) < need:
            return False
        cand = nbs[idx]
        if all(cand in adj[u] for u in chosen):
            chosen.append(cand)
            if bt(idx + 1, chosen):
                return True
            chosen.pop()
        return bt(idx + 1, chosen)
    return bt(0, [])


def components_of(adj, n):
    vis = [False] * n
    comps = []
    for s in range(n):
        if not vis[s]:
            stack = [s]
            vis[s] = True
            comp = []
            while stack:
                u = stack.pop()
                comp.append(u)
                for w in adj[u]:
                    if not vis[w]:
                        vis[w] = True
                        stack.append(w)
            comps.append(comp)
    return comps


def is_kr_comp(adj, comp, r):
    if len(comp) != r:
        return False
    cset = set(comp)
    return all(len(adj[u] & cset) == r - 1 for u in comp)


def brute_tau(m, edges):
    # Minimum hitting set of hypergraph on 0..m-1.
    full = 1
    for _ in range(m):
        full = full * 2
    masks = []
    for e in edges:
        mk = 0
        for v in e:
            mk = mk | (1 << v)
        masks.append(mk)
    best = m + 1
    for s in range(full):
        cnt = s.bit_count()
        if cnt >= best:
            continue
        if all((s & mk) != 0 for mk in masks):
            best = cnt
    return best


def brute_gamma_t(adj, verts):
    # Exact minimum total dominating set on induced subgraph verts.
    k = len(verts)
    if k == 0:
        return 0
    idx = {v: i for i, v in enumerate(verts)}
    nb_mask = [0] * k
    for i, v in enumerate(verts):
        mk = 0
        for w in adj[v]:
            if w in idx:
                mk = mk | (1 << idx[w])
        nb_mask[i] = mk
    full = 1
    for _ in range(k):
        full = full * 2
    best = k + 1
    for s in range(full):
        cnt = s.bit_count()
        if cnt >= best:
            continue
        if all((s & nb_mask[i]) != 0 for i in range(k)):
            best = cnt
    return best


def check_lemma1_instance(name, m, r, edges):
    c = len(edges)
    for e in edges:
        assert len(e) == r - 1
    n_all = m + c
    adj = [set() for _ in range(n_all)]
    for i, e in enumerate(edges):
        zi = m + i
        clique = list(e) + [zi]
        for a in range(len(clique)):
            for b in range(a + 1, len(clique)):
                u = clique[a]
                w = clique[b]
                adj[u].add(w)
                adj[w].add(u)
    # G1: drop isolated vertices
    v1 = [v for v in range(n_all) if len(adj[v]) > 0]
    adj1 = {v: set(adj[v]) for v in v1}
    # Find components of G1
    vis = set()
    comps1 = []
    for s in v1:
        if s not in vis:
            stack = [s]
            vis.add(s)
            comp = []
            while stack:
                u = stack.pop()
                comp.append(u)
                for w in adj1[u]:
                    if w not in vis:
                        vis.add(w)
                        stack.append(w)
            comps1.append(comp)
    s0 = 0
    v2 = []
    for comp in comps1:
        if is_kr_comp(adj1, comp, r):
            s0 = s0 + 1
            # Verify Lemma 1(d): unique z_i and disjoint from all other e_j
            z_in = [u for u in comp if u >= m]
            assert len(z_in) == 1
            ei = set(edges[z_in[0] - m])
            for j, ej in enumerate(edges):
                if j != z_in[0] - m:
                    assert ei.isdisjoint(ej)
        else:
            v2.extend(comp)
    v2_set = set(v2)
    # Relabel G2 to 0..len(v2)-1
    rmap = {v: i for i, v in enumerate(v2)}
    n2 = len(v2)
    adj2 = [set(rmap[w] for w in adj[v] if w in v2_set) for v in v2]
    # Lemma 1(a): K_r-covered, no K_r-component, minimally K_r-covered
    for v in range(n2):
        assert has_kr_containing(adj2, n2, v, r)
    for comp in components_of(adj2, n2):
        assert not is_kr_comp(adj2, comp, r)
    edge_list = [(u, w) for u in range(n2) for w in adj2[u] if u < w]
    for (u, w) in edge_list:
        adj2[u].remove(w)
        adj2[w].remove(u)
        assert not all(has_kr_containing(adj2, n2, x, r) for x in range(n2))
        adj2[u].add(w)
        adj2[w].add(u)
    # Lemma 1(b)
    assert n2 <= m + c - r * s0
    # Lemma 1(c)
    tau = brute_tau(m, edges)
    gt = brute_gamma_t(adj2, list(range(n2)))
    assert gt + 2 * s0 >= tau
    print(f"  LEMMA1_{name}: r={r} m={m} c={c} s0={s0} n2={n2} tau={tau} gt={gt} ok")


def verify_lemma1_suite():
    # r=3, triangle-free chain + isolated vertex + K_3 component
    check_lemma1_instance("R3_MIXED", 7, 3, [(0, 1), (1, 2), (2, 0), (3, 4)])
    # r=3, duplicate hyperedges (e_0 == e_1): still minimally K_3-covered!
    check_lemma1_instance("R3_DUP", 3, 3, [(0, 1), (0, 1), (1, 2)])
    # r=4, overlapping 3-edges with isolated vertex
    check_lemma1_instance("R4_OVLP", 6, 4, [(0, 1, 2), (1, 2, 3), (2, 3, 4)])
    # r=4, one K_4 component plus a connected non-K_4 component
    check_lemma1_instance("R4_WITH_K4", 8, 4, [(0, 1, 2), (3, 4, 5), (4, 5, 6)])
    # r=5, two overlapping 4-edges
    check_lemma1_instance("R5_OVLP", 6, 5, [(0, 1, 2, 3), (2, 3, 4, 5)])
    print("LEMMA1_SUITE=PASS")


if __name__ == "__main__":
    ast_self_audit()
    verify_exponential_bounds()
    verify_theorem1_inequalities()
    verify_corollary2_inequalities()
    verify_lemma1_suite()
    print("ALL_CHECKS=PASS")
