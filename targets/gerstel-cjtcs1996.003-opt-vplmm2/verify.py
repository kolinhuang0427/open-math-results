"""
Exact pure-integer computational verification for:
  Gerstel, Cidon, and Zaks (CJTCS 1996, Art. 3, Appendix A.2, p. 32):
  NP-completeness of OPT-VPLm-m(2) (and hence OPT-VPLm-m(h) for every h > 0).

Pure exact integer arithmetic:
  - Imports ONLY `ast` and `sys`.
  - Zero float/complex/Decimal/Fraction literals or calls.
  - Zero Div, FloorDiv, Mod, Pow, LShift, RShift, BitOr, BitAnd, BitXor, Invert
    across all BinOp, AugAssign, and UnaryOp nodes.
"""

import ast
import sys


# =============================================================================
# 1. Pure-integer AST self-audit
# =============================================================================
def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_ops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd, ast.Invert,
    )
    banned_names = {
        "divmod", "pow", "round", "eval", "exec", "compile", "__import__",
        "float", "complex", "Decimal", "Fraction",
        "getattr", "setattr", "delattr", "globals", "locals", "vars",
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, ("bad import", alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(("ImportFrom disallowed", node.module))
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in ("float", "complex"), ("bad constant", tname)
        elif isinstance(node, banned_ops):
            raise AssertionError(("banned op", type(node).__name__, node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(("banned name", node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(("banned attr", node.attr, node.lineno))
    return node_count


# =============================================================================
# 2. Pure-integer arithmetic helpers (addition/subtraction/multiplication only)
# =============================================================================
def mod_sub(a, m):
    """Exact a mod m for arbitrary integer a and m > 0 using only + and -."""
    assert m > 0
    r = a
    while r < 0:
        r = r + m
    while r >= m:
        r = r - m
    return r


def pow2(r):
    val = 1
    i = 0
    while i < r:
        val = val + val
        i = i + 1
    return val


# =============================================================================
# 3. Bit-tuple GF(2^r) arithmetic (zero bitwise operators!)
# =============================================================================
class GF2r:
    """Finite field GF(2^r) represented as r-tuples of bits (b_0, ..., b_{r-1})
    with b_k in {0, 1} corresponding to sum_{k=0}^{r-1} b_k x^k mod poly(x).
    poly_low is the r-tuple of low-degree coefficients of monic irreducible poly(x) = x^r + poly_low.
    """
    def __init__(self, r, poly_low):
        assert len(poly_low) == r
        self.r = r
        self.q = pow2(r)
        self.m = self.q - 1
        self.poly_low = tuple(poly_low)
        self.zero = tuple([0] * r)
        self.one = tuple([1] + [0] * (r - 1))

        # Enumerate all q field elements as bit tuples
        elems = [()]
        for _ in range(r):
            nxt = []
            for e in elems:
                nxt.append(e + (0,))
                nxt.append(e + (1,))
            elems = nxt
        self.elems = tuple(elems)
        assert len(self.elems) == self.q

        # Build addition and multiplication tables
        self.add_tbl = {}
        self.mul_tbl = {}
        for a in self.elems:
            for b in self.elems:
                self.add_tbl[(a, b)] = self._raw_add(a, b)
                self.mul_tbl[(a, b)] = self._raw_mul(a, b)

        # Verify field axioms (inverses for all nonzero elements) and find primitive root g
        self.inv_tbl = {}
        for a in self.elems:
            if a == self.zero:
                continue
            found = None
            for b in self.elems:
                if self.mul_tbl[(a, b)] == self.one:
                    found = b
                    break
            assert found is not None, ("poly not irreducible!", r, poly_low)
            self.inv_tbl[a] = found

        # Find primitive root g generating GF(2^r)*
        self.g = None
        self.pow_g = {}
        self.log_g = {}
        for cand in self.elems:
            if cand == self.zero or (self.m > 1 and cand == self.one):
                continue
            cur = self.one
            pows = {}
            logs = {}
            ok = True
            k = 0
            while k < self.m:
                if cur in logs:
                    ok = False
                    break
                pows[k] = cur
                logs[cur] = k
                cur = self.mul_tbl[(cur, cand)]
                k = k + 1
            if ok and cur == self.one:
                self.g = cand
                self.pow_g = pows
                self.log_g = logs
                break
        assert self.g is not None, "no primitive root found"

    def _raw_add(self, a, b):
        return tuple(0 if a[i] == b[i] else 1 for i in range(self.r))

    def _raw_mul(self, a, b):
        acc = list(self.zero)
        cur = list(a)
        for i in range(self.r):
            if b[i] == 1:
                for j in range(self.r):
                    acc[j] = 0 if acc[j] == cur[j] else 1
            top = cur[self.r - 1]
            cur = [0] + cur[:-1]
            if top == 1:
                for j in range(self.r):
                    if self.poly_low[j] == 1:
                        cur[j] = 0 if cur[j] == 1 else 1
        return tuple(acc)

    def add(self, a, b):
        return self.add_tbl[(a, b)]

    def mul(self, a, b):
        return self.mul_tbl[(a, b)]

    def inv(self, a):
        return self.inv_tbl[a]


# Irreducible primitive polynomials over GF(2): x^r + poly_low
# r=1: x + 1 -> (1,)  [note GF(2) has x^1 + 0 = x? Actually GF(2) needs degree 1: x]
# For r=1 we handle GF(2) with poly_low=(0,) since bit-0 is constant term:
#   mul(1,1): b[0]=1 -> acc=1, then shift doesn't matter since r=1!
GF_POLYS = {
    1: (0,),
    2: (1, 1),                # x^2 + x + 1
    3: (1, 1, 0),             # x^3 + x + 1
    4: (1, 1, 0, 0),          # x^4 + x + 1
    5: (1, 0, 1, 0, 0),       # x^5 + x^2 + 1
    6: (1, 1, 0, 0, 0, 0),    # x^6 + x + 1
}


# =============================================================================
# 4. Build ER+(q) both projectively and in affine log coordinates, verify match
# =============================================================================
def build_er_plus(r):
    F = GF2r(r, GF_POLYS[r])
    q = F.q
    m = F.m
    L = q + 1
    N = q * q + q + 2
    assert N == L * L - L + 2
    assert 1 + L * (L - 1) == N - 1  # Zero-Transit Lemma threshold!

    # Portals: p_inf = (0, 1, 1) and p(t) = (1, t, 1+t) for t in GF(q)
    p_inf = (F.zero, F.one, F.one)
    portals = [p_inf]
    portal_by_t = {}
    for t in F.elems:
        pt = (F.one, t, F.add(F.one, t))
        portals.append(pt)
        portal_by_t[t] = pt
    assert len(portals) == q + 1

    def dot3(u, v):
        return F.add(F.add(F.mul(u[0], v[0]), F.mul(u[1], v[1])), F.mul(u[2], v[2]))

    c_vec = (F.one, F.one, F.one)
    # Build affine block points x(p, a) = c + g^a * p for a in Z_m
    blocks = {}       # p_idx -> list of m point vectors
    pt_to_coord = {}  # vec -> (p_idx, a)
    for pid, p in enumerate(portals):
        pts_p = []
        for a in range(m):
            ga = F.pow_g[a]
            vec = (
                F.add(c_vec[0], F.mul(ga, p[0])),
                F.add(c_vec[1], F.mul(ga, p[1])),
                F.add(c_vec[2], F.mul(ga, p[2])),
            )
            assert vec not in pt_to_coord, "duplicate affine point!"
            assert dot3(vec, p) == F.zero
            assert F.add(F.add(vec[0], vec[1]), vec[2]) == F.one
            pt_to_coord[vec] = (pid, a)
            pts_p.append(vec)
        blocks[pid] = pts_p

    # Precompute log offsets l_{i,j} = log_g((p_i . p_j)^{-1}) in Z_m
    ell = {}
    for i in range(q + 1):
        for j in range(q + 1):
            if i == j:
                continue
            dp = dot3(portals[i], portals[j])
            assert dp != F.zero
            ell[(i, j)] = F.log_g[F.inv(dp)]

    # Build adjacency dict of ER+(q) on vertex labels:
    #   "v_inf", "c_hub", ("P", i), ("B", i, a)
    verts = ["v_inf", "c_hub"]
    for i in range(q + 1):
        verts.append(("P", i))
        for a in range(m):
            verts.append(("B", i, a))
    assert len(verts) == N
    adj = {v: set() for v in verts}

    for i in range(q + 1):
        pi = ("P", i)
        adj["v_inf"].add(pi)
        adj[pi].add("v_inf")
        adj["c_hub"].add(pi)
        adj[pi].add("c_hub")
        for a in range(m):
            ba = ("B", i, a)
            adj[pi].add(ba)
            adj[ba].add(pi)

    # Verify projective orthogonality matches affine formula a + b == ell[(i, j)] (mod m)
    for i in range(q + 1):
        for j in range(i + 1, q + 1):
            lij = ell[(i, j)]
            for a in range(m):
                b = mod_sub(lij - a, m)
                va = blocks[i][a]
                vb = blocks[j][b]
                assert dot3(va, vb) == F.zero
                # Spot-check uniqueness of orthogonal match for small q
                if q <= 8:
                    for b2 in range(m):
                        if b2 != b:
                            assert dot3(va, blocks[j][b2]) != F.zero
                u_lbl = ("B", i, a)
                w_lbl = ("B", j, b)
                adj[u_lbl].add(w_lbl)
                adj[w_lbl].add(u_lbl)

    return F, portals, portal_by_t, ell, verts, adj


def check_diameter_2_and_slack(verts, adj, L):
    N = len(verts)
    q = L - 1
    for v in verts:
        assert len(adj[v]) == L, ("not L-regular", v, len(adj[v]), L)
    for v in verts:
        nv = adj[v]
        # Count ordered length-2 walks (u, w) with u in nv, w in adj[u] \ {v}
        # Track edges inside nv and common-neighbor counts outside nv U {v}
        in_nv_walks = 0
        cn_count = {}
        for u in nv:
            for w in adj[u]:
                if w == v:
                    continue
                if w in nv:
                    in_nv_walks = in_nv_walks + 1
                else:
                    cn_count[w] = cn_count.get(w, 0) + 1
        # Must reach all N - 1 - L vertices outside N[v]
        if len(cn_count) != N - 1 - L:
            return False
        excess = in_nv_walks
        for w in cn_count:
            excess = excess + (cn_count[w] - 1)
        assert excess == q, ("slack identity failed!", v, excess, q)
    return True


def test_1_er_plus_properties():
    checked = []
    for r in (1, 2, 3, 4):
        F, portals, _, ell, verts, adj = build_er_plus(r)
        L = F.q + 1
        assert check_diameter_2_and_slack(verts, adj, L) is True
        # Verify unique common neighbor in a third block for every pair in distinct blocks (r <= 3)
        if r <= 3:
            for i in range(F.q + 1):
                for j in range(i + 1, F.q + 1):
                    for a in range(F.m):
                        u = ("B", i, a)
                        for b in range(F.m):
                            w = ("B", j, b)
                            cns = adj[u].intersection(adj[w])
                            assert len(cns) == 1
                            z = next(iter(cns))
                            assert z[0] == "B" and z[1] != i and z[1] != j
        checked.append((F.q, L, len(verts)))
    return checked


# =============================================================================
# 5. Test 2: Coset cross-ratio == -2 (mod m) and single-cycle coverage
# =============================================================================
def test_2_coset_cross_ratios():
    results = []
    for r in (3, 4, 5, 6):
        F = GF2r(r, GF_POLYS[r])
        q = F.q
        m = F.m
        g = F.g
        one_plus_g = F.add(F.one, g)
        V0 = {F.zero, F.one, g, one_plus_g}
        assert len(V0) == 4

        # Partition GF(q) into q/4 disjoint cosets of V0
        used = set()
        cosets = []
        for alpha in F.elems:
            if alpha in used:
                continue
            t1 = alpha
            t2 = F.add(alpha, F.one)
            t3 = F.add(alpha, one_plus_g)
            t4 = F.add(alpha, g)
            coset = (t1, t2, t3, t4)
            assert len(set(coset)) == 4
            for t in coset:
                assert t not in used
                used.add(t)
            cosets.append(coset)
        assert len(used) == q
        assert len(cosets) * 4 == q

        # Verify p(t_a) . p(t_b) == t_a + t_b and cross-ratio sum == -2 (mod m) for EVERY coset!
        for t1, t2, t3, t4 in cosets:
            d12 = F.add(t1, t2)
            d23 = F.add(t2, t3)
            d34 = F.add(t3, t4)
            d41 = F.add(t4, t1)
            assert d12 == F.one and d23 == g and d34 == F.one and d41 == g
            l12 = F.log_g[F.inv(d12)]
            l23 = F.log_g[F.inv(d23)]
            l34 = F.log_g[F.inv(d34)]
            l41 = F.log_g[F.inv(d41)]
            shift = mod_sub(l41 - l34 + l23 - l12, m)
            assert shift == m - 2, ("bad shift", r, shift, m)

        # Verify iterating a -> (a - 2) mod m visits all m elements of Z_m in one cycle
        vis = set()
        cur = 0
        for _ in range(m):
            assert cur not in vis
            vis.add(cur)
            cur = mod_sub(cur - 2, m)
        assert cur == 0 and len(vis) == m
        results.append((q, len(cosets), m))
    return results


# =============================================================================
# 6. Test 3: Sidon shift sets (all 9 matchings disjoint) + exact soundness inequalities
# =============================================================================
def test_3_sidon_shifts_and_inequalities():
    checked = []
    for n0 in range(1, 9):
        n = 4 * n0
        K = 2 * n + 1
        req1 = 3 * K * K + 1
        req2 = 16 * n + 30
        req = req1 if req1 >= req2 else req2
        r = 3
        while pow2(r) < req:
            r = r + 1
        q = pow2(r)
        m = q - 1

        # Build shifts delta_i(0)=0, delta_i(1)=i, delta_i(2)=K*i + K^2 for i=1..n
        shifts = {}
        for i in range(1, n + 1):
            d0 = 0
            d1 = i
            d2 = K * i + K * K
            assert 0 <= d0 < d1 < d2 < m
            shifts[i] = (d0, d1, d2)

        # Verify all 9 pairwise sums are distinct mod m for EVERY 1 <= i < j <= n
        pair_cnt = 0
        for i in range(1, n + 1):
            for j in range(i + 1, n + 1):
                sums = set()
                for c1 in range(3):
                    for c2 in range(3):
                        s = mod_sub(shifts[i][c1] + shifts[j][c2], m)
                        assert s not in sums, ("9-matching collision!", n0, i, j, c1, c2)
                        sums.add(s)
                assert len(sums) == 9
                pair_cnt = pair_cnt + 1

        # Verify exact integer soundness bounds:
        # 1. Coset availability: q >= 4 * n0
        assert q >= 4 * n0
        # 2. Rigidity (r = 0): f = q + 1 - n, f0 >= ceil(f/3), so 3*f0 >= f = q + 1 - n.
        #    We need: (2/3)*(f0 - n + 1) - 2 > 2n - 2
        #    <=> 2*(f0 - n + 1) - 6 > 6n - 6 <=> 2*f0 > 8n - 2 <=> 6*f0 > 24n - 6.
        #    Sufficient exact integer condition using 3*f0 >= q + 1 - n:
        #      2*(q + 1 - n) > 24n - 6 <=> 2q > 26n - 8 <=> q > 13n - 4.
        assert 2 * (q + 1 - n) > 24 * n - 6
        # 3. Forced variable-variable edge: q > 4n - 4
        assert q > 4 * n - 4
        checked.append((n0, n, q, pair_cnt))
    return checked


# =============================================================================
# 7. Test 4: Concrete completeness H(c) <= G & adversarial mutations on ER+(16)
# =============================================================================
def test_4_concrete_completeness_and_mutations():
    # Build ER+(16): q = 16, L = 17, N = 274, m = 15.
    # Test explicit isomorphism H(c) for a 3-coloring on 2 vertices (8 blocks = 2 cosets),
    # plus 3 adversarial mutations breaking diameter-2!
    F, portals, portal_by_t, ell, verts, base_adj = build_er_plus(4)
    q = F.q
    m = F.m
    L = q + 1
    g = F.g
    one_plus_g = F.add(F.one, g)

    # Pick 2 disjoint cosets of V0 = {0, 1, g, 1+g} in GF(16)
    p_to_idx = {p: idx for idx, p in enumerate(portals)}
    V0 = {F.zero, F.one, g, one_plus_g}
    alpha1 = F.zero
    alpha2 = None
    for e in F.elems:
        if e not in V0:
            alpha2 = e
            break
    assert alpha2 is not None

    def coset_indices(alpha):
        ts = (alpha, F.add(alpha, F.one), F.add(alpha, one_plus_g), F.add(alpha, g))
        return [p_to_idx[portal_by_t[t]] for t in ts]

    c1_blocks = coset_indices(alpha1)
    c2_blocks = coset_indices(alpha2)
    var_blocks = c1_blocks + c2_blocks
    assert len(set(var_blocks)) == 8

    # On m=15, pick arbitrary shifts per block (0, 1, 4) vs (0, 2, 7) on the K_2 edge (c1_blocks[0], c2_blocks[0])
    # to test exact completeness isomorphism H(c) for ALL 6 proper 3-colorings of K_2!
    shifts = {}
    for idx, b_id in enumerate(var_blocks):
        if idx < 4:
            shifts[b_id] = (0, 1, 4)
        else:
            shifts[b_id] = (0, 2, 7)
    # Verify all 9 sums distinct mod 15 between c1_blocks[0] and c2_blocks[0]
    s9 = set()
    for a in (0, 1, 4):
        for b in (0, 2, 7):
            s9.add(mod_sub(a + b, m))
    assert len(s9) == 9

    # Build the graph G for K_2 with 6 proper colorings on (c1_blocks[0], c2_blocks[0])
    # and verify all 6 proper colorings yield L-regular diameter-2 subgraphs H(c) <= G!
    G_adj = {v: set(base_adj[v]) for v in verts}
    var_set = set(var_blocks)
    # Clear variable-incident edges in A from G_adj and rebuild per Step 5
    for i in range(q + 1):
        for j in range(i + 1, q + 1):
            if i in var_set or j in var_set:
                for a in range(m):
                    b = mod_sub(ell[(i, j)] - a, m)
                    G_adj[("B", i, a)].discard(("B", j, b))
                    G_adj[("B", j, b)].discard(("B", i, a))

    def add_shifted_matching(adj_map, i, j, di, dj):
        lij = ell[(i, j)]
        for a in range(m):
            u = ("B", i, mod_sub(a + di, m))
            w = ("B", j, mod_sub(lij - a + dj, m))
            adj_map[u].add(w)
            adj_map[w].add(u)

    eq_edges = set()
    for grp in (c1_blocks, c2_blocks):
        for t in range(4):
            u_b = grp[t]
            v_b = grp[mod_sub(t + 1, 4)]
            eq_edges.add((u_b, v_b) if u_b < v_b else (v_b, u_b))
    col_edge = (c1_blocks[0], c2_blocks[0]) if c1_blocks[0] < c2_blocks[0] else (c2_blocks[0], c1_blocks[0])

    for i in range(q + 1):
        for j in range(i + 1, q + 1):
            if i not in var_set and j not in var_set:
                continue
            elif i in var_set and j not in var_set:
                for c in range(3):
                    add_shifted_matching(G_adj, i, j, shifts[i][c], 0)
            elif i not in var_set and j in var_set:
                for c in range(3):
                    add_shifted_matching(G_adj, i, j, 0, shifts[j][c])
            elif (i, j) in eq_edges:
                for c in range(3):
                    add_shifted_matching(G_adj, i, j, shifts[i][c], shifts[j][c])
            elif (i, j) == col_edge:
                for c_i in range(3):
                    for c_j in range(3):
                        if c_i != c_j:
                            add_shifted_matching(G_adj, i, j, shifts[i][c_i], shifts[j][c_j])
            else:
                for c_i in range(3):
                    for c_j in range(3):
                        add_shifted_matching(G_adj, i, j, shifts[i][c_i], shifts[j][c_j])

    # Check all 6 proper colorings (col1 != col2) produce valid L-regular diam-2 H <= G
    valid_H = 0
    for col1 in range(3):
        for col2 in range(3):
            if col1 == col2:
                continue
            block_shift = {}
            for i in range(q + 1):
                if i in c1_blocks:
                    block_shift[i] = shifts[i][col1]
                elif i in c2_blocks:
                    block_shift[i] = shifts[i][col2]
                else:
                    block_shift[i] = 0
            H_adj = {v: set() for v in verts}
            for i in range(q + 1):
                pi = ("P", i)
                H_adj["v_inf"].add(pi); H_adj[pi].add("v_inf")
                H_adj["c_hub"].add(pi); H_adj[pi].add("c_hub")
                for a in range(m):
                    ba = ("B", i, a)
                    H_adj[pi].add(ba); H_adj[ba].add(pi)
            for i in range(q + 1):
                for j in range(i + 1, q + 1):
                    add_shifted_matching(H_adj, i, j, block_shift[i], block_shift[j])
            # Assert H <= G
            for v in verts:
                assert H_adj[v].issubset(G_adj[v]), ("H not subgraph of G!", col1, col2, v)
            assert check_diameter_2_and_slack(verts, H_adj, L) is True
            valid_H = valid_H + 1
    assert valid_H == 6

    # Check improper coloring (col1 == col2 == 0) is MISSING from G on col_edge!
    ci, cj = col_edge
    u0 = ("B", ci, shifts[ci][0])
    w0 = ("B", cj, mod_sub(ell[(ci, cj)] + shifts[cj][0], m))
    assert w0 not in G_adj[u0], "improper coloring edge leaked into G!"

    # Adversarial Mutation A: swap 1 frozen-block matching on ER+(16) (breaks diameter 2!)
    mutA = {v: set(base_adj[v]) for v in verts}
    # Swap two edges in M_{0, 1}: (0, l01) and (1, l01-1) -> (0, l01-1) and (1, l01)
    l01 = ell[(0, 1)]
    u1, u2 = ("B", 0, 0), ("B", 0, 1)
    w1, w2 = ("B", 1, l01), ("B", 1, mod_sub(l01 - 1, m))
    mutA[u1].remove(w1); mutA[w1].remove(u1)
    mutA[u2].remove(w2); mutA[w2].remove(u2)
    mutA[u1].add(w2); mutA[w2].add(u1)
    mutA[u2].add(w1); mutA[w1].add(u2)
    assert check_diameter_2_and_slack(verts, mutA, L) is False

    # Adversarial Mutation B: delete 1 edge from ER+(16) (simulating transit >= 1 -> deg = L-1)
    mutB = {v: set(base_adj[v]) for v in verts}
    mutB[u1].remove(w1); mutB[w1].remove(u1)
    # Vertex u1 now has degree L-1 = 16 -> can reach at most 1 + 16*17 = 273 < 274 = N vertices!
    reach = {u1}.union(mutB[u1])
    for z in mutB[u1]:
        reach = reach.union(mutB[z])
    assert len(reach) < len(verts)

    return valid_H, 2


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    er_res = test_1_er_plus_properties()
    print(f"ER_PLUS_EXACT_OK cases={er_res}")
    coset_res = test_2_coset_cross_ratios()
    print(f"COSET_CROSS_RATIO_OK cases={coset_res}")
    sidon_res = test_3_sidon_shifts_and_inequalities()
    print(f"SIDON_9MATCHING_OK cases={sidon_res}")
    valid_h, muts = test_4_concrete_completeness_and_mutations()
    print(f"CONCRETE_K2_AND_MUTATIONS_OK valid_colorings={valid_h} improper_blocked=True muts_rejected={muts}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
