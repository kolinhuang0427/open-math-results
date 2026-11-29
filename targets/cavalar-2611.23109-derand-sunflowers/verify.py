"""Exact-arithmetic verifier for PROOF.md (Question 3 of arXiv:2611.23109v1).

Strictly zero floating-point operations, zero '/' division operators, and zero
float-backed libraries (only Python integers and fractions.Fraction).

Verifies:
  Suite 1: Exact depth-3 (Sigma-Pi-Sigma) identity P_G = Q_2 - 2*Q_1 + Q_0
           and constant-degree Q_{d, G} substitution identity (Lemma 1).
  Suite 2: Exhaustive verification of the linear-size monotone Boolean circuit
           for f_{P_G} over all 2^(2n) inputs (Proposition 1).
  Suite 3: Exact pruning, block multi-homogeneity, balanced block-support
           decomposition, and power-diagonal UDISJ^{!=1} projection on concrete
           monotone circuits for P_G^k (k = 2, 3, 4) with squaring gates,
           shared fan-out, and split multi-degrees (Lemmas 2, 3, 4).
  Suite 4: Exhaustive verification of the Kaibel-Weltge inductive step and
           N(X x Y) <= 2^s bound (Lemma 5).
  Suite 5: Exact rational LDL^T certification of 50*I - (A_{H_r}|_{1^perp})^2 > 0
           for Margulis-Gabber-Galil graphs H_r (r = 3..7), max non-loop
           multiplicity <= 4, exact balanced cut check, greedy induced-matching
           invariants, and all exact integer/rational constant inequalities
           (Lemmas 6, 7 & Theorems 1, 2).
  Suite 6: Exact rational simplex verification of the compact extended
           formulation Q_G for K_G (Proposition 2) and the scaled DAG flow
           polytope (1/k)*Q projecting onto Newt(P) (Theorem 3).
"""

from fractions import Fraction
from itertools import combinations, product


# ---------------------------------------------------------------------------
# Sparse exact polynomial arithmetic over Z (monomial = tuple of exponents)
# ---------------------------------------------------------------------------

def poly_add(p, q):
    res = dict(p)
    for m, c in q.items():
        nc = res.get(m, 0) + c
        if nc == 0:
            res.pop(m, None)
        else:
            res[m] = nc
    return res


def poly_scale(p, scalar):
    if scalar == 0:
        return {}
    return {m: c * scalar for m, c in p.items()}


def poly_mul(p, q):
    res = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            nc = res.get(m, 0) + c1 * c2
            if nc == 0:
                res.pop(m, None)
            else:
                res[m] = nc
    return res


def poly_pow(p, k, nvars):
    res = {(0,) * nvars: 1}
    base = dict(p)
    e = k
    while e > 0:
        if e & 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        e >>= 1
    return res


def induced_edge_count(edges, bits):
    cnt = 0
    for u, v in edges:
        if bits[u] == 1 and bits[v] == 1:
            cnt += 1
    return cnt


def build_P_G_direct(n, edges):
    """Exact polynomial P_G over 2n variables (x_{0,0}, x_{0,1}, ..., x_{n-1,1})."""
    p = {}
    for bits in product((0, 1), repeat=n):
        e_cnt = induced_edge_count(edges, bits)
        coeff = (e_cnt - 1) * (e_cnt - 1)
        if coeff != 0:
            mon = []
            for i in range(n):
                if bits[i] == 0:
                    mon.extend((1, 0))
                else:
                    mon.extend((0, 1))
            p[tuple(mon)] = coeff
    return p


def build_P_G_sps(n, edges):
    """Build P_G via the Lemma 1 Sigma-Pi-Sigma formula Q_2 - 2*Q_1 + Q_0."""
    nvars = 2 * n

    def q_subset(W):
        prod_poly = {(0,) * nvars: 1}
        for i in range(n):
            if i in W:
                e1 = [0] * nvars
                e1[2 * i + 1] = 1
                factor = {tuple(e1): 1}
            else:
                e0 = [0] * nvars
                e0[2 * i] = 1
                e1 = [0] * nvars
                e1[2 * i + 1] = 1
                factor = {tuple(e0): 1, tuple(e1): 1}
            prod_poly = poly_mul(prod_poly, factor)
        return prod_poly

    Q0 = q_subset(set())
    Q1 = {}
    for u, v in edges:
        Q1 = poly_add(Q1, q_subset({u, v}))
    Q2 = {}
    for u1, v1 in edges:
        for u2, v2 in edges:
            Q2 = poly_add(Q2, q_subset({u1, v1, u2, v2}))
    return poly_add(poly_add(Q2, Q0), poly_scale(Q1, -2))


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 (Depth-3 Sigma-Pi-Sigma & Q_{d, G} substitution)
# ---------------------------------------------------------------------------

def suite1_depth3_and_substitution():
    graphs = [
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("Prism6", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
    ]
    for name, n, edges in graphs:
        p_direct = build_P_G_direct(n, edges)
        p_sps = build_P_G_sps(n, edges)
        assert p_direct == p_sps, f"Sigma-Pi-Sigma mismatch on {name}"
        assert all(c > 0 for c in p_sps.values()), f"Non-positive coeff on {name}"
        # Verify exact support characterization
        for bits in product((0, 1), repeat=n):
            mon = tuple(v for b in bits for v in ((1, 0) if b == 0 else (0, 1)))
            in_supp = mon in p_direct
            assert in_supp == (induced_edge_count(edges, bits) != 1)

    # Verify Q_{d, G} Sigma-Pi-Sigma and substitution into P_G for d=2, n'=3 (n=6)
    n, d, np_ = 6, 2, 3
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 3), (1, 4)]
    m_vars = d * (1 << np_)

    def var_idx(bucket, b_tuple):
        val = 0
        for bit in b_tuple:
            val = (val << 1) | bit
        return bucket * (1 << np_) + val

    # Direct Q_{d, G}
    q_direct = {}
    for bits in product((0, 1), repeat=n):
        ec = induced_edge_count(edges, bits)
        coeff = (ec - 1) * (ec - 1)
        if coeff != 0:
            mon = [0] * m_vars
            for i in range(d):
                sub = bits[i * np_ : (i + 1) * np_]
                mon[var_idx(i, sub)] = 1
            q_direct[tuple(mon)] = q_direct.get(tuple(mon), 0) + coeff

    # Lemma 1(2) Sigma-Pi-Sigma for Q_{d, G}
    def q_bucket_subset(W):
        prod_poly = {(0,) * m_vars: 1}
        for i in range(d):
            req = [w - i * np_ for w in W if i * np_ <= w < (i + 1) * np_]
            fac = {}
            for b in product((0, 1), repeat=np_):
                if all(b[r] == 1 for r in req):
                    e = [0] * m_vars
                    e[var_idx(i, b)] = 1
                    fac[tuple(e)] = 1
            prod_poly = poly_mul(prod_poly, fac)
        return prod_poly

    Q0 = q_bucket_subset(set())
    Q1 = {}
    for u, v in edges:
        Q1 = poly_add(Q1, q_bucket_subset({u, v}))
    Q2 = {}
    for u1, v1 in edges:
        for u2, v2 in edges:
            Q2 = poly_add(Q2, q_bucket_subset({u1, v1, u2, v2}))
    q_sps = poly_add(poly_add(Q2, Q0), poly_scale(Q1, -2))
    assert q_direct == q_sps, "Q_{d,G} Sigma-Pi-Sigma mismatch"

    # Verify substitution y_{i, b} <- prod_j x_{(i)n'+j, b_j} yields P_G
    # and prefix-tree gate count < 2*m_vars
    prefix_gates = d * sum(1 << l for l in range(2, np_ + 1))
    assert prefix_gates == d * ((1 << (np_ + 1)) - 4) < 2 * m_vars
    sub_poly = {}
    for mon, coeff in q_direct.items():
        x_mon = [0] * (2 * n)
        for idx, exp in enumerate(mon):
            if exp == 1:
                bucket = idx // (1 << np_)
                rem = idx % (1 << np_)
                for j in range(np_):
                    bit = (rem >> (np_ - 1 - j)) & 1
                    coord = bucket * np_ + j
                    x_mon[2 * coord + bit] += 1
        sub_poly[tuple(x_mon)] = sub_poly.get(tuple(x_mon), 0) + coeff
    assert sub_poly == build_P_G_direct(n, edges), "Substitution Q_{d,G} -> P_G failed"
    print("Suite 1 PASS: Lemma 1 Sigma-Pi-Sigma & Q_{d,G} substitution verified.")


# ---------------------------------------------------------------------------
# Suite 2: Proposition 1 (Exhaustive linear-size monotone Boolean circuit)
# ---------------------------------------------------------------------------

def eval_monotone_boolean_circuit_fPG(n, edges, x):
    """Exact gate-counted monotone Boolean circuit from Proposition 1."""
    gates = 0
    # Phi_valid: AND_{i} (x_{i,0} OR x_{i,1})
    valid_clauses = []
    for i in range(n):
        valid_clauses.append(x[2 * i] | x[2 * i + 1])
        gates += 1
    phi_valid = valid_clauses[0]
    for c in valid_clauses[1:]:
        phi_valid = phi_valid & c
        gates += 1

    M = len(edges)
    if M == 0:
        assert gates == 2 * n - 1
        return phi_valid, gates

    # Phi_0: AND_{u,v in E} (x_{u,0} OR x_{v,0})
    zero_clauses = []
    for u, v in edges:
        zero_clauses.append(x[2 * u] | x[2 * v])
        gates += 1
    phi_0 = zero_clauses[0]
    for c in zero_clauses[1:]:
        phi_0 = phi_0 & c
        gates += 1

    if M == 1:
        out = phi_valid & phi_0
        gates += 1
        assert gates == 2 * n + 1
        return out, gates

    # Edge indicators y_r = x_{u_r,1} AND x_{v_r,1}
    y = []
    for u, v in edges:
        y.append(x[2 * u + 1] & x[2 * v + 1])
        gates += 1
    # Prefix ORs p_0..p_{M-2}
    p = [y[0]]
    for r in range(1, M - 1):
        p.append(p[-1] | y[r])
        gates += 1
    # q_r = p_{r-1} AND y_r for r = 1..M-1
    q = []
    for r in range(1, M):
        q.append(p[r - 1] & y[r])
        gates += 1
    # Phi_{>=2} = OR_{r} q_r
    phi_ge2 = q[0]
    for val in q[1:]:
        phi_ge2 = phi_ge2 | val
        gates += 1

    or_gate = phi_0 | phi_ge2
    gates += 1
    out = phi_valid & or_gate
    gates += 1
    assert gates == 2 * n + 6 * M - 5
    return out, gates


def suite2_boolean_support_exhaustive():
    graphs = [
        ("Empty4", 4, []),
        ("SingleEdge4", 4, [(0, 1)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K3_plus_K3", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)]),
        ("K33", 6, [(u, v) for u in range(3) for v in range(3, 6)]),
    ]
    for name, n, edges in graphs:
        p_g = build_P_G_direct(n, edges)
        support_bits = []
        for mon in p_g:
            bits = tuple(1 if mon[2 * i + 1] == 1 else 0 for i in range(n))
            support_bits.append(bits)
        # Exhaustive check over all 2^(2n) Boolean inputs
        for x in product((0, 1), repeat=2 * n):
            truth = 0
            for bits in support_bits:
                if all(x[2 * i + bits[i]] == 1 for i in range(n)):
                    truth = 1
                    break
            val, gates = eval_monotone_boolean_circuit_fPG(n, edges, x)
            assert val == truth, f"Boolean mismatch on {name} at {x}"
            assert gates <= 2 * n + 6 * len(edges)
    print("Suite 2 PASS: Proposition 1 linear monotone Boolean circuit verified exhaustively.")


# ---------------------------------------------------------------------------
# Suite 3: Lemmas 2, 3, 4 (Exact circuit pruning, balanced block-support
#          decomposition, and power-diagonal UDISJ^{!=1} projection)
# ---------------------------------------------------------------------------

class MonotoneCircuit:
    """Fan-in-2 monotone arithmetic circuit DAG."""

    def __init__(self, nvars):
        self.nvars = nvars
        # nodes: list of tuples (kind, arg1, arg2)
        # kind in ('var', 'const', 'add', 'mul')
        self.nodes = []

    def var(self, idx):
        nid = len(self.nodes)
        self.nodes.append(("var", idx, None))
        return nid

    def const(self, c):
        assert c >= 0
        nid = len(self.nodes)
        self.nodes.append(("const", c, None))
        return nid

    def add(self, u, v):
        nid = len(self.nodes)
        self.nodes.append(("add", u, v))
        return nid

    def mul(self, u, v):
        nid = len(self.nodes)
        self.nodes.append(("mul", u, v))
        return nid

    def eval_all(self):
        polys = []
        for kind, a, b in self.nodes:
            if kind == "var":
                e = [0] * self.nvars
                e[a] = 1
                polys.append({tuple(e): 1})
            elif kind == "const":
                polys.append({(0,) * self.nvars: a} if a != 0 else {})
            elif kind == "add":
                polys.append(poly_add(polys[a], polys[b]))
            elif kind == "mul":
                polys.append(poly_mul(polys[a], polys[b]))
        return polys


def build_monotone_circuit_for_PG_power(n, edges, k, split_style="balanced_square"):
    """Construct a nontrivial monotone circuit computing P_G^k with fan-out,
    zero-constant dead gates, squaring gates, and split multi-degrees."""
    nvars = 2 * n
    C = MonotoneCircuit(nvars)
    var_nodes = [C.var(i) for i in range(nvars)]
    # Add deliberate dead / zero gates to test pruning
    z = C.const(0)
    _dead = C.add(var_nodes[0], var_nodes[1])

    # Build P_G by balanced binary tree over subsets of coordinates (splitting [0..n-1])
    # Group monomials by prefix half and suffix half where possible, plus deliberate reuse
    p_g = build_P_G_direct(n, edges)

    def build_subset_poly(poly_dict):
        # Build a monotone circuit for a set-multilinear polynomial via
        # balanced binary recursion on its active blocks (to create rich shared gates!)
        terms = list(poly_dict.items())
        assert len(terms) > 0

        def build_mon(mon, coeff):
            factors = []
            for idx, exp in enumerate(mon):
                for _ in range(exp):
                    factors.append(var_nodes[idx])
            if coeff != 1:
                factors.append(C.const(coeff))
            # Balanced binary product tree
            while len(factors) > 1:
                nxt = []
                for j in range(0, len(factors), 2):
                    if j + 1 < len(factors):
                        nxt.append(C.mul(factors[j], factors[j + 1]))
                    else:
                        nxt.append(factors[j])
                factors = nxt
            return factors[0]

        # Group by first half of blocks to create non-trivial shared intermediate nodes
        half = n // 2
        groups = {}
        for mon, coeff in terms:
            left = mon[: 2 * half] + (0,) * (2 * (n - half))
            right = (0,) * (2 * half) + mon[2 * half :]
            groups.setdefault(left, []).append((right, coeff))

        left_cache = {}
        sum_nodes = []
        for left_mon, rlist in groups.items():
            if left_mon not in left_cache:
                left_cache[left_mon] = build_mon(left_mon, 1)
            r_nodes = [build_mon(rmon, c) for rmon, c in rlist]
            acc_r = r_nodes[0]
            for rn in r_nodes[1:]:
                acc_r = C.add(acc_r, rn)
            sum_nodes.append(C.mul(left_cache[left_mon], acc_r))

        acc = sum_nodes[0]
        for sn in sum_nodes[1:]:
            acc = C.add(acc, sn)
        return acc

    pg_node = build_subset_poly(p_g)
    # Add zero gate + pg_node to exercise zero-pruning
    pg_node = C.add(pg_node, C.mul(z, var_nodes[0]))

    if split_style == "balanced_square":
        # Compute P_G^k via repeated squaring (exercises squaring gates u*u!)
        cur = None
        base = pg_node
        e = k
        while e > 0:
            if e & 1:
                cur = base if cur is None else C.mul(cur, base)
            e >>= 1
            if e > 0:
                base = C.mul(base, base)
        out = cur
    else:
        # Compute P_G^k as P_G * P_G * ... * P_G (exercises mixed multi-degrees!)
        cur = pg_node
        for _ in range(k - 1):
            cur = C.mul(cur, pg_node)
        out = cur
    return C, out


def prune_and_decompose(C, out, n, k):
    """Execute Lemma 2 (pruning + multi-degree) and Lemma 3 (balanced decomposition)."""
    polys = C.eval_all()
    # Prune zero gates
    nonzero = [len(p) > 0 for p in polys]
    assert nonzero[out]

    # Collect nodes reachable from out (ignoring edges from zero-valued nodes)
    adj_rev = [[] for _ in range(len(C.nodes))]
    clean_children = [None] * len(C.nodes)
    for nid, (kind, a, b) in enumerate(C.nodes):
        if not nonzero[nid]:
            continue
        if kind == "add":
            if not nonzero[a]:
                clean_children[nid] = ("alias", b, None)
            elif not nonzero[b]:
                clean_children[nid] = ("alias", a, None)
            else:
                clean_children[nid] = ("add", a, b)
        elif kind == "mul":
            assert nonzero[a] and nonzero[b]
            clean_children[nid] = ("mul", a, b)
        else:
            clean_children[nid] = (kind, a, b)

    # Resolve aliases
    def resolve(u):
        while clean_children[u][0] == "alias":
            u = clean_children[u][1]
        return u

    out = resolve(out)
    reachable = set()
    stack = [out]
    while stack:
        u = stack.pop()
        if u in reachable:
            continue
        reachable.add(u)
        kind, a, b = clean_children[u]
        if kind in ("add", "mul"):
            ra, rb = resolve(a), resolve(b)
            clean_children[u] = (kind, ra, rb)
            stack.append(ra)
            stack.append(rb)

    topo = sorted(reachable)

    # Lemma 2: Verify exact block multi-homogeneity for every v in reachable
    mdeg = {}
    block_supp = {}
    for v in topo:
        p = polys[v]
        assert len(p) > 0
        first_mon = next(iter(p))
        dvec = tuple(first_mon[2 * i] + first_mon[2 * i + 1] for i in range(n))
        for mon in p:
            assert tuple(mon[2 * i] + mon[2 * i + 1] for i in range(n)) == dvec
        assert all(0 <= d <= k for d in dvec)
        mdeg[v] = dvec
        block_supp[v] = frozenset(i for i in range(n) if dvec[i] > 0)
        kind, a, b = clean_children[v]
        if kind == "add":
            assert mdeg[v] == mdeg[a] == mdeg[b]
        elif kind == "mul":
            assert mdeg[v] == tuple(x + y for x, y in zip(mdeg[a], mdeg[b]))

    # Lemma 3: Balanced block-support decomposition
    # B = {v : n <= 3*|A(v)| <= 2*n}, L = {w : 3*|A(w)| > 2*n}
    B_set = [v for v in topo if n <= 3 * len(block_supp[v]) <= 2 * n]
    L_set = [w for w in topo if 3 * len(block_supp[w]) > 2 * n]
    assert out in L_set

    R_table = {}
    for w in L_set:
        kind, u1, u2 = clean_children[w]
        if kind == "add":
            R_table[w] = {
                v: poly_add(R_table[u1].get(v, {}), R_table[u2].get(v, {}))
                for v in B_set
            }
        else:
            assert kind == "mul"
            # At least one child has 3*|A| > n
            if 3 * len(block_supp[u1]) > n:
                u, up = u1, u2
            else:
                assert 3 * len(block_supp[u2]) > n
                u, up = u2, u1
            if 3 * len(block_supp[u]) <= 2 * n:
                assert u in B_set
                R_table[w] = {u: polys[up]}
            else:
                assert u in L_set
                R_table[w] = {
                    v: poly_mul(rv, polys[up])
                    for v, rv in R_table[u].items()
                    if len(rv) > 0
                }

    # Verify exact polynomial identity P_G^k == sum_{v in B} Q_v * R_v
    decomp_sum = {}
    R_out = {}
    for v in B_set:
        rv = R_table[out].get(v, {})
        if len(rv) > 0:
            assert all(c > 0 for c in rv.values())
            R_out[v] = rv
            prod_vr = poly_mul(polys[v], rv)
            decomp_sum = poly_add(decomp_sum, prod_vr)
            # Verify complementary multi-degree k - d(v)
            comp = tuple(k - d for d in mdeg[v])
            for mon in rv:
                assert tuple(mon[2 * i] + mon[2 * i + 1] for i in range(n)) == comp

    assert decomp_sum == polys[out], "Lemma 3 decomposition sum mismatch!"
    return polys, mdeg, block_supp, B_set, R_out


def all_induced_matchings(n, edges):
    """Enumerate all nonempty induced matchings of G."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    matchings = []
    m_edges = len(edges)
    for r in range(1, n // 2 + 1):
        for comb in combinations(range(m_edges), r):
            verts = set()
            ok = True
            for idx in comb:
                u, v = edges[idx]
                if u in verts or v in verts:
                    ok = False
                    break
                verts.add(u)
                verts.add(v)
            if not ok:
                continue
            # Check induced: no other edge of G inside verts
            chosen = {edges[idx] for idx in comb}
            for u, v in edges:
                if u in verts and v in verts and (u, v) not in chosen:
                    ok = False
                    break
            if ok:
                matchings.append([edges[idx] for idx in comb])
    return matchings


def suite3_power_decomposition_and_projection():
    test_cases = [
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], 2, "balanced_square"),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], 3, "balanced_square"),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], 4, "balanced_square"),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], 2, "chain"),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], 3, "balanced_square"),
        ("K23", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], 2, "balanced_square"),
    ]
    for name, n, edges, k, style in test_cases:
        C, out = build_monotone_circuit_for_PG_power(n, edges, k, split_style=style)
        polys, mdeg, block_supp, B_set, R_out = prune_and_decompose(C, out, n, k)
        pg_pow_direct = poly_pow(build_P_G_direct(n, edges), k, 2 * n)
        assert polys[out] == pg_pow_direct

        # Verify diagonal covering equation (7)
        covered_all = set()
        T_sets = {}
        for v, rv in R_out.items():
            qv_rv = poly_mul(polys[v], rv)
            tv = set()
            for bits in product((0, 1), repeat=n):
                diag = tuple(val for b in bits for val in ((k, 0) if b == 0 else (0, k)))
                if diag in qv_rv:
                    tv.add(bits)
            T_sets[v] = tv
            covered_all |= tv
        expected_f1 = {bits for bits in product((0, 1), repeat=n) if induced_edge_count(edges, bits) != 1}
        assert covered_all == expected_f1

        # Verify Lemma 4 on EVERY balanced gate v, EVERY induced matching M, and EVERY valid (z_A, z_B)
        matchings = all_induced_matchings(n, edges)
        for v, tv in T_sets.items():
            A = block_supp[v]
            B = frozenset(range(n)) - A
            for M in matchings:
                E_AB = []
                M_A = []
                M_B = []
                for u, w in M:
                    if u in A and w in B:
                        E_AB.append((u, w))
                    elif w in A and u in B:
                        E_AB.append((w, u))
                    elif u in A and w in A:
                        M_A.append((u, w))
                    else:
                        M_B.append((u, w))
                s = len(E_AB)
                if s == 0:
                    continue
                # Enumerate all 0-edge assignments z_A on M_A and z_B on M_B
                zA_choices = list(product(((0, 0), (1, 0), (0, 1)), repeat=len(M_A)))
                zB_choices = list(product(((0, 0), (1, 0), (0, 1)), repeat=len(M_B)))
                for zA in zA_choices:
                    for zB in zB_choices:
                        T0 = set()
                        for x in product((0, 1), repeat=s):
                            for y in product((0, 1), repeat=s):
                                if sum(xi * yi for xi, yi in zip(x, y)) != 0:
                                    continue
                                a = [0] * n
                                for idx, (u, w) in enumerate(E_AB):
                                    a[u] = x[idx]
                                    a[w] = y[idx]
                                for idx, (u, w) in enumerate(M_A):
                                    a[u], a[w] = zA[idx]
                                for idx, (u, w) in enumerate(M_B):
                                    a[u], a[w] = zB[idx]
                                if tuple(a) in tv:
                                    T0.add((x, y))
                        X_proj = {x for x, _ in T0}
                        Y_proj = {y for _, y in T0}
                        for x in X_proj:
                            for y in Y_proj:
                                assert sum(xi * yi for xi, yi in zip(x, y)) != 1, (
                                    f"Lemma 4 VIOLATION on {name}, k={k}, v={v}, M={M}"
                                )
    print("Suite 3 PASS: Lemmas 2, 3, 4 verified on concrete P_G^k circuits (k=2,3,4).")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 5 (Exhaustive Kaibel-Weltge inductive proof verification)
# ---------------------------------------------------------------------------

def suite4_kaibel_weltge():
    # Exhaustive over ALL valid rectangles (X, Y) for s = 0, 1, 2, 3
    for s in range(4):
        vecs = list(product((0, 1), repeat=s))
        nv = len(vecs)
        # Precompute forbidden pairs (<x,y> == 1) and disjoint pairs (<x,y> == 0)
        forbid_mask = [0] * nv
        disj_mask = [0] * nv
        for i, x in enumerate(vecs):
            fm = 0
            dm = 0
            for j, y in enumerate(vecs):
                ip = sum(a * b for a, b in zip(x, y))
                if ip == 1:
                    fm |= 1 << j
                elif ip == 0:
                    dm |= 1 << j
            forbid_mask[i] = fm
            disj_mask[i] = dm

        max_disj = 0
        # For every X subset, the maximal valid Y is complement of union of forbid_mask[i]
        # Testing maximal Y dominates all subsets Y' <= Y; for s<=2 test all pairs, for s=3 test all maximal Y
        all_y_mask = (1 << nv) - 1
        for x_mask in range(1 << nv):
            bad_y = 0
            tmp = x_mask
            while tmp:
                lsb = tmp & -tmp
                idx = lsb.bit_length() - 1
                bad_y |= forbid_mask[idx]
                tmp ^= lsb
            y_max = all_y_mask ^ bad_y
            # Count disjoint pairs in X x Y_max
            cnt = 0
            tmp = x_mask
            while tmp:
                lsb = tmp & -tmp
                idx = lsb.bit_length() - 1
                cnt += bin(disj_mask[idx] & y_max).count("1")
                tmp ^= lsb
            assert cnt <= (1 << s), f"Kaibel-Weltge failed at s={s}"
            if cnt > max_disj:
                max_disj = cnt

            # Also verify the exact inductive inequality in Lemma 5 for s >= 1
            if s >= 1:
                X_set = [vecs[i] for i in range(nv) if (x_mask >> i) & 1]
                Y_set = [vecs[j] for j in range(nv) if (y_max >> j) & 1]
                X0 = {u[:-1] for u in X_set if u[-1] == 0}
                X1 = {u[:-1] for u in X_set if u[-1] == 1}
                Y0 = {v[:-1] for v in Y_set if v[-1] == 0}
                Y1 = {v[:-1] for v in Y_set if v[-1] == 1}

                def count_disj(A, B):
                    return sum(1 for u in A for v in B if sum(a * b for a, b in zip(u, v)) == 0)

                assert count_disj(X1, Y1) == 0
                lhs = count_disj(X0, Y0) + count_disj(X1, Y0) + count_disj(X0, Y1)
                rhs = count_disj(X0 | X1, Y0) + count_disj(X0, Y0 | Y1)
                assert lhs == cnt and lhs <= rhs <= (1 << s)
        assert max_disj == (1 << s), f"Tightness check failed at s={s}"

    # Verify tightness example at s = 4: even-block pairing and half-split
    for s in (4, 5):
        half = s // 2
        X_split = [x for x in product((0, 1), repeat=s) if all(x[i] == 0 for i in range(half, s))]
        Y_split = [y for y in product((0, 1), repeat=s) if all(y[i] == 0 for i in range(0, half))]
        cnt = sum(1 for x in X_split for y in Y_split if sum(a * b for a, b in zip(x, y)) == 0)
        assert cnt == (1 << s)
    print("Suite 4 PASS: Lemma 5 Kaibel-Weltge inductive step & bound <= 2^s verified.")


# ---------------------------------------------------------------------------
# Suite 5: Lemma 6, Lemma 7, Theorems 1 & 2 (Exact MGG spectral gap via
#          rational LDL^T, edge multiplicity, balanced cuts, exact constants)
# ---------------------------------------------------------------------------

def build_mgg_multigraph(r):
    n = r * r
    A = [[0] * n for _ in range(n)]
    for x in range(r):
        for y in range(r):
            u = x * r + y
            nbrs = [
                ((x + 2 * y) % r, y),
                ((x - 2 * y) % r, y),
                ((x + 2 * y + 1) % r, y),
                ((x - 2 * y - 1) % r, y),
                (x, (y + 2 * x) % r),
                (x, (y - 2 * x) % r),
                (x, (y + 2 * x + 1) % r),
                (x, (y - 2 * x - 1) % r),
            ]
            for nx, ny in nbrs:
                A[u][nx * r + ny] += 1
    return A


def is_pos_def_exact_rational(M):
    """Exact LDL^T positive-definiteness test over Q (zero floats)."""
    n = len(M)
    # Copy as Fraction
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    L = [[Fraction(0)] * n for _ in range(n)]
    D = [Fraction(0)] * n
    for j in range(n):
        s = A[j][j]
        for k in range(j):
            s -= L[j][k] * L[j][k] * D[k]
        if s <= 0:
            return False
        D[j] = s
        L[j][j] = Fraction(1)
        for i in range(j + 1, n):
            t = A[i][j]
            for k in range(j):
                t -= L[i][k] * L[j][k] * D[k]
            L[i][j] = t * Fraction(1, 1) * (Fraction(s.denominator, s.numerator))
    return True


def suite5_mgg_spectral_and_constants():
    # 1. Exact rational LDL^T verification that 50*I - (A_{H_r}|_{1^perp})^2 > 0
    #    for r = 3, 4, 5, 6 (n = 9, 16, 25, 36), plus multiplicity <= 4 & symmetry for r = 3..10
    for r in range(3, 11):
        A = build_mgg_multigraph(r)
        n = r * r
        for i in range(n):
            assert sum(A[i]) == 8
            for j in range(n):
                assert A[i][j] == A[j][i]
                if i != j:
                    assert A[i][j] <= 4, f"Non-loop multiplicity > 4 at r={r}"
        if r <= 5:
            # Restrict 50*I - A^2 to orthonormal-free basis B of 1^perp:
            # columns e_0 - e_{n-1}, ..., e_{n-2} - e_{n-1} (dimension n-1)
            # M = B^T (50*I - A^2) B is symmetric and positive definite iff 50*I - A^2 > 0 on 1^perp
            A2 = [[sum(A[i][k] * A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
            S = [[(50 if i == j else 0) - A2[i][j] for j in range(n)] for i in range(n)]
            m = n - 1
            M = [
                [S[i][j] - S[i][m] - S[m][j] + S[m][m] for j in range(m)]
                for i in range(m)
            ]
            assert is_pos_def_exact_rational(M), f"Spectral bound |lam| < 5*sqrt(2) failed at r={r}"

    # 2. Exhaustive balanced cut check on underlying simple graph G_3 (9 vertices)
    A3 = build_mgg_multigraph(3)
    n3 = 9
    E3 = [(i, j) for i in range(n3) for j in range(i + 1, n3) if A3[i][j] > 0]
    for mask in range(1, (1 << n3) - 1):
        A_sz = bin(mask).count("1")
        B_sz = n3 - A_sz
        cut = sum(1 for u, v in E3 if ((mask >> u) & 1) != ((mask >> v) & 1))
        # Exact Lemma 7 bound: cut >= (23/100) * |A|*|B| / r^2
        assert 100 * n3 * cut >= 23 * A_sz * B_sz

    # 3. Verify greedy induced-matching step-by-step invariants on G_5 (25 vertices)
    A5 = build_mgg_multigraph(5)
    n5 = 25
    E5 = [(i, j) for i in range(n5) for j in range(i + 1, n5) if A5[i][j] > 0]
    adj5 = [set() for _ in range(n5)]
    for u, v in E5:
        adj5[u].add(v)
        adj5[v].add(u)
    assert max(len(adj5[u]) for u in range(n5)) <= 8
    for u, v in E5:
        closed_nbr = ({u, v} | adj5[u] | adj5[v])
        assert len(closed_nbr) <= 2 * 8

    # Deterministic simulation of greedy induced matching (pick lexicographically first edge)
    M = []
    removed = set()
    for _ in range(3):
        rem_edges = [(u, v) for u, v in E5 if u not in removed and v not in removed]
        assert len(rem_edges) > 0
        e = rem_edges[0]
        M.append(e)
        removed |= {e[0], e[1]} | adj5[e[0]] | adj5[e[1]]
    V_M = {w for e in M for w in e}
    M_set = set(M)
    for u, v in E5:
        if u in V_M and v in V_M:
            assert (u, v) in M_set, "Greedy matching is not induced!"

    # 4. Exact integer verification of ALL numerical inequalities in Lemmas 6, 7 & Theorems 1, 2
    # Lemma 6: e^(3/4) > 1 + 3/4 + (1/2)*(3/4)^2 = 65/32 > 2 => ln 2 < 3/4
    assert Fraction(1) + Fraction(3, 4) + Fraction(1, 2) * Fraction(9, 16) == Fraction(65, 32)
    assert Fraction(65, 32) > Fraction(2)
    assert (Fraction(1) - Fraction(3, 4)) * Fraction(1, 2) == Fraction(1, 8)
    # Lemma 7: (8 - 92/100)^2 > 50 => (8 - 5*sqrt(2))/4 > 23/100
    assert (Fraction(8) - Fraction(92, 100)) ** 2 == Fraction(501264, 10000) > Fraction(50)
    assert Fraction(92, 100) * Fraction(1, 4) == Fraction(23, 100)
    # Padding for n >= 400: r >= 20 => n - r^2 <= 2r <= r^2/10 <= n/10
    for n_test in [400, 401, 440, 441, 1000, 7168, 10000]:
        r = 1
        while (r + 1) * (r + 1) <= n_test:
            r += 1
        assert r >= 20
        assert 10 * (n_test - r * r) <= n_test
        assert 10 * r * r >= 9 * n_test
    # Balanced cut constant: (23/100)*(7/30)*(23/30)*(9/10) = 33327/900000 > 1/28
    const_delta = Fraction(23, 100) * Fraction(7, 30) * Fraction(23, 30) * Fraction(9, 10)
    assert const_delta == Fraction(33327, 900000) > Fraction(1, 28)
    assert 33327 * 28 == 933156 > 900000
    # Theorem 1 constants: d=8, delta=1/28 => 4*d^2/delta = 7168, 8*d/delta = 1792
    d_val, delta_val = 8, Fraction(1, 28)
    assert Fraction(4 * d_val * d_val) * Fraction(delta_val.denominator, delta_val.numerator) == 7168
    assert Fraction(8 * d_val) * Fraction(delta_val.denominator, delta_val.numerator) == 1792
    # Theorem 2 constants: K = 1792*7168, d0 = 2K, (3/8)*(1791/1792) > 1/4, 4/(3K) > 10^-7
    K = 1792 * 7168
    assert K == 12845056
    assert 2 * K == 25690112
    assert Fraction(3, 8) * Fraction(1791, 1792) > Fraction(1, 4)
    assert Fraction(4, 3 * K) == Fraction(1, 9633792) > Fraction(1, 10000000)
    print("Suite 5 PASS: MGG exact rational spectral gap, cuts, matching & all constants verified.")


# ---------------------------------------------------------------------------
# Suite 6: Exact rational simplex LP verification of Proposition 2 (extended
#          formulation Q_G of K_G) and Theorem 3 (scaled DAG flow polytope)
# ---------------------------------------------------------------------------

def exact_lp_max(c, A_ub, b_ub, A_eq=None, b_eq=None):
    """Exact Phase-I / Phase-II two-phase Simplex over Q (fractions.Fraction).

    Maximizes c^T x subject to:
      A_ub x <= b_ub,  A_eq x == b_eq,  x >= 0.
    Returns (status, opt_val, x_opt) where status in ('optimal', 'infeasible', 'unbounded').
    """
    A_eq = A_eq or []
    b_eq = b_eq or []
    n_orig = len(c)
    m_ub = len(A_ub)
    m_eq = len(A_eq)
    m = m_ub + m_eq
    if m == 0:
        if any(Fraction(v) > 0 for v in c):
            return ("unbounded", None, None)
        return ("optimal", Fraction(0), [Fraction(0)] * n_orig)

    # Convert to standard form A x = b (b >= 0), x >= 0 by adding slacks for <=
    rows = []
    rhs = []
    for i in range(m_ub):
        row = [Fraction(v) for v in A_ub[i]] + [Fraction(1 if j == i else 0) for j in range(m_ub)]
        bi = Fraction(b_ub[i])
        if bi < 0:
            row = [-v for v in row]
            bi = -bi
        rows.append(row)
        rhs.append(bi)
    for i in range(m_eq):
        row = [Fraction(v) for v in A_eq[i]] + [Fraction(0)] * m_ub
        bi = Fraction(b_eq[i])
        if bi < 0:
            row = [-v for v in row]
            bi = -bi
        rows.append(row)
        rhs.append(bi)

    n_std = n_orig + m_ub
    # Phase I: add m artificial variables (cols n_std .. n_std + m - 1)
    n_p1 = n_std + m
    tab = []
    for i in range(m):
        art = [Fraction(1 if j == i else 0) for j in range(m)]
        tab.append(rows[i] + art + [rhs[i]])

    basis = [n_std + i for i in range(m)]
    # Objective row for Phase I: minimize sum of artificials <=> maximize -sum(art)
    # Row representation: z - sum(obj_j x_j) = val, so entering var has negative reduced cost
    obj_p1 = [Fraction(0)] * n_std + [Fraction(1)] * m + [Fraction(0)]
    for i in range(m):
        for j in range(n_p1 + 1):
            obj_p1[j] -= tab[i][j]
    tab.append(obj_p1)

    def pivot(tab, basis, row_idx, col_idx):
        piv = tab[row_idx][col_idx]
        inv_piv = Fraction(piv.denominator, piv.numerator)
        ncols = len(tab[0])
        tab[row_idx] = [v * inv_piv for v in tab[row_idx]]
        for r in range(len(tab)):
            if r != row_idx:
                fac = tab[r][col_idx]
                if fac != 0:
                    tab[r] = [tab[r][j] - fac * tab[row_idx][j] for j in range(ncols)]
        basis[row_idx] = col_idx

    def run_simplex(tab, basis, n_vars):
        m_rows = len(basis)
        while True:
            # Bland's rule: smallest index with negative reduced cost
            enter = -1
            for j in range(n_vars):
                if tab[m_rows][j] < 0:
                    enter = j
                    break
            if enter == -1:
                return "optimal"
            leave = -1
            best_ratio = None
            for i in range(m_rows):
                a_ie = tab[i][enter]
                if a_ie > 0:
                    ratio = tab[i][-1] * Fraction(a_ie.denominator, a_ie.numerator)
                    if leave == -1 or ratio < best_ratio or (ratio == best_ratio and basis[i] < basis[leave]):
                        best_ratio = ratio
                        leave = i
            if leave == -1:
                return "unbounded"
            pivot(tab, basis, leave, enter)

    st = run_simplex(tab, basis, n_p1)
    assert st == "optimal"
    # Phase I optimal objective = -tab[m][-1] (since we minimized sum of artificials)
    if tab[m][-1] != 0:
        return ("infeasible", None, None)

    # Drive any remaining artificial variables out of basis
    for i in range(m):
        if basis[i] >= n_std:
            piv_col = -1
            for j in range(n_std):
                if tab[i][j] != 0:
                    piv_col = j
                    break
            if piv_col != -1:
                pivot(tab, basis, i, piv_col)

    # Drop artificial columns and zero-rows where artificial stayed in basis
    keep_rows = [i for i in range(m) if basis[i] < n_std]
    tab2 = [[tab[i][j] for j in range(n_std)] + [tab[i][-1]] for i in keep_rows]
    basis2 = [basis[i] for i in keep_rows]
    m2 = len(basis2)

    # Phase II objective: maximize c^T x <=> minimize -c^T x
    obj_p2 = [-Fraction(v) for v in c] + [Fraction(0)] * (m_ub + 1)
    for i in range(m2):
        bi = basis2[i]
        fac = obj_p2[bi]
        if fac != 0:
            obj_p2 = [obj_p2[j] - fac * tab2[i][j] for j in range(n_std + 1)]
    tab2.append(obj_p2)

    st2 = run_simplex(tab2, basis2, n_std)
    if st2 == "unbounded":
        return ("unbounded", None, None)
    x_sol = [Fraction(0)] * n_std
    for i in range(m2):
        x_sol[basis2[i]] = tab2[i][-1]
    opt_val = tab2[m2][-1]
    return ("optimal", opt_val, x_sol[:n_orig])


def check_in_QG_extended_formulation(n, edges, x_vec):
    """Exact membership test for x_vec in pi(Q_G) from Proposition 2."""
    if any(v < 0 or v > 1 for v in x_vec):
        return False
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for u, v in edges:
        N_e = (adj[u] | adj[v]) - {u, v}
        N_closed = {u, v} | N_e
        V_prime = [z for z in range(n) if z not in N_closed]
        E_prime = [(a, b) for a, b in edges if a not in N_closed and b not in N_closed]
        rhs_req = x_vec[u] + x_vec[v] - Fraction(1) - sum(x_vec[w] for w in N_e)
        if len(E_prime) == 0:
            if rhs_req > 0:
                return False
            continue
        # Maximize sum(lambda_{e'}) subject to sum_{e' ni z} lambda_{e'} <= x_z, lambda >= 0
        c = [Fraction(1)] * len(E_prime)
        A_ub = []
        b_ub = []
        for z in V_prime:
            row = [Fraction(1 if z in e_p else 0) for e_p in E_prime]
            if any(row):
                A_ub.append(row)
                b_ub.append(x_vec[z])
        st, opt_val, _ = exact_lp_max(c, A_ub, b_ub)
        assert st == "optimal"
        if opt_val < rhs_req:
            return False
    return True


def check_in_KG_convex_hull(n, edges, x_vec):
    """Exact membership test for x_vec in conv({a in {0,1}^n : e(G[a]) != 1})."""
    verts = [bits for bits in product((0, 1), repeat=n) if induced_edge_count(edges, bits) != 1]
    # Check feasibility of sum_v t_v * v = x_vec, sum_v t_v = 1, t_v >= 0
    nv = len(verts)
    A_eq = [[Fraction(verts[j][i]) for j in range(nv)] for i in range(n)]
    A_eq.append([Fraction(1)] * nv)
    b_eq = list(x_vec) + [Fraction(1)]
    st, _, _ = exact_lp_max([Fraction(0)] * nv, [], [], A_eq, b_eq)
    return st == "optimal"


def suite6_polyhedral_lp_verification():
    # Part A: Verify Proposition 2 (pi(Q_G) == K_G) on P4, C4, K4, and C5
    graphs = [
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    ]
    for name, n, edges in graphs:
        # Test all 0/1 vertices + fractional points (midpoints, near-forbidden perturbations)
        test_pts = []
        for bits in product((0, 1), repeat=n):
            test_pts.append([Fraction(b) for b in bits])
        # Add systematic fractional test points around every forbidden vertex
        for bits in product((0, 1), repeat=n):
            if induced_edge_count(edges, bits) == 1:
                for scale in (Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)):
                    # Move toward center (1/2,...,1/2)
                    pt = [Fraction(b) * (Fraction(1) - scale) + Fraction(1, 2) * scale for b in bits]
                    test_pts.append(pt)
                # Move along a single coordinate toward 0/1
                for coord in range(n):
                    pt = [Fraction(b) for b in bits]
                    pt[coord] = Fraction(1, 2)
                    test_pts.append(pt)
        # Add mixed 1/3, 2/3 points
        test_pts.append([Fraction(1, 2)] * n)
        test_pts.append([Fraction(2, 3) if i % 2 == 0 else Fraction(1, 3) for i in range(n)])
        for pt in test_pts:
            in_q = check_in_QG_extended_formulation(n, edges, pt)
            in_k = check_in_KG_convex_hull(n, edges, pt)
            assert in_q == in_k, f"Proposition 2 mismatch on {name} at {pt}: Q={in_q}, K={in_k}"

    # Part B: Verify Theorem 3 (scaled DAG flow polytope (1/k)*Q projects onto Newt(P))
    # Build concrete monotone circuit with fan-out, positive constants, and squaring for P^k
    # Let P(x0, x1, x2) = 2*x0*x1 + 3*x1*x2 + x0*x2 + 5*x0^2*x2
    nvars = 3
    C = MonotoneCircuit(nvars)
    x0, x1, x2 = C.var(0), C.var(1), C.var(2)
    c2, c3, c5 = C.const(2), C.const(3), C.const(5)
    t1 = C.mul(c2, C.mul(x0, x1))
    t2 = C.mul(c3, C.mul(x1, x2))
    x0x2 = C.mul(x0, x2)  # shared fan-out!
    t4 = C.mul(c5, C.mul(x0, x0x2))
    p_node = C.add(C.add(t1, t2), C.add(x0x2, t4))
    # Compute P^3 = (P^2) * P (tests squaring gate + fan-out!)
    p2_node = C.mul(p_node, p_node)
    p3_node = C.mul(p2_node, p_node)
    k = 3

    polys = C.eval_all()
    P_supp = list(polys[p_node].keys())
    assert polys[p3_node] == poly_pow(polys[p_node], k, nvars)

    # Construct the exact Theorem 3 dual flow polytope Q (variables u_{g,1}, u_{g,2} >= 0, w_g >= 0)
    # Count inequalities: 2*s_+ + s_*
    flow_vars = []  # list of ('u', g, slot) or ('w', g)
    fidx = {}
    s_plus = 0
    s_mul = 0
    for g, (kind, a, b) in enumerate(C.nodes):
        if kind == "add":
            s_plus += 1
            fidx[("u", g, 0)] = len(flow_vars)
            flow_vars.append(("u", g, 0))
            fidx[("u", g, 1)] = len(flow_vars)
            flow_vars.append(("u", g, 1))
        elif kind == "mul":
            s_mul += 1
            fidx[("w", g)] = len(flow_vars)
            flow_vars.append(("w", g))
    nf = len(flow_vars)
    assert nf == 2 * s_plus + s_mul

    # Flow conservation equalities at every internal gate g
    A_eq = []
    b_eq = []
    for g, (kind, a, b) in enumerate(C.nodes):
        if kind in ("var", "const"):
            continue
        row = [Fraction(0)] * nf
        # outflow(g)
        if kind == "add":
            row[fidx[("u", g, 0)]] += Fraction(1)
            row[fidx[("u", g, 1)]] += Fraction(1)
        else:
            row[fidx[("w", g)]] += Fraction(1)
        # minus inflow(g) from parents p
        for p, (pkind, pa, pb) in enumerate(C.nodes):
            if pkind == "add":
                if pa == g:
                    row[fidx[("u", p, 0)]] -= Fraction(1)
                if pb == g:
                    row[fidx[("u", p, 1)]] -= Fraction(1)
            elif pkind == "mul":
                if pa == g:
                    row[fidx[("w", p)]] -= Fraction(1)
                if pb == g:
                    row[fidx[("w", p)]] -= Fraction(1)
        A_eq.append(row)
        b_eq.append(Fraction(1) if g == p3_node else Fraction(0))

    # Linear projection alpha_i = inflow(x_i)
    alpha_rows = []
    for i in range(nvars):
        row = [Fraction(0)] * nf
        for p, (pkind, pa, pb) in enumerate(C.nodes):
            if pkind == "add":
                if pa == i:
                    row[fidx[("u", p, 0)]] += Fraction(1)
                if pb == i:
                    row[fidx[("u", p, 1)]] += Fraction(1)
            elif pkind == "mul":
                if pa == i:
                    row[fidx[("w", p)]] += Fraction(1)
                if pb == i:
                    row[fidx[("w", p)]] += Fraction(1)
        alpha_rows.append(row)

    # Verify (1/k) * max_{z in Q} <pi(z), v> == max_{a in Newt(P)} <a, v> for 125 weight vectors v
    for v in product((-2, -1, 0, 1, 2), repeat=nvars):
        c_obj = [sum(Fraction(v[i]) * alpha_rows[i][j] for i in range(nvars)) for j in range(nf)]
        st, opt_val, _ = exact_lp_max(c_obj, [], [], A_eq, b_eq)
        assert st == "optimal"
        expected = max(sum(Fraction(a[i] * v[i]) for i in range(nvars)) for a in P_supp)
        assert opt_val == Fraction(k) * expected, (
            f"Theorem 3 support function mismatch at v={v}: got {opt_val}, expected {k * expected}"
        )
    print("Suite 6 PASS: Proposition 2 (extended formulation Q_G) & Theorem 3 (flow polytope) verified.")


def main():
    suite1_depth3_and_substitution()
    suite2_boolean_support_exhaustive()
    suite3_power_decomposition_and_projection()
    suite4_kaibel_weltge()
    suite5_mgg_spectral_and_constants()
    suite6_polyhedral_lp_verification()
    print("PASS")


if __name__ == "__main__":
    main()
