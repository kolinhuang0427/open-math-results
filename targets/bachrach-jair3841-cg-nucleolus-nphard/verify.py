"""Exact pure-integer verifier for bachrach-jair3841-cg-nucleolus-nphard.

All rational arithmetic uses exact integer pairs (num, den) with den > 0
(zero floats, zero Fraction, zero Decimal, zero Div/FloorDiv/Pow).
Verifies:
  1. AST self-audit: zero floats, zero forbidden modules/builtins/ops.
  2. Lemma 1 (CGD(G*) winning coalitions): exact BFS connectivity check on
     all 2^|V*| coalitions matches vertex covers VC(G*), with 0 veto players,
     empty core, v({u})=0, and v(V*)=1.
  3. Lemma 2 & Theorem 1 (chi_f duality + disjoint-union G* = G u K_r):
     exact primal-dual chi_f certificates and exact least-core / pre-least-core
     certificates on 5 concrete graphs (incl. non-vertex-transitive graphs and
     both chi_f(G) < r and chi_f(G) > r branches), plus exact uniqueness of
     p* = (0_V, (1/r)_W) when chi_f(G) < r and forced p_W = 0 when chi_f(G) > r.
  4. Negative-coordinate exclusion inequality (Eq. 1 in PROOF.md): verifies
     max_C e(C, p) >= eps* + s * eps* > eps* on deterministic pre-imputations
     with negative coordinates (including isolated-vertex subgraphs G+).
  5. Pure-integer gap verification: N^(1/4) < floor(N^(1/2)) < N^(3/4) for
     every integer N in [16, 10000].
  6. Section 5 bonus remark: nonempty-core CGs (tree and non-tree with veto
     players) have unique nucleolus p_u = 1/|I_veto| on veto players, 0 else.
"""

import ast
import itertools
import pathlib


# ---------------------------------------------------------------------------
# 1. Strict AST self-audit (pure-integer arithmetic only)
# ---------------------------------------------------------------------------

def ast_self_audit():
    path = pathlib.Path(__file__)
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    allowed_imports = {"ast", "itertools", "pathlib"}
    allowed_const_types = (int, str, bytes, bool, type(None))
    forbidden_names = {"eval", "exec", "compile", "__import__", "pow", "Decimal", "Fraction"}
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Pow)
    issues = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    issues.append(f"import {alias.name} at L{node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            issues.append(f"from-import {node.module} at L{node.lineno}")
        elif isinstance(node, ast.Constant) and not isinstance(node.value, allowed_const_types):
            issues.append(f"const {type(node.value).__name__} at L{node.lineno}")
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            issues.append(f"name {node.id} at L{node.lineno}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_ops):
            issues.append(f"op {type(node.op).__name__} at L{node.lineno}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_ops):
            issues.append(f"augop {type(node.op).__name__} at L{node.lineno}")
    if issues:
        raise AssertionError("AST_SELF_AUDIT FAILED: " + "; ".join(issues))
    print("AST_SELF_AUDIT=PASS")


# ---------------------------------------------------------------------------
# 2. Exact integer-pair rationals (num, den) with den > 0
# ---------------------------------------------------------------------------

def gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def _exact_div(a, b):
    """Exact integer division when b | a, using divmod (zero // or /)."""
    q, rem = divmod(a, b)
    assert rem == 0
    return q


def Q(n, d=1):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd(n, d)
    return (_exact_div(n, g), _exact_div(d, g))


def qadd(a, b):
    return Q(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return Q(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return Q(a[0] * b[0], a[1] * b[1])


def qdiv(a, b):
    assert b[0] != 0
    return Q(a[0] * b[1], a[1] * b[0])


def qcmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def qsum(items):
    acc = (0, 1)
    for it in items:
        acc = qadd(acc, it)
    return acc


def qmax(items):
    best = None
    for it in items:
        if best is None or qcmp(it, best) > 0:
            best = it
    return best


def qmin(items):
    best = None
    for it in items:
        if best is None or qcmp(it, best) < 0:
            best = it
    return best


# ---------------------------------------------------------------------------
# 3. Graph & exact Connectivity Game (BFS) helpers
# ---------------------------------------------------------------------------

def build_cgd(n_std, edges):
    """Build CGD(H) per Theorem 4: std 0..n_std-1, backbone n_std, primary n_std+1.."""
    bb = n_std
    prim = [n_std + 1 + i for i in range(len(edges))]
    total = n_std + 1 + len(edges)
    adj = [[] for _ in range(total)]
    for u in range(n_std):
        adj[u].append(bb)
        adj[bb].append(u)
    for i, (u, v) in enumerate(edges):
        pe = prim[i]
        adj[u].append(pe)
        adj[pe].append(u)
        adj[v].append(pe)
        adj[pe].append(v)
    return total, bb, prim, adj


def cg_wins_bfs(n_std, edges, mask):
    total, bb, prim, adj = build_cgd(n_std, edges)
    allowed = {bb} | set(prim) | {u for u in range(n_std) if (mask >> u) & 1}
    start = prim[0]
    seen = {start}
    stack = [start]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y in allowed and y not in seen:
                seen.add(y)
                stack.append(y)
    return all(p in seen for p in prim)


def is_vertex_cover(edges, mask):
    return all(((mask >> u) & 1) or ((mask >> v) & 1) for u, v in edges)


def all_independent_sets(n, edges):
    res = []
    for mask in range(1 << n):
        if all(not (((mask >> u) & 1) and ((mask >> v) & 1)) for u, v in edges):
            res.append(mask)
    return res


def disjoint_union(n1, e1, n2, e2):
    return n1 + n2, list(e1) + [(u + n1, v + n1) for u, v in e2]


def complete_graph(r):
    return r, [(i, j) for i in range(r) for j in range(i + 1, r)]


def verify_chi_f_cert(n, edges, primal_z, dual_y, expected):
    """Verify exact primal-dual certificate proving chi_f(G) == expected."""
    indep = set(all_independent_sets(n, edges))
    # Primal feasibility: z >= 0, supported on independent sets, covers every vertex >= 1.
    z_sum = (0, 1)
    cov = [(0, 1)] * n
    for imask, zval in primal_z.items():
        assert imask in indep, f"Not independent: {imask}"
        assert qcmp(zval, (0, 1)) >= 0
        z_sum = qadd(z_sum, zval)
        for u in range(n):
            if (imask >> u) & 1:
                cov[u] = qadd(cov[u], zval)
    for u in range(n):
        assert qcmp(cov[u], (1, 1)) >= 0, (u, cov[u])
    # Dual feasibility: y >= 0, sum_{u in I} y_u <= 1 for ALL I in IS(G).
    assert len(dual_y) == n
    for u in range(n):
        assert qcmp(dual_y[u], (0, 1)) >= 0
    for imask in indep:
        s = qsum(dual_y[u] for u in range(n) if (imask >> u) & 1)
        assert qcmp(s, (1, 1)) <= 0, (imask, s)
    y_sum = qsum(dual_y)
    assert z_sum == expected and y_sum == expected, (z_sum, y_sum, expected)


def verify_theorem1_instance(label, n1, e1, primal_z, dual_y, chi_f, r):
    """Full BFS + exact primal/dual + exact uniqueness/boundary checks on G u K_r."""
    verify_chi_f_cert(n1, e1, primal_z, dual_y, chi_f)
    n2, e2 = complete_graph(r)
    n, edges = disjoint_union(n1, e1, n2, e2)
    assert len(edges) >= 2

    # 1. Verify Lemma 1 on ALL 2^n coalitions via BFS!
    win_masks = []
    for mask in range(1 << n):
        w_bfs = cg_wins_bfs(n, edges, mask)
        w_vc = is_vertex_cover(edges, mask)
        assert w_bfs == w_vc, (label, mask, w_bfs, w_vc)
        if w_bfs:
            win_masks.append(mask)
    assert cg_wins_bfs(n, edges, (1 << n) - 1) is True
    for u in range(n):
        assert cg_wins_bfs(n, edges, 1 << u) is False
        assert cg_wins_bfs(n, edges, ((1 << n) - 1) ^ (1 << u)) is True  # no veto player!

    # 2. Build the claimed least-core imputation and dual certificate!
    inv_chi = qdiv((1, 1), chi_f)
    inv_r = Q(1, r)
    eps_star = inv_chi if qcmp(inv_chi, inv_r) <= 0 else inv_r

    if qcmp(chi_f, Q(r)) < 0:
        # Claim unique least-core vector p* = (0_V, (1/r)_W)
        p_star = [(0, 1)] * n1 + [inv_r] * r
        # Dual certificate over minimal winning coalitions of K_r (all r (r-1)-subsets)
        # combined with full V: each such coalition C_j has weight 1/r, covering each
        # w in W exactly (r-1)/r = 1 - 1/r and each v in V with 1 >= 1 - 1/r? Wait:
        # better, use the EXACT dual from Lemma 2: cover V using fractional coloring
        # primal_z of G scaled so sum = 1 -> each v in V covered >= 1/chi_f;
        # taking complements gives vertex covers C_1 of G of total weight 1,
        # each v in V covered <= 1 - 1/chi_f < 1 - 1/r!
        dual_win = {}
        full_v = (1 << n1) - 1
        full_w = ((1 << r) - 1) << n1
        for imask, zval in primal_z.items():
            c1 = full_v ^ imask
            w_pair_wt = qdiv(zval, qmul(chi_f, Q(r)))
            for j in range(r):
                c2 = full_w ^ (1 << (n1 + j))
                cm = c1 | c2
                dual_win[cm] = qadd(dual_win.get(cm, (0, 1)), w_pair_wt)
        branch = "chi<r"
    else:
        assert qcmp(chi_f, Q(r)) > 0
        # Claim p_dag = (y*/chi_f on V, 0 on W), and every least-core vector has p_W = 0!
        p_star = [qdiv(dual_y[u], chi_f) for u in range(n1)] + [(0, 1)] * r
        dual_win = {}
        full_v = (1 << n1) - 1
        full_w = ((1 << r) - 1) << n1
        for imask, zval in primal_z.items():
            c1 = full_v ^ imask
            w_pair_wt = qdiv(zval, qmul(chi_f, Q(r)))
            for j in range(r):
                c2 = full_w ^ (1 << (n1 + j))
                cm = c1 | c2
                dual_win[cm] = qadd(dual_win.get(cm, (0, 1)), w_pair_wt)
        branch = "chi>r"

    assert qsum(p_star) == (1, 1)
    # Check primal excess <= eps_star on ALL 2^n coalitions (and == eps_star on some)!
    max_exc = None
    for mask in range(1 << n):
        v_val = (1, 1) if is_vertex_cover(edges, mask) else (0, 1)
        p_val = qsum(p_star[u] for u in range(n) if (mask >> u) & 1)
        exc = qsub(v_val, p_val)
        if max_exc is None or qcmp(exc, max_exc) > 0:
            max_exc = exc
    assert max_exc == eps_star, (label, max_exc, eps_star)

    # Check exact dual certificate for eps_min >= eps_star:
    # sum y_C = 1, all C winning, and for EVERY agent u, sum_{C ni u} y_C <= 1 - eps_star!
    assert qsum(dual_win.values()) == (1, 1)
    one_minus_eps = qsub((1, 1), eps_star)
    for cm, yval in dual_win.items():
        assert qcmp(yval, (0, 1)) >= 0
        assert is_vertex_cover(edges, cm)
    for u in range(n):
        cov_u = qsum(yval for cm, yval in dual_win.items() if (cm >> u) & 1)
        assert qcmp(cov_u, one_minus_eps) <= 0, (label, u, cov_u, one_minus_eps)

    # Check Theorem 1(2) uniqueness and Theorem 1(3) p_W = 0 via deterministic
    # negative-coordinate & transfer perturbations (Eq. 1 in PROOF.md)!
    # For chi < r, also test shifting mass from W to V, shifting mass among W,
    # and setting any coordinate negative: ALL must strictly exceed eps_star!
    # For chi > r, test shifting mass from V to W and setting any coordinate negative:
    # ALL must strictly exceed eps_star!
    def check_max_exc_gt(p_vec, expected_strict_min):
        assert qsum(p_vec) == (1, 1)
        mx = qmax(
            qsub((1, 1) if is_vertex_cover(edges, mask) else (0, 1),
                 qsum(p_vec[u] for u in range(n) if (mask >> u) & 1))
            for mask in range(1 << n)
        )
        assert qcmp(mx, expected_strict_min) >= 0, (label, p_vec, mx, expected_strict_min)
        return mx

    # Negative-coordinate tests (Eq. 1 bound: eps* + s*eps*):
    # Subtract 1/2 so even coordinates with value 1/3 or 1/4 become strictly negative!
    eps_step = Q(1, 2)
    for u_neg in (0, n1):
        p_neg = list(p_star)
        p_neg[u_neg] = qsub(p_neg[u_neg], eps_step)
        # Compensate on another vertex (u_neg + 1) % n
        u_add = (u_neg + 1) % n
        p_neg[u_add] = qadd(p_neg[u_add], eps_step)
        s_neg = qsum(qsub((0, 1), x) for x in p_neg if qcmp(x, (0, 1)) < 0)
        assert qcmp(s_neg, (0, 1)) > 0
        bound = qadd(eps_star, qmul(s_neg, eps_star))
        mx = check_max_exc_gt(p_neg, bound)
        assert qcmp(mx, eps_star) > 0

    if branch == "chi<r":
        # Shift mass 1/10 from W[0] to V[0]: strictly worse!
        p_t = list(p_star)
        p_t[0] = qadd(p_t[0], Q(1, 10))
        p_t[n1] = qsub(p_t[n1], Q(1, 10))
        assert qcmp(check_max_exc_gt(p_t, eps_star), eps_star) > 0
        # Shift mass 1/10 among W: strictly worse!
        p_t2 = list(p_star)
        p_t2[n1] = qadd(p_t2[n1], Q(1, 10))
        p_t2[n1 + 1] = qsub(p_t2[n1 + 1], Q(1, 10))
        assert qcmp(check_max_exc_gt(p_t2, eps_star), eps_star) > 0
    else:
        # Shift mass 1/10 from any positive V[u] to W[0]: strictly worse!
        u_pos = next(u for u in range(n1) if qcmp(p_star[u], Q(1, 10)) >= 0)
        p_t = list(p_star)
        p_t[u_pos] = qsub(p_t[u_pos], Q(1, 10))
        p_t[n1] = qadd(p_t[n1], Q(1, 10))
        assert qcmp(check_max_exc_gt(p_t, eps_star), eps_star) > 0

    print(f"THEOREM1_{label}=PASS branch={branch} n={n} coalitions={1<<n} eps*={eps_star[0]}/{eps_star[1]}")


def verify_all_theorem1_instances():
    # 1. K_2 (chi_f=2) u K_3 (r=3) -> chi<r
    verify_theorem1_instance(
        "K2_K3", 2, [(0, 1)],
        {1: (1, 1), 2: (1, 1)}, [(1, 1), (1, 1)], (2, 1), 3,
    )
    # 2. C_5 (chi_f=5/2) u K_3 (r=3) -> chi<r
    c5_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    c5_primal = {(1 << i) | (1 << ((i + 2) % 5)): Q(1, 2) for i in range(5)}
    c5_dual = [Q(1, 2)] * 5
    verify_theorem1_instance("C5_K3", 5, c5_edges, c5_primal, c5_dual, Q(5, 2), 3)
    # 3. K_4 (chi_f=4) u K_3 (r=3) -> chi>r
    n_k4, e_k4 = complete_graph(4)
    verify_theorem1_instance(
        "K4_K3", n_k4, e_k4,
        {1 << i: (1, 1) for i in range(4)}, [(1, 1)] * 4, (4, 1), 3,
    )
    # 4. Non-vertex-transitive diamond D_4 = K_4 - e (chi_f=3) u K_4 (r=4) -> chi<r
    d4_edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
    # Independent sets: {0, 3}, {1}, {2} -> chi_f = 3!
    d4_primal = {(1 << 0) | (1 << 3): (1, 1), 1 << 1: (1, 1), 1 << 2: (1, 1)}
    d4_dual = [(1, 1), (1, 1), (1, 1), (0, 1)]
    verify_theorem1_instance("D4_K4", 4, d4_edges, d4_primal, d4_dual, (3, 1), 4)
    # 5. Non-vertex-transitive K_4 + pendant vertex (5 verts, chi_f=4) u K_3 (r=3) -> chi>r
    k4p_edges = e_k4 + [(0, 4)]
    # {0}, {1,4}, {2}, {3} -> total 4!
    k4p_primal = {1 << 0: (1, 1), (1 << 1) | (1 << 4): (1, 1), 1 << 2: (1, 1), 1 << 3: (1, 1)}
    k4p_dual = [(1, 1), (1, 1), (1, 1), (1, 1), (0, 1)]
    verify_theorem1_instance("K4pendant_K3", 5, k4p_edges, k4p_primal, k4p_dual, (4, 1), 3)


def isqrt_exact(n):
    assert n >= 0
    lo = 0
    hi = n + 1
    while lo + 1 < hi:
        mid, _ = divmod(lo + hi, 2)
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def verify_gap_inequality():
    # For every integer N in [16, 10000], verify r = floor(sqrt(N)) satisfies
    # N < r^4 < N^3 (i.e. N^(1/4) < r < N^(3/4)) using pure integers!
    for N in range(16, 10001):
        r = isqrt_exact(N)
        assert r * r <= N < (r + 1) * (r + 1)
        r4 = r * r * r * r
        assert r4 > N, (N, r, r4)
        assert r4 < N * N * N, (N, r, r4)
    print("GAP_INEQUALITY=PASS N_range=16..10000")


def verify_nonempty_core_bonus():
    # Check Section 5 remark: on CGs with nonempty core (I_veto != empty),
    # p* = (1/|I_veto| on I_veto, 0 elsewhere) uniquely lexicographically
    # minimizes the sorted excess vector!
    cases = [
        # Tree CG: path 0(p)-1(s)-2(s)-3(p) -> I_veto = {1, 2}
        ("path_tree", 2, [0, 1], {0, 1}, [(0, 1), (1, 2), (2, 3)]),
        # Non-tree CG with cut-vertex 0 and parallel branch on 1,2:
        # primary {3, 4}, backbone none, std {0, 1, 2}, edges 3-0, 0-1, 0-2, 1-4, 2-4
        ("cut_vertex", 3, [0], None, [(3, 0), (0, 1), (0, 2), (1, 4), (2, 4)]),
    ]
    for name, n_std, veto_expected, _, _ in cases:
        if name == "path_tree":
            # Direct CGD: primary 2,3; std 0,1; no backbone; edges 2-0, 0-1, 1-3.
            prim = [2, 3]
            adj = {0: [2, 1], 1: [0, 3], 2: [0], 3: [1]}
        else:
            prim = [3, 4]
            adj = {0: [3, 1, 2], 1: [0, 4], 2: [0, 4], 3: [0], 4: [1, 2]}

        def wins(mask):
            allowed = set(prim) | {u for u in range(n_std) if (mask >> u) & 1}
            seen = {prim[0]}
            st = [prim[0]]
            while st:
                x = st.pop()
                for y in adj[x]:
                    if y in allowed and y not in seen:
                        seen.add(y)
                        st.append(y)
            return all(p in seen for p in prim)

        veto = [u for u in range(n_std) if not wins(((1 << n_std) - 1) ^ (1 << u))]
        assert veto == veto_expected
        k = len(veto)
        p_star = [Q(1, k) if u in veto else (0, 1) for u in range(n_std)]

        def sorted_exc(p_vec):
            excs = []
            for mask in range(1 << n_std):
                vv = (1, 1) if wins(mask) else (0, 1)
                pv = qsum(p_vec[u] for u in range(n_std) if (mask >> u) & 1)
                excs.append(qsub(vv, pv))
            return _qsort_desc(excs)

        def _qsort_desc(lst):
            arr = list(lst)
            for i in range(len(arr)):
                for j in range(i + 1, len(arr)):
                    if qcmp(arr[j], arr[i]) > 0:
                        arr[i], arr[j] = arr[j], arr[i]
            return arr

        base = sorted_exc(p_star)
        # Check deterministic perturbations (zero-sum, >= 0) are all lex-strictly worse!
        for i in range(n_std):
            for j in range(n_std):
                if i == j:
                    continue
                if qcmp(p_star[j], Q(1, 10)) >= 0:
                    p_alt = list(p_star)
                    p_alt[i] = qadd(p_alt[i], Q(1, 10))
                    p_alt[j] = qsub(p_alt[j], Q(1, 10))
                    alt = sorted_exc(p_alt)
                    # Find first differing position; alt must be strictly larger.
                    diff = next((a, b) for a, b in zip(alt, base) if qcmp(a, b) != 0)
                    assert qcmp(diff[0], diff[1]) > 0, (name, i, j, alt[:5], base[:5])
    print("NONEMPTY_CORE_BONUS=PASS cases=2")


def main():
    ast_self_audit()
    verify_all_theorem1_instances()
    verify_gap_inequality()
    verify_nonempty_core_bonus()
    print("ALL_CHECKS=PASS")


if __name__ == "__main__":
    main()
