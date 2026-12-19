"""Independent pure-integer verifier (check-5) for targets/okamoto-2008-forest-counting/.

Written strictly from TARGET.md and PROOF.md BEFORE reading the author's verify.py.
Uses pure Python int arithmetic only (zero float, zero complex, zero ast.Div).
"""

import ast
import inspect
import itertools
import random
import time


# ---------------------------------------------------------------------------
# 0. Self-AST audit: pure int only (zero float, complex, ast.Div)
# ---------------------------------------------------------------------------

def audit_no_float_or_div(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=filepath)
    violations = []
    banned_names = {"float", "complex", "Fraction", "Decimal", "truediv"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            violations.append((node.lineno, f"banned literal {node.value!r}"))
        elif isinstance(node, ast.Div):
            violations.append((node.lineno, "banned ast.Div"))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            violations.append((node.lineno, "banned /="))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            violations.append((node.lineno, f"banned name {node.id}"))
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            violations.append((node.lineno, f"banned attr {node.attr}"))
    if violations:
        raise AssertionError(f"AST purity audit failed: {violations}")
    return True


# ---------------------------------------------------------------------------
# 1. Exact integer linear algebra & graph/forest helpers
# ---------------------------------------------------------------------------

def bareiss_det(matrix):
    """Exact integer determinant via fraction-free Bareiss elimination."""
    n = len(matrix)
    if n == 0:
        return 1
    m = [list(row) for row in matrix]
    sign = 1
    prev_pivot = 1
    for k in range(n):
        if m[k][k] == 0:
            swap = -1
            for r in range(k + 1, n):
                if m[r][k] != 0:
                    swap = r
                    break
            if swap == -1:
                return 0
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        pivot = m[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = m[i][j] * pivot - m[i][k] * m[k][j]
                assert num % prev_pivot == 0, "Bareiss exact division failed"
                m[i][j] = num // prev_pivot
            m[i][k] = 0
        prev_pivot = pivot
    return sign * m[n - 1][n - 1]


def exact_matrix_rank_int(matrix):
    """Exact rank over Q using fraction-free elimination (pure int)."""
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    cols = len(matrix[0])
    m = [list(row) for row in matrix]
    r = 0
    prev_pivot = 1
    for c in range(cols):
        if r == rows:
            break
        pivot_row = -1
        for i in range(r, rows):
            if m[i][c] != 0:
                pivot_row = i
                break
        if pivot_row == -1:
            continue
        if pivot_row != r:
            m[r], m[pivot_row] = m[pivot_row], m[r]
        pivot = m[r][c]
        for i in range(r + 1, rows):
            for j in range(c + 1, cols):
                num = m[i][j] * pivot - m[i][c] * m[r][j]
                assert num % prev_pivot == 0
                m[i][j] = num // prev_pivot
            m[i][c] = 0
        prev_pivot = pivot
        r += 1
    return r


def laplacian_matrix(n, edges, weights=None):
    """Build weighted Laplacian for multigraph (allows loops and parallel edges)."""
    mat = [[0] * n for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        w = 1 if weights is None else weights[idx]
        if u == v:
            continue
        mat[u][u] += w
        mat[v][v] += w
        mat[u][v] -= w
        mat[v][u] -= w
    return mat


def principal_submatrix(mat, keep_indices):
    return [[mat[i][j] for j in keep_indices] for i in keep_indices]


def components_of_subset(n, edges, mask):
    """Return list of component vertex lists for edge subset represented by bitmask."""
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    edge_count = 0
    for idx, (u, v) in enumerate(edges):
        if (mask >> idx) & 1:
            edge_count += 1
            ru = find(u)
            rv = find(v)
            if ru != rv:
                parent[ru] = rv
    groups = {}
    for v in range(n):
        rv = find(v)
        groups.setdefault(rv, []).append(v)
    return list(groups.values()), edge_count


def is_acyclic_components(n, edges, mask):
    """Return (is_acyclic, comp_sizes, edge_count) using c(A) + |A| - n == 0."""
    comps, ec = components_of_subset(n, edges, mask)
    nullity = len(comps) + ec - n
    assert nullity >= 0
    return (nullity == 0), [len(c) for c in comps], ec


def forest_poly_bruteforce_all_subsets(n, edges):
    """Enumerate ALL 2^|E| edge subsets; return exact P_G(w, u) as dict {(dw, du): coeff}."""
    m = len(edges)
    # Use component-size multiset grouping so bivariate poly expansion is fast
    comp_hist = {}
    edge_dist = [0] * n
    for mask in range(1 << m):
        # Fast union-find with early cycle break
        parent = list(range(n))
        acyclic = True
        ec = 0
        tmp = mask
        while tmp:
            lsb = tmp & -tmp
            idx = lsb.bit_length() - 1
            tmp ^= lsb
            u, v = edges[idx]
            if u == v:
                acyclic = False
                break
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u == v:
                acyclic = False
                break
            parent[u] = v
            ec += 1
        if not acyclic:
            continue
        sizes = {}
        for v in range(n):
            rv = v
            while parent[rv] != rv:
                rv = parent[rv]
            sizes[rv] = sizes.get(rv, 0) + 1
        key = (ec, tuple(sorted(sizes.values())))
        comp_hist[key] = comp_hist.get(key, 0) + 1
        edge_dist[ec] += 1

    poly = {}
    for (ec, sz_tuple), mult in comp_hist.items():
        upoly = [1]
        for s in sz_tuple:
            nxt = [0] * (len(upoly) + 1)
            for i, c in enumerate(upoly):
                nxt[i] += c
                nxt[i + 1] += c * s
            upoly = nxt
        for du, c in enumerate(upoly):
            if c:
                poly[(ec, du)] = poly.get((ec, du), 0) + mult * c
    return poly, edge_dist


def forest_poly_backtrack(n, edges, limit=None):
    """Exact acyclic-subset backtracking over ALL forests in G.
    Returns (P_G dict {(dw, du): coeff}, edge_dist list).
    """
    m = len(edges)
    parent = list(range(n))
    size = [1] * n
    comp_hist = {}
    edge_dist = [0] * n
    visited_forests = [0]

    def dfs(idx, ec):
        if limit is not None and visited_forests[0] > limit:
            return
        if idx == m:
            visited_forests[0] += 1
            sz = tuple(sorted(size[i] for i in range(n) if parent[i] == i))
            key = (ec, sz)
            comp_hist[key] = comp_hist.get(key, 0) + 1
            edge_dist[ec] += 1
            return
        # Branch 1: skip edge idx
        dfs(idx + 1, ec)
        # Branch 2: take edge idx if acyclic
        u, v = edges[idx]
        ru = u
        while parent[ru] != ru:
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            dfs(idx + 1, ec + 1)
            size[ru] -= size[rv]
            parent[rv] = rv

    dfs(0, 0)
    if limit is not None and visited_forests[0] > limit:
        return None, None

    poly = {}
    for (ec, sz_tuple), mult in comp_hist.items():
        upoly = [1]
        for s in sz_tuple:
            nxt = [0] * (len(upoly) + 1)
            for i, c in enumerate(upoly):
                nxt[i] += c
                nxt[i + 1] += c * s
            upoly = nxt
        for du, c in enumerate(upoly):
            if c:
                poly[(ec, du)] = poly.get((ec, du), 0) + mult * c
    return poly, edge_dist


def eval_biv_at_w(biv_poly, w):
    """Evaluate {(dw, du): coeff} at fixed integer w -> list of coeffs in u."""
    if not biv_poly:
        return [0]
    max_u = max(du for (_, du) in biv_poly)
    res = [0] * (max_u + 1)
    for (dw, du), c in biv_poly.items():
        res[du] += c * (w ** dw)
    return res


def trim_biv(p):
    return {k: v for k, v in p.items() if v != 0}


def biv_add(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) + v
        if nv:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def biv_sub(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) - v
        if nv:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def biv_mul(a, b):
    res = {}
    for (dw1, du1), c1 in a.items():
        for (dw2, du2), c2 in b.items():
            k = (dw1 + dw2, du1 + du2)
            res[k] = res.get(k, 0) + c1 * c2
    return trim_biv(res)


def biv_shift_u_by_w_times_c(p, c, binom):
    """Replace u -> x + c*w in bivariate poly {(dw, du): coeff}."""
    res = {}
    for (dw, du), coeff in p.items():
        cpow = 1
        for j in range(du, -1, -1):
            # coeff * C(du, j) * x^j * (c*w)^(du - j) * w^dw
            term = coeff * binom[du][j] * cpow
            k = (dw + (du - j), j)
            res[k] = res.get(k, 0) + term
            cpow *= c
    return trim_biv(res)


def biv_div_deriv_u(p, m, binom):
    """Compute (1/m!) * d^m/du^m of bivariate poly p."""
    res = {}
    for (dw, du), coeff in p.items():
        if du >= m:
            k = (dw, du - m)
            res[k] = res.get(k, 0) + coeff * binom[du][m]
    return trim_biv(res)


def biv_companion_H(p, n):
    """Compute H(w, u) = (n * P(w, u) - d_u P(w, u)) / u symbolically in Z[w, u]."""
    # Check constant term in u of n*P - d_u P is 0
    ws = {dw for (dw, _) in p}
    for dw in ws:
        assert n * p.get((dw, 0), 0) - p.get((dw, 1), 0) == 0
    res = {}
    max_u = max((du for (_, du) in p), default=0)
    for dw in ws:
        for r in range(max_u):
            val = n * p.get((dw, r + 1), 0) - (r + 2) * p.get((dw, r + 2), 0)
            if val:
                res[(dw, r)] = val
    return res


def biv_weyl_pairing(A, B, n1, n2, binom, fact):
    """Compute E_w(A, B; x + w*n2, x + w*n1) symbolically in Z[w, x]."""
    sA = biv_shift_u_by_w_times_c(A, n2, binom)
    sB = biv_shift_u_by_w_times_c(B, n1, binom)
    degA = max((du for (_, du) in sA), default=0)
    degB = max((du for (_, du) in sB), default=0)
    acc = {}
    for m in range(min(degA, degB) + 1):
        tA = biv_div_deriv_u(sA, m, binom)
        tB = biv_div_deriv_u(sB, m, binom)
        prod = biv_mul(tA, tB)
        scale = ((-1) ** m) * fact[m]
        term = {(dw + m, du): c * scale for (dw, du), c in prod.items()}
        acc = biv_add(acc, term)
    return acc


def biv_join_formula(P1, n1, P2, n2, binom, fact):
    """Theorem 1 Part 2 symbolically in Z[w, x]."""
    H1 = biv_companion_H(P1, n1)
    H2 = biv_companion_H(P2, n2)
    t1 = biv_weyl_pairing(P1, P2, n1, n2, binom, fact)
    t2_raw = biv_weyl_pairing(H1, H2, n1, n2, binom, fact)
    t2 = {(dw + 2, du): c for (dw, du), c in t2_raw.items()}
    return biv_sub(t1, t2)


def make_binom_fact(N):
    binom = [[0] * (N + 1) for _ in range(N + 1)]
    for i in range(N + 1):
        binom[i][0] = 1
        for j in range(1, i + 1):
            binom[i][j] = binom[i - 1][j - 1] + binom[i - 1][j]
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i
    return binom, fact


# ---------------------------------------------------------------------------
# 2. Univariate EvalForestPoly + Newton/Stirling (from PROOF.md §4.1–4.2)
# ---------------------------------------------------------------------------

def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] += ai * bj
    return res


def eval_forest_poly_cotree(cotree, w, binom, fact, stats=None):
    """Cotree node is ('L', None) or ('U', left, right) or ('J', left, right).
    Returns (coeffs_of_P_in_u, n_vertices).
    """
    kind = cotree[0]
    if kind == "L":
        p = [1, 1]
        if stats is not None:
            stats["max_P"] = max(stats["max_P"], 1)
        return p, 1
    _, left, right = cotree
    pL, n1 = eval_forest_poly_cotree(left, w, binom, fact, stats)
    pR, n2 = eval_forest_poly_cotree(right, w, binom, fact, stats)
    if kind == "U":
        p = poly_mul(pL, pR)
        if stats is not None:
            stats["max_P"] = max(stats["max_P"], max(abs(x) for x in p))
        return p, n1 + n2
    assert kind == "J"
    # Companion polynomials H_L, H_R
    assert n1 * pL[0] - (pL[1] if len(pL) > 1 else 0) == 0
    assert n2 * pR[0] - (pR[1] if len(pR) > 1 else 0) == 0
    hL = [n1 * pL[r + 1] - (r + 2) * (pL[r + 2] if r + 2 < len(pL) else 0) for r in range(n1)]
    hR = [n2 * pR[r + 1] - (r + 2) * (pR[r + 2] if r + 2 < len(pR) else 0) for r in range(n2)]
    if stats is not None:
        stats["max_H_ratio"] = max(
            stats["max_H_ratio"],
            *(abs(x) for x in hL),
        )
        mL = max(abs(x) for x in pL)
        mR = max(abs(x) for x in pR)
        assert max(abs(x) for x in hL) <= (n1 + 1) * mL
        assert max(abs(x) for x in hR) <= (n2 + 1) * mR

    def shift_and_div_derivs(A, c):
        d = len(A) - 1
        cpows = [1] * (d + 1)
        for i in range(1, d + 1):
            cpows[i] = cpows[i - 1] * c
        S = [0] * (d + 1)
        for j in range(d + 1):
            acc = 0
            for r in range(j, d + 1):
                acc += binom[r][j] * cpows[r - j] * A[r]
            S[j] = acc
        if stats is not None and d >= 0:
            maxA = max(abs(x) for x in A)
            bound = (1 << max(d, 1)) * (max(c, 1) ** d) * maxA
            if d == 0:
                bound = maxA
            assert all(abs(sj) <= bound for sj in S)
        Ts = []
        for m in range(d + 1):
            Tm = [binom[j][m] * S[j] for j in range(m, d + 1)]
            Ts.append(Tm)
        return Ts

    def weyl(A, B, c1, c2):
        TA = shift_and_div_derivs(A, c1)
        TB = shift_and_div_derivs(B, c2)
        deg_out = (len(A) - 1) + (len(B) - 1)
        out = [0] * (deg_out + 1)
        wpow = 1
        for m in range(min(len(TA), len(TB))):
            prod = poly_mul(TA[m], TB[m])
            scale = ((-1) ** m) * wpow * fact[m]
            for i, val in enumerate(prod):
                out[i] += scale * val
            wpow *= w
        return out

    eP = weyl(pL, pR, w * n2, w * n1)
    eH = weyl(hL, hR, w * n2, w * n1)
    deg = n1 + n2
    out = [0] * (deg + 1)
    for i, val in enumerate(eP):
        out[i] += val
    w2 = w * w
    for i, val in enumerate(eH):
        out[i] -= w2 * val
    if stats is not None:
        stats["max_P"] = max(stats["max_P"], max(abs(x) for x in out))
        nv = n1 + n2
        bound_P = ((nv + 1) ** (nv - 1)) * (max(w, 1) ** max(nv - 1, 0)) * (1 << nv)
        assert all(0 <= x <= bound_P for x in out), f"P bound failed: nv={nv}, w={w}, out={out}"
        bound_2n2 = (2 * nv * nv) ** nv
        assert all(x <= bound_2n2 for x in out), f"(2n^2)^n bound failed at nv={nv}, w={w}"
    return out, deg


def cograph_forest_dist(cotree, n, binom, fact, check_bounds=False):
    """Algorithm from PROOF.md §4.2: pure integer Newton/Stirling interpolation."""
    stats = {"max_P": 0, "max_H_ratio": 0} if check_bounds else None
    ys = [1]  # F_G(0) = 1
    for w in range(1, n):
        pw, nv = eval_forest_poly_cotree(cotree, w, binom, fact, stats)
        assert nv == n
        ys.append(pw[0])

    # Forward differences Delta^k y_0 and exact division by k!
    cs = []
    for k in range(n):
        dk = 0
        for i in range(k + 1):
            sign = 1 if (k - i) % 2 == 0 else -1
            dk += sign * binom[k][i] * ys[i]
        assert dk % fact[k] == 0, f"Delta^{k} y_0 not divisible by {k}!"
        if check_bounds:
            bound_d = (1 << n) * ((2 * n * n) ** n)
            assert abs(dk) <= bound_d
        cs.append(dk // fact[k])

    # Signed Stirling numbers of the first kind s(k, j)
    stirl = [[0] * n for _ in range(n)]
    stirl[0][0] = 1
    for k in range(1, n):
        for j in range(1, k + 1):
            stirl[k][j] = stirl[k - 1][j - 1] - (k - 1) * stirl[k - 1][j]
        if check_bounds:
            assert all(abs(stirl[k][j]) <= fact[k] for j in range(k + 1))

    f = []
    for j in range(n):
        fj = sum(cs[k] * stirl[k][j] for k in range(j, n))
        f.append(fj)
    return f, ys


# ---------------------------------------------------------------------------
# 3. Graph & cotree utilities
# ---------------------------------------------------------------------------

def join_graphs(n1, e1, n2, e2):
    edges = list(e1) + [(u + n1, v + n1) for (u, v) in e2]
    for u in range(n1):
        for v in range(n2):
            edges.append((u, n1 + v))
    return n1 + n2, edges


def disjoint_union(n1, e1, n2, e2):
    edges = list(e1) + [(u + n1, v + n1) for (u, v) in e2]
    return n1 + n2, edges


def graph_from_cotree(cotree):
    """Build concrete graph (n, edges) from binary cotree."""
    if cotree[0] == "L":
        return 1, []
    kind, left, right = cotree
    n1, e1 = graph_from_cotree(left)
    n2, e2 = graph_from_cotree(right)
    if kind == "U":
        return disjoint_union(n1, e1, n2, e2)
    return join_graphs(n1, e1, n2, e2)


def connected_components_adj(verts, adj):
    seen = set()
    comps = []
    vset = set(verts)
    for start in verts:
        if start in seen:
            continue
        stack = [start]
        seen.add(start)
        comp = []
        while stack:
            u = stack.pop()
            comp.append(u)
            for v in adj[u]:
                if v in vset and v not in seen:
                    seen.add(v)
                    stack.append(v)
        comps.append(comp)
    return comps


def binarize_cotree(label, children, rng=None):
    assert len(children) >= 2
    items = list(children)
    if rng is not None:
        rng.shuffle(items)
    if len(items) == 2:
        return (label, items[0], items[1])
    if rng is not None:
        split = rng.randint(1, len(items) - 1)
    else:
        split = 1
    left = items[0] if split == 1 else binarize_cotree(label, items[:split], rng)
    right = items[split] if len(items) - split == 1 else binarize_cotree(label, items[split:], rng)
    return (label, left, right)


def build_cotree_from_graph(n, edges, rng=None):
    """Independent self-contained cotree decomposition via G / complement(G)."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    def rec(verts):
        if len(verts) == 1:
            return ("L", None)
        comps = connected_components_adj(verts, adj)
        if len(comps) > 1:
            kids = [rec(c) for c in comps]
            return binarize_cotree("U", kids, rng)
        vset = set(verts)
        comp_adj = {u: vset - adj[u] - {u} for u in verts}
        ccomps = connected_components_adj(verts, comp_adj)
        if len(ccomps) <= 1:
            raise ValueError("Graph is not a cograph")
        kids = [rec(c) for c in ccomps]
        return binarize_cotree("J", kids, rng)

    return rec(list(range(n)))


def permute_graph(n, edges, perm):
    new_edges = []
    for u, v in edges:
        a, b = perm[u], perm[v]
        if a > b:
            a, b = b, a
        new_edges.append((a, b))
    new_edges.sort()
    return n, new_edges


def count_components(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return connected_components_adj(list(range(n)), adj)


def all_noniso_cographs(max_n):
    """Generate ALL non-isomorphic cographs up to max_n via canonical unbinarized cotrees."""
    # conn[k] = list of canonical connected cotrees on k vertices
    # disc[k] = list of canonical disconnected cotrees on k vertices
    conn = {1: [("L",)]}
    disc = {1: []}

    def multiset_partitions(pool, target, min_parts):
        # pool is list of (size, idx, tree) sorted; generate non-decreasing index multisets summing to target
        out = []

        def bt(start, rem, chosen):
            if rem == 0:
                if len(chosen) >= min_parts:
                    out.append(tuple(chosen))
                return
            for i in range(start, len(pool)):
                sz = pool[i][0]
                if sz > rem:
                    break
                chosen.append(pool[i][1])
                bt(i, rem - sz, chosen)
                chosen.pop()

        bt(0, target, [])
        return out

    for k in range(2, max_n + 1):
        pool_conn = []
        for s in range(1, k):
            for t in conn[s]:
                pool_conn.append((s, t))
        disc[k] = [("U", kids) for kids in multiset_partitions(pool_conn, k, 2)]

        pool_disc_or_leaf = [(1, ("L",))]
        for s in range(2, k):
            for t in disc[s]:
                pool_disc_or_leaf.append((s, t))
        conn[k] = [("J", kids) for kids in multiset_partitions(pool_disc_or_leaf, k, 2)]

    all_trees = {}
    for k in range(1, max_n + 1):
        all_trees[k] = conn[k] + disc[k]
    return all_trees


def binarize_canonical(tree):
    if tree[0] == "L":
        return ("L", None)
    kind, kids = tree
    bkids = [binarize_canonical(c) for c in kids]
    cur = bkids[0]
    for nxt in bkids[1:]:
        cur = (kind, cur, nxt)
    return cur


def count_small_subgraphs_34(n, edges):
    """Exact counts of triangles and C_4 subgraphs in a simple graph."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    tri = 0
    for u in range(n):
        for v in adj[u]:
            if v > u:
                tri += sum(1 for w in (adj[u] & adj[v]) if w > v)
    # Count 4-cycles: each C_4 has 2 pairs of opposite vertices; each pair has >=2 common neighbors
    c4_double = 0
    for u in range(n):
        for v in range(u + 1, n):
            cn = len(adj[u] & adj[v])
            if cn >= 2:
                c4_double += cn * (cn - 1) // 2
    assert c4_double % 2 == 0
    c4 = c4_double // 2
    return tri, c4


# ---------------------------------------------------------------------------
# 4. Individual verification suites
# ---------------------------------------------------------------------------

def test_tutte_y1_definition():
    """Verify T_G(x, 1) = (x - 1)^{n - c(G)} F_G((x - 1)^{-1}) directly from 2^|E| subsets."""
    graphs = [
        ("K1", 1, []),
        ("K2", 2, [(0, 1)]),
        ("K2bar", 2, []),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K3+K2", 5, [(0, 1), (1, 2), (0, 2), (3, 4)]),
        ("K4", 4, list(itertools.combinations(range(4), 2))),
        ("diamond", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
    ]
    for name, n, edges in graphs:
        m = len(edges)
        cg = len(count_components(n, edges))
        # Compute T_G(x, 1) in basis t = (x - 1)
        tutte_t = {}
        f_dist = [0] * n
        for mask in range(1 << m):
            comps, ec = components_of_subset(n, edges, mask)
            nullity = len(comps) + ec - n
            assert nullity >= 0
            if nullity == 0:
                deg_t = len(comps) - cg
                tutte_t[deg_t] = tutte_t.get(deg_t, 0) + 1
                f_dist[ec] += 1
        for j in range(n - cg + 1):
            assert tutte_t.get(n - cg - j, 0) == f_dist[j], f"Tutte mismatch on {name}"
        for j in range(n - cg + 1, n):
            assert f_dist[j] == 0
        assert sum(tutte_t.values()) == sum(f_dist)
    print(f"[PASS] Check 1: Tutte T_G(x, 1) raw 2^|E| definition ({len(graphs)} graphs)")


def test_lemma1_multigraph():
    """Verify Lemma 1 on weighted multigraphs with parallel edges, loops, and disconnectedness."""
    cases = [
        # (n, edges, weights)
        (3, [(0, 1), (0, 1), (1, 2), (0, 0)], [3, 5, 7, 11]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (0, 1), (2, 2)], [2, 3, 5, 7, 11, 13, 17]),
        (4, [(0, 1), (0, 1), (2, 3)], [4, 9, 6]),  # disconnected
    ]
    checked = 0
    for n, edges, weights in cases:
        L = laplacian_matrix(n, edges, weights)
        m = len(edges)
        for r in range(1, n + 1):
            for U in itertools.combinations(range(n), r):
                Uset = set(U)
                Uc = [v for v in range(n) if v not in Uset]
                det_val = bareiss_det(principal_submatrix(L, Uc))
                # Brute-force over ALL 2^m edge subsets
                bf = 0
                for mask in range(1 << m):
                    comps, ec = components_of_subset(n, edges, mask)
                    if len(comps) + ec - n != 0:
                        continue
                    ok = True
                    for c in comps:
                        if sum(1 for v in c if v in Uset) != 1:
                            ok = False
                            break
                    if ok:
                        prod_w = 1
                        for idx in range(m):
                            if (mask >> idx) & 1:
                                prod_w *= weights[idx]
                        bf += prod_w
                assert det_val == bf, f"Lemma 1 mismatch: U={U}, det={det_val}, bf={bf}"
                checked += 1
    print(f"[PASS] Check 2: Lemma 1 Weighted All-Minors Matrix-Tree ({checked} (H, U) cases)")


def all_bipartite_matchings(k, ell):
    """Return list of matchings, each a list of (i, j) pairs with i in [k], j in [ell]."""
    out = []

    def bt(i, used_j, cur):
        if i == k:
            out.append(tuple(cur))
            return
        bt(i + 1, used_j, cur)
        for j in range(ell):
            if not ((used_j >> j) & 1):
                cur.append((i, j))
                bt(i + 1, used_j | (1 << j), cur)
                cur.pop()

    bt(0, 0, [])
    return out


def test_lemma2_contracted_minors():
    """Verify Lemma 2(1)-(2) and inner forest sum matching det(L_w[S1^c, S2^c])."""
    configs = [
        (1, 1, [3], [5], 2, True),
        (1, 2, [4], [2, 3], 1, True),
        (2, 2, [2, 5], [3, 4], 2, True),
        (2, 3, [1, 3], [2, 4, 5], 3, True),
        (2, 2, [3, 7], [2, 5], 0, False),  # check w = 0 Schur identity too
        (3, 3, [1, 2, 4], [3, 1, 5], 2, False),
    ]
    checked_pairs = 0
    checked_forest_sums = 0
    for k, ell, a, b, w, check_bf in configs:
        n1, n2 = sum(a), sum(b)
        verts = k + ell
        edges = [(i, k + j) for i in range(k) for j in range(ell)]
        weights = [w * a[i] * b[j] for i in range(k) for j in range(ell)]
        Lw = laplacian_matrix(verts, edges, weights)
        matchings = all_bipartite_matchings(k, ell)
        for M in matchings:
            Im = {i for (i, _) in M}
            Jm = {j for (_, j) in M}
            avail_L = [i for i in range(k) if i not in Im]
            avail_R = [j for j in range(ell) if j not in Jm]
            # Contract M into super-vertices (keep uncontracted + one per edge in M)
            vmap = {}
            nxt_v = 0
            for i in range(k):
                if i not in Im:
                    vmap[i] = nxt_v
                    nxt_v += 1
            for j in range(ell):
                if j not in Jm:
                    vmap[k + j] = nxt_v
                    nxt_v += 1
            m_verts = []
            for (i, j) in M:
                vmap[i] = nxt_v
                vmap[k + j] = nxt_v
                m_verts.append(nxt_v)
                nxt_v += 1
            M_set = set(M)
            c_edges = []
            c_weights = []
            for i in range(k):
                for j in range(ell):
                    if (i, j) not in M_set:
                        c_edges.append((vmap[i], vmap[k + j]))
                        c_weights.append(w * a[i] * b[j])
            Lc = laplacian_matrix(nxt_v, c_edges, c_weights)

            for r1_mask in range(1 << len(avail_L)):
                R1 = {avail_L[idx] for idx in range(len(avail_L)) if (r1_mask >> idx) & 1}
                for r2_mask in range(1 << len(avail_R)):
                    R2 = {avail_R[idx] for idx in range(len(avail_R)) if (r2_mask >> idx) & 1}
                    S1 = Im | R1
                    S2 = Jm | R2
                    S1c = [i for i in range(k) if i not in S1]
                    S2c = [j for j in range(ell) if j not in S2]
                    sub_Lw = principal_submatrix(Lw, S1c + [k + j for j in S2c])
                    det_val = bareiss_det(sub_Lw)

                    # Schur formula cleared of n1*n2 denominator
                    prod_L = 1
                    for i in S1c:
                        prod_L *= w * n2 * a[i]
                    prod_R = 1
                    for j in S2c:
                        prod_R *= w * n1 * b[j]
                    Abar = sum(a[i] for i in S1c)
                    Bbar = sum(b[j] for j in S2c)
                    rhs_num = (n1 * n2 - Abar * Bbar) * prod_L * prod_R
                    assert rhs_num % (n1 * n2) == 0
                    assert det_val == rhs_num // (n1 * n2), (
                        f"Lemma 2(2) mismatch: det={det_val}, rhs={rhs_num // (n1 * n2)}"
                    )
                    checked_pairs += 1

                    if M or R1 or R2:
                        Uc = [vmap[i] for i in S1c] + [vmap[k + j] for j in S2c]
                        sub_Lc = principal_submatrix(Lc, Uc)
                        assert sub_Lc == sub_Lw, "Lemma 2(1) submatrix mismatch"
                        if check_bf:
                            Uset = {vmap[i] for i in R1} | {vmap[k + j] for j in R2} | set(m_verts)
                            # Brute force over all F' in K_w / M
                            bf_c = 0
                            mc = len(c_edges)
                            for mask in range(1 << mc):
                                comps, ec = components_of_subset(nxt_v, c_edges, mask)
                                if len(comps) + ec - nxt_v != 0:
                                    continue
                                if all(sum(1 for v in c if v in Uset) == 1 for c in comps):
                                    pw = 1
                                    for idx in range(mc):
                                        if (mask >> idx) & 1:
                                            pw *= c_weights[idx]
                                    bf_c += pw
                            assert bf_c == det_val, f"Contracted forest sum mismatch: {bf_c} vs {det_val}"
                            checked_forest_sums += 1

    print(
        f"[PASS] Check 3: Lemma 2(1)-(2) ({checked_pairs} (M,R) Schur checks, "
        f"{checked_forest_sums} contracted forest-sum checks)"
    )


def phi_bruteforce_biv(a, b, binom):
    """Exact bivariate Phi_w(a, b; x) in Z[w, x] over ALL 2^(k*ell) subsets of K_{k,ell}."""
    k, ell = len(a), len(b)
    n = k + ell
    edges = [(i, k + j) for i in range(k) for j in range(ell)]
    w_node = list(a) + list(b)
    m = len(edges)
    res = {}
    for mask in range(1 << m):
        comps, ec = components_of_subset(n, edges, mask)
        if len(comps) + ec - n != 0:
            continue
        edge_prod = 1
        for idx, (u, v) in enumerate(edges):
            if (mask >> idx) & 1:
                edge_prod *= w_node[u] * w_node[v]
        xpoly = [1]
        for c in comps:
            cw = sum(w_node[v] for v in c)
            nxt = [0] * (len(xpoly) + 1)
            for i, cv in enumerate(xpoly):
                nxt[i] += cv
                nxt[i + 1] += cv * cw
            xpoly = nxt
        for dx, cv in enumerate(xpoly):
            if cv:
                key = (ec, dx)
                res[key] = res.get(key, 0) + edge_prod * cv
    return trim_biv(res)


def poly_from_sizes(sizes):
    res = {(0, 0): 1}
    for s in sizes:
        res = biv_mul(res, {(0, 0): 1, (0, 1): s})
    return res


def test_theorem1_non_cographs(binom, fact):
    """Verify Theorem 1 (Universal Two-Term Forest-Join Identity) on:
    (a) Phi_w(a, b; x) symbolically in Z[w, x] over ALL 2^(k*ell) subsets
    (b) Non-cograph pairs (G1, G2) symbolically in Z[w, x] against ALL 2^|E(G1 join G2)| subsets
    (c) Larger non-cograph pairs against exact Kirchhoff + low-degree edge/cycle counts
    """
    # (a) Exact Phi_w(a, b; x) checks
    ab_cases = [
        ([1], [1]),
        ([2], [3]),
        ([1, 2], [3]),
        ([2, 1], [1, 3]),
        ([1, 2, 1], [2, 3]),
        ([3, 1, 2], [1, 2, 1]),
        ([2, 1, 3], [1, 1, 2, 2]),  # k*ell = 12, 2^12 = 4096
        ([1, 2], [1, 2, 3, 1, 2]),  # k*ell = 10
    ]
    for a, b in ab_cases:
        bf = phi_bruteforce_biv(a, b, binom)
        Pa = poly_from_sizes(a)
        Pb = poly_from_sizes(b)
        got = biv_join_formula(Pa, sum(a), Pb, sum(b), binom, fact)
        assert got == bf, f"Phi_w mismatch for a={a}, b={b}"

    # (b) Exact bivariate Theorem 1 against ALL 2^|E(G1 join G2)| edge subsets!
    P3 = (3, [(0, 1), (1, 2)])
    P4 = (4, [(0, 1), (1, 2), (2, 3)])
    P5 = (5, [(0, 1), (1, 2), (2, 3), (3, 4)])
    C3 = (3, [(0, 1), (1, 2), (0, 2)])
    C4 = (4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    C5 = (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])
    K1 = (1, [])
    K2 = (2, [(0, 1)])
    K2bar = (2, [])
    K3bar = (3, [])
    S4 = (4, [(0, 1), (0, 2), (0, 3)])  # star K_{1,3}
    K1_K2 = (3, [(1, 2)])  # disconnected K1 + K2
    paw = (4, [(0, 1), (1, 2), (0, 2), (2, 3)])
    bull = (5, [(0, 1), (1, 2), (0, 2), (0, 3), (1, 4)])  # contains P4

    named_pairs = [
        ("P4", P4, "K1", K1),
        ("P4", P4, "K2bar", K2bar),
        ("P4", P4, "K2", K2),
        ("P4", P4, "K3bar", K3bar),
        ("P4", P4, "K1+K2", K1_K2),
        ("P4", P4, "P3", P3),
        ("C5", C5, "K1", K1),
        ("C5", C5, "K2bar", K2bar),
        ("C5", C5, "K2", K2),
        ("P5", P5, "K1", K1),
        ("P5", P5, "K2bar", K2bar),
        ("P5", P5, "K2", K2),
        ("C4", C4, "K2", K2),
        ("C3", C3, "C3", C3),
        ("S4", S4, "P3", P3),
        ("S4", S4, "K3bar", K3bar),
        ("bull", bull, "K1", K1),
        ("bull", bull, "K2bar", K2bar),
        ("bull", bull, "K2", K2),
        ("P4", P4, "C3", C3),  # m = 3 + 3 + 12 = 18
    ]

    # Add 15 random non-cograph pairs with |E(G1 join G2)| <= 16
    rng = random.Random(20261213)
    def has_induced_p4(n, edges):
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        for a, b, c, d in itertools.permutations(range(n), 4):
            if (b in adj[a] and c in adj[b] and d in adj[c]
                    and c not in adj[a] and d not in adj[a] and d not in adj[b]):
                return True
        return False

    rand_pairs = []
    attempts = 0
    while len(rand_pairs) < 15 and attempts < 500:
        attempts += 1
        n1 = rng.choice([4, 5])
        n2 = rng.choice([1, 2, 3])
        all_e1 = list(itertools.combinations(range(n1), 2))
        all_e2 = list(itertools.combinations(range(n2), 2))
        e1 = [e for e in all_e1 if rng.randint(0, 99) < 50]
        e2 = [e for e in all_e2 if rng.randint(0, 99) < 50]
        if len(e1) + len(e2) + n1 * n2 > 16:
            continue
        if not has_induced_p4(n1, e1):
            continue
        rand_pairs.append((f"rand{len(rand_pairs)}({n1})", (n1, e1), f"r({n2})", (n2, e2)))

    all_bf_pairs = named_pairs + rand_pairs
    for name1, (n1, e1), name2, (n2, e2) in all_bf_pairs:
        P1, _ = forest_poly_bruteforce_all_subsets(n1, e1)
        P2, _ = forest_poly_bruteforce_all_subsets(n2, e2)
        nj, ej = join_graphs(n1, e1, n2, e2)
        # Enumerate ALL 2^|E(G1 join G2)| edge subsets!
        bf_join, bf_dist = forest_poly_bruteforce_all_subsets(nj, ej)
        got_join = biv_join_formula(P1, n1, P2, n2, binom, fact)
        assert got_join == bf_join, f"Theorem 1 join mismatch on ({name1}, {name2})"
        # Check disjoint union too on smaller ones
        if len(e1) + len(e2) <= 12:
            nu, eu = disjoint_union(n1, e1, n2, e2)
            bf_u, _ = forest_poly_bruteforce_all_subsets(nu, eu)
            assert biv_mul(P1, P2) == bf_u, f"Theorem 1 union mismatch on ({name1}, {name2})"

    # (c) Larger non-cograph pairs checked against Kirchhoff + low-degree coefficients + symmetry
    K33 = (6, [(i, 3 + j) for i in range(3) for j in range(3)])
    petersen_sub = (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (2, 5)])
    larger_pairs = [
        ("P4", P4, "P4", P4),
        ("C5", C5, "P4", P4),
        ("C5", C5, "C5", C5),
        ("P5", P5, "C5", C5),
        ("K33", K33, "P4", P4),
        ("K33", K33, "C5", C5),
        ("pet6", petersen_sub, "C5", C5),
        ("bull", bull, "bull", bull),
    ]
    for idx in range(6):
        n1, n2 = rng.choice([4, 5, 6]), rng.choice([4, 5, 6])
        e1 = [e for e in itertools.combinations(range(n1), 2) if rng.randint(0, 99) < 45]
        e2 = [e for e in itertools.combinations(range(n2), 2) if rng.randint(0, 99) < 45]
        if len(e1) > 12 or len(e2) > 12:
            continue
        larger_pairs.append((f"lr1_{idx}", (n1, e1), f"lr2_{idx}", (n2, e2)))

    for name1, (n1, e1), name2, (n2, e2) in larger_pairs:
        P1, _ = forest_poly_bruteforce_all_subsets(n1, e1)
        P2, _ = forest_poly_bruteforce_all_subsets(n2, e2)
        got = biv_join_formula(P1, n1, P2, n2, binom, fact)
        got_rev = biv_join_formula(P2, n2, P1, n1, binom, fact)
        assert got == got_rev, f"Join commutativity failed on ({name1}, {name2})"

        nj, ej = join_graphs(n1, e1, n2, e2)
        mj = len(ej)
        tri, c4 = count_small_subgraphs_34(nj, ej)
        # Check [x^1] = n * [x^0] for every power of w
        for dw in range(nj):
            assert got.get((dw, 1), 0) == nj * got.get((dw, 0), 0)
            assert got.get((dw, 0), 0) >= 0
        # Check low-degree coefficients of F_{G1 join G2}(w)
        assert got.get((0, 0), 0) == 1
        assert got.get((1, 0), 0) == mj
        assert got.get((2, 0), 0) == mj * (mj - 1) // 2
        assert got.get((3, 0), 0) == mj * (mj - 1) * (mj - 2) // 6 - tri
        assert got.get((4, 0), 0) == (
            mj * (mj - 1) * (mj - 2) * (mj - 3) // 24 - tri * (mj - 3) - c4
        )
        # Exact Kirchhoff spanning-tree count
        L = laplacian_matrix(nj, ej)
        st = bareiss_det(principal_submatrix(L, list(range(1, nj))))
        assert got.get((nj - 1, 0), 0) == st, f"Kirchhoff mismatch on ({name1}, {name2})"
        # Verify no terms with dw >= nj or du > nj
        assert all(0 <= dw <= nj - 1 and 0 <= du <= nj for (dw, du) in got)

    print(
        f"[PASS] Check 4: Theorem 1 Universal Two-Term Join Identity "
        f"({len(ab_cases)} Phi_w, {len(all_bf_pairs)} all-2^|E| non-cograph pairs, "
        f"{len(larger_pairs)} larger Kirchhoff+subgraph pairs)"
    )


def test_cographs_exhaustive_and_random(binom, fact):
    """Exhaustive n=1..7 cographs + random n=8..10 + dense joins n<=20 + K_n / K_{a,b} / K_{n_i}."""
    all_trees = all_noniso_cographs(7)
    counts = [len(all_trees[k]) for k in range(1, 8)]
    assert counts == [1, 2, 4, 10, 24, 66, 180], f"Unexpected cograph counts: {counts}"
    rng = random.Random(31415926)

    bf_2m_count = 0
    bt_n7_count = 0
    for k in range(1, 8):
        for tree in all_trees[k]:
            cotree = binarize_canonical(tree)
            n, edges = graph_from_cotree(cotree)
            assert n == k
            # Rebuild cotree from raw graph (verifies self-contained decomposition!)
            rebuilt = build_cotree_from_graph(n, edges, rng=rng)
            # Check algorithm against raw enumeration
            f_alg, ys_alg = cograph_forest_dist(cotree, n, binom, fact, check_bounds=True)
            f_reb, ys_reb = cograph_forest_dist(rebuilt, n, binom, fact, check_bounds=False)
            assert f_alg == f_reb and ys_alg == ys_reb

            if k <= 6 or len(edges) <= 15:
                P_bf, dist_bf = forest_poly_bruteforce_all_subsets(n, edges)
                bf_2m_count += 1
            else:
                P_bf, dist_bf = forest_poly_backtrack(n, edges)
                bt_n7_count += 1

            assert f_alg == dist_bf, f"f_j mismatch on n={n}, edges={edges}"
            assert sum(f_alg) == sum(dist_bf)
            for w in (1, 2, 3):
                pw_alg, nv = eval_forest_poly_cotree(cotree, w, binom, fact)
                assert nv == n
                pw_bf = eval_biv_at_w(P_bf, w)
                # Trim trailing zeros just in case
                while len(pw_alg) > 1 and pw_alg[-1] == 0:
                    pw_alg.pop()
                while len(pw_bf) > 1 and pw_bf[-1] == 0:
                    pw_bf.pop()
                assert pw_alg == pw_bf, f"P_G({w}, u) mismatch on n={n}"

            # Extra vertex relabeling check on n <= 6 (sampled) and n == 7 (every 10th)
            if k <= 5 or (rng.randint(0, 9) == 0):
                perm = list(range(n))
                rng.shuffle(perm)
                np, ep = permute_graph(n, edges, perm)
                cp = build_cotree_from_graph(np, ep, rng=rng)
                fp, _ = cograph_forest_dist(cp, np, binom, fact)
                assert fp == f_alg

    # Random cographs on n = 8, 9, 10 verified against exact acyclic backtracking
    def random_cotree(n):
        if n == 1:
            return ("L", None)
        s = rng.randint(1, n - 1)
        kind = rng.choice(["U", "J"])
        return (kind, random_cotree(s), random_cotree(n - s))

    rand_bt_ok = 0
    rand_dense_ok = 0
    for n in [8, 9, 10]:
        target_bt = 8
        got_bt = 0
        tries = 0
        while got_bt < target_bt and tries < 200:
            tries += 1
            ct = random_cotree(n)
            gn, edges = graph_from_cotree(ct)
            f_alg, _ = cograph_forest_dist(ct, gn, binom, fact, check_bounds=True)
            # Verify via rebuilt cotree with randomized binarization & vertex permutation
            perm = list(range(gn))
            rng.shuffle(perm)
            _, pedges = permute_graph(gn, edges, perm)
            ct2 = build_cotree_from_graph(gn, pedges, rng=rng)
            f_alg2, _ = cograph_forest_dist(ct2, gn, binom, fact)
            assert f_alg == f_alg2

            # Try backtracking if small enough
            if sum(f_alg) <= 150000:
                P_bt, dist_bt = forest_poly_backtrack(gn, edges, limit=150000)
                assert dist_bt is not None and dist_bt == f_alg, f"Random n={n} backtrack mismatch"
                for w in (1, 2):
                    pw_alg, _ = eval_forest_poly_cotree(ct, w, binom, fact)
                    assert pw_alg == eval_biv_at_w(P_bt, w)
                got_bt += 1
                rand_bt_ok += 1
            else:
                # Dense check: Kirchhoff on each component + low-deg + extra evaluation point w = n, n+1
                comps = count_components(gn, edges)
                cg = len(comps)
                st_prod = 1
                for c in comps:
                    if len(c) > 1:
                        cset = set(c)
                        cidx = {v: i for i, v in enumerate(c)}
                        cedges = [(cidx[u], cidx[v]) for (u, v) in edges if u in cset and v in cset]
                        Lc = laplacian_matrix(len(c), cedges)
                        st_prod *= bareiss_det(principal_submatrix(Lc, list(range(1, len(c)))))
                assert f_alg[gn - cg] == st_prod
                assert all(f_alg[j] == 0 for j in range(gn - cg + 1, gn))
                rand_dense_ok += 1

    # Dense random cographs on n = 11..20 (ensure connected joins!)
    dense_joins_ok = 0
    for n in range(11, 21):
        for _ in range(3):
            s = rng.randint(1, n - 1)
            ct = ("J", random_cotree(s), random_cotree(n - s))
            gn, edges = graph_from_cotree(ct)
            f_alg, _ = cograph_forest_dist(ct, gn, binom, fact, check_bounds=(n <= 14))
            # Check spanning trees against Bareiss Kirchhoff determinant
            L = laplacian_matrix(gn, edges)
            st = bareiss_det(principal_submatrix(L, list(range(1, gn))))
            assert f_alg[gn - 1] == st, f"Dense join Kirchhoff mismatch on n={gn}"
            # Check low-degree coeffs
            m = len(edges)
            tri, c4 = count_small_subgraphs_34(gn, edges)
            assert f_alg[0] == 1
            assert f_alg[1] == m
            assert f_alg[2] == m * (m - 1) // 2
            assert f_alg[3] == m * (m - 1) * (m - 2) // 6 - tri
            assert f_alg[4] == m * (m - 1) * (m - 2) * (m - 3) // 24 - tri * (m - 3) - c4
            # Check Newton interpolation extrapolates accurately to w = n, n+1
            for w_ext in (gn, gn + 1):
                pw, _ = eval_forest_poly_cotree(ct, w_ext, binom, fact)
                f_eval = sum(f_alg[j] * (w_ext ** j) for j in range(gn))
                assert pw[0] == f_eval
            # Check joining with K1 gives Kirchhoff spanning trees of G join K1
            ct_cone = ("J", ct, ("L", None))
            gn_c, e_cone = join_graphs(gn, edges, 1, [])
            pw_cone, _ = eval_forest_poly_cotree(ct_cone, 1, binom, fact)
            f_cone, _ = cograph_forest_dist(ct_cone, gn_c, binom, fact)
            assert f_cone[0] == 1 and sum(f_cone) == pw_cone[0]
            Lc = laplacian_matrix(gn_c, e_cone)
            assert f_cone[gn_c - 1] == bareiss_det(principal_submatrix(Lc, list(range(1, gn_c))))
            dense_joins_ok += 1

    # Complete graphs K_n (n = 1..15) vs independent component-size recurrence!
    # Root vertex 1 in a tree of size s: C(n-1, s-1) * s^(s-2) (1 for s=1) * f_{j-(s-1)}(K_{n-s})
    K_max = 15
    rec_f = {0: [1]}
    for n in range(1, K_max + 1):
        arr = [0] * n
        for s in range(1, n + 1):
            trees_s = 1 if s == 1 else (s ** (s - 2))
            ways = binom[n - 1][s - 1] * trees_s
            prev = rec_f[n - s]
            for pj, pv in enumerate(prev):
                nj = pj + (s - 1)
                if nj < n:
                    arr[nj] += ways * pv
        rec_f[n] = arr

    for n in range(1, K_max + 1):
        ct = ("L", None)
        for _ in range(n - 1):
            ct = ("J", ct, ("L", None))
        f_alg, _ = cograph_forest_dist(ct, n, binom, fact, check_bounds=True)
        assert f_alg == rec_f[n], f"K_{n} full f_j mismatch!"
        cayley = 1 if n == 1 else (n ** (n - 2))
        assert f_alg[n - 1] == cayley
        pw1, _ = eval_forest_poly_cotree(ct, 1, binom, fact)
        assert pw1[0] == sum(rec_f[n])

    # Complete multipartite graphs vs Austin/Moon formula n^(k-2) * prod (n - n_i)^(n_i - 1)
    mp_cases = [
        [2, 3], [3, 3], [3, 4], [4, 4], [4, 5], [5, 5], [6, 6],
        [2, 2, 2], [2, 3, 4], [3, 3, 3], [1, 2, 3, 4],
    ]
    for parts in mp_cases:
        def indep_tree(sz):
            t = ("L", None)
            for _ in range(sz - 1):
                t = ("U", t, ("L", None))
            return t
        ct = indep_tree(parts[0])
        for sz in parts[1:]:
            ct = ("J", ct, indep_tree(sz))
        n = sum(parts)
        k = len(parts)
        f_alg, _ = cograph_forest_dist(ct, n, binom, fact)
        formula = n ** (k - 2)
        for ni in parts:
            formula *= (n - ni) ** (ni - 1)
        assert f_alg[n - 1] == formula, f"Multipartite {parts} spanning-tree mismatch!"
        _, edges = graph_from_cotree(ct)
        L = laplacian_matrix(n, edges)
        assert f_alg[n - 1] == bareiss_det(principal_submatrix(L, list(range(1, n))))

    # Check exact n=1 equality boundary in Section 4.3 bit-length bound:
    # (n+1)^(n-1) * n^(n-1) * 2^n  vs  (2*n^2)^n
    lhs_1 = ((1 + 1) ** 0) * (1 ** 0) * (2 ** 1)
    rhs_1 = (2 * 1 * 1) ** 1
    assert lhs_1 == rhs_1 == 2
    for n in range(2, 25):
        assert ((n + 1) ** (n - 1)) * (n ** (n - 1)) * (2 ** n) < (2 * n * n) ** n

    print(
        f"[PASS] Check 5: Cographs exhaustive n=1..7 ({bf_2m_count} via all 2^|E| subsets, "
        f"{bt_n7_count} n=7 via full backtracking; total {sum(counts)}), "
        f"random n=8..10 ({rand_bt_ok} full backtrack, {rand_dense_ok} dense Kirchhoff), "
        f"dense joins n=11..20 ({dense_joins_ok} Kirchhoff+subgraph+extrapolation), "
        f"K_1..K_{K_max} full f_j, {len(mp_cases)} multipartite graphs"
    )


def test_ferrers_cut_remark():
    """Bonus sanity check of the unit-interval staircase Ferrers-cut Hankel rank remark."""
    def set_partitions(elems):
        if not elems:
            return [[]]
        first = elems[0]
        rest = set_partitions(elems[1:])
        res = []
        for p in rest:
            for i in range(len(p)):
                res.append(p[:i] + [p[i] + [first]] + p[i + 1:])
            res.append([[first]] + p)
        return res

    ranks = []
    for n in (2, 3, 4):
        parts = set_partitions(list(range(n)))
        B = len(parts)
        # Staircase / Ferrers bipartite graph between L={0..n-1} and R={n..2n-1}: edge (i, n+j) iff i <= j
        edges = [(i, n + j) for i in range(n) for j in range(n) if i <= j]
        # Precompute acyclic masks of staircase edges and whether they leave components separate when contracted
        # Entry (pi, sigma) = number of acyclic F subset of staircase edges uniting pi (on L) and sigma (on R) without cycle
        m = len(edges)
        mat = [[0] * B for _ in range(B)]
        # Build base parent from partition pi on L and sigma on R
        for r_idx, pi in enumerate(parts):
            for c_idx, sigma in enumerate(parts):
                base_parent = list(range(2 * n))
                for block in pi:
                    root = block[0]
                    for v in block[1:]:
                        base_parent[v] = root
                for block in sigma:
                    root = n + block[0]
                    for v in block[1:]:
                        base_parent[n + v] = root
                cnt = 0
                def dfs(idx, par):
                    nonlocal cnt
                    if idx == m:
                        cnt += 1
                        return
                    dfs(idx + 1, par)
                    u, v = edges[idx]
                    ru = u
                    while par[ru] != ru:
                        ru = par[ru]
                    rv = v
                    while par[rv] != rv:
                        rv = par[rv]
                    if ru != rv:
                        nxt = list(par)
                        nxt[ru] = rv
                        dfs(idx + 1, nxt)
                dfs(0, base_parent)
                mat[r_idx][c_idx] = cnt
        ranks.append((exact_matrix_rank_int(mat), B))
    print(f"[INFO] Check 6 (bonus remark): Ferrers/staircase forest Hankel ranks (n=2,3,4) = {ranks}")


def main():
    t0 = time.monotonic_ns()
    audit_no_float_or_div(__file__)
    print("[PASS] Check 0: Self-AST purity audit (zero float, zero complex, zero ast.Div)")
    binom, fact = make_binom_fact(45)
    test_tutte_y1_definition()
    test_lemma1_multigraph()
    test_lemma2_contracted_minors()
    test_theorem1_non_cographs(binom, fact)
    test_cographs_exhaustive_and_random(binom, fact)
    test_ferrers_cut_remark()
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"\nALL INDEPENDENT CHECKS PASSED in {elapsed_ms} ms (pure int, zero float/complex/ast.Div).")


if __name__ == "__main__":
    main()
