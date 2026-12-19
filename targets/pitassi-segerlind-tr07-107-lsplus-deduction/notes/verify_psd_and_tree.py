"""Independent check of:
  (A) The exact rational PSD decomposition of M (no floating point, no LDL^T needed):
      M = (1, z)(1, z)^T + alpha_X * Pi_X + alpha_Y * Pi_Y + beta * q q^T
      with alpha_X > 0, alpha_Y > 0, beta > 0.
  (B) Full tree-like LS_0 derivation DAG verification using ONLY multipliers X_j and (1 - X_j)
      (no implicit multiplier 1), every non-axiom node used AT MOST ONCE (even across terms
      of the same N_0-cut!), verified non-commutatively against Definition 2.9(2) of TR07-107.
"""
from fractions import Fraction


def check_psd_decomp(n, m, n_orig=None, m_orig=None, num_fixed_Y1=0):
    if n_orig is None:
        n_orig = n
    if m_orig is None:
        m_orig = m
    D = m * n * (n - 1) + 1
    x = Fraction(2 * m * (n - 1), D)
    y = Fraction((m - 1) * n * (n - 1) + 1, D)
    u = Fraction(2 * m, D)
    v = Fraction((m - 2) * n * (n - 1) + 1, D)
    w = Fraction(2 * (m - 1) * (n - 1), D)

    sz = 1 + n_orig + m_orig
    free_X = list(range(1, 1 + n))
    free_Y = list(range(1 + n_orig, 1 + n_orig + m))
    fixed_Y1 = list(range(1 + n_orig + m, 1 + n_orig + m + num_fixed_Y1))

    z = [Fraction(0)] * sz
    z[0] = Fraction(1)
    for i in free_X:
        z[i] = x
    for j in free_Y:
        z[j] = y
    for j in fixed_Y1:
        z[j] = Fraction(1)

    M = [[Fraction(0)] * sz for _ in range(sz)]
    M[0][0] = Fraction(1)
    for i in free_X:
        M[0][i] = M[i][0] = M[i][i] = x
    for j in free_Y:
        M[0][j] = M[j][0] = M[j][j] = y
    for j in fixed_Y1:
        for k in range(sz):
            M[j][k] = M[k][j] = z[k]
    for i1 in free_X:
        for i2 in free_X:
            if i1 != i2:
                M[i1][i2] = u
    for j1 in free_Y:
        for j2 in free_Y:
            if j1 != j2:
                M[j1][j2] = v
    for i in free_X:
        for j in free_Y:
            M[i][j] = M[j][i] = w

    alpha_X = Fraction(2 * m * (n - 2), D)
    alpha_Y = Fraction(n * (n - 1), D)
    beta = Fraction(n - 1, n * m * D * D)
    assert alpha_X > 0 and alpha_Y > 0 and beta > 0

    q = [Fraction(0)] * sz
    for i in free_X:
        q[i] = Fraction(2 * m)
    for j in free_Y:
        q[j] = Fraction(-n)

    for a in range(sz):
        for b in range(sz):
            rhs = z[a] * z[b] + beta * q[a] * q[b]
            if a in free_X and b in free_X:
                rhs += alpha_X * ((Fraction(1) if a == b else Fraction(0)) - Fraction(1, n))
            if a in free_Y and b in free_Y:
                rhs += alpha_Y * ((Fraction(1) if a == b else Fraction(0)) - Fraction(1, m))
            assert M[a][b] == rhs

    def check_K(vec):
        z0 = vec[0]
        assert z0 >= 0
        for idx in range(1, sz):
            assert 0 <= vec[idx] <= z0
        xs = vec[1 : 1 + n_orig]
        ys = vec[1 + n_orig : sz]
        assert sum(xs) >= z0
        sy = sum(ys)
        for xv in xs:
            assert xv + sy <= m_orig * z0

    for k in range(sz):
        col = [M[a][k] for a in range(sz)]
        diff = [M[a][0] - M[a][k] for a in range(sz)]
        check_K(col)
        check_K(diff)
        if z[k] == 0:
            assert all(c == 0 for c in col)
        if z[k] == 1:
            assert col == z


def nc_add(p, q):
    out = dict(p)
    for k, v in q.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def nc_mul(p, q):
    out = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            key = m1 + m2
            nv = out.get(key, 0) + c1 * c2
            if nv == 0:
                out.pop(key, None)
            else:
                out[key] = nv
    return out


def check_strict_tree_ls0(m):
    """Verify strict tree-like LS_0 derivation of C = m - 1 - sum Y_j >= 0 from I_{n, m} (n = m + 2),
    using ONLY literal multipliers Z and (1 - Z) from Def 2.9(2), with zero reuse of non-axiom nodes!"""
    n = m + 2
    def var(name): return {(name,): 1}
    def const(c): return {(): c} if c != 0 else {}
    def neg(p): return {k: -v for k, v in p.items()}
    def add(*ps):
        r = {}
        for p in ps:
            r = nc_add(r, p)
        return r
    def key(p): return tuple(sorted(p.items()))

    axioms = set()
    for i in range(1, n + 1):
        axioms.add(key(var(f"X{i}")))
        axioms.add(key(add(const(1), neg(var(f"X{i}")))))
    for j in range(1, m + 1):
        axioms.add(key(var(f"Y{j}")))
        axioms.add(key(add(const(1), neg(var(f"Y{j}")))))
    ax_sumX = add(const(-1), *[var(f"X{i}") for i in range(1, n + 1)])
    axioms.add(key(ax_sumX))
    ax_clause = {}
    for i in range(1, n + 1):
        p = add(const(m), neg(var(f"X{i}")), *[neg(var(f"Y{j}")) for j in range(1, m + 1)])
        ax_clause[i] = p
        axioms.add(key(p))

    all_vars = [f"X{i}" for i in range(1, n + 1)] + [f"Y{j}" for j in range(1, m + 1)]
    valid_mults = {key(var(v)) for v in all_vars} | {key(add(const(1), neg(var(v)))) for v in all_vars}

    nodes = []
    use_count = {}

    def add_node(poly, terms, lambdas):
        # terms: list of (parent_id_or_axiom_poly, mult_poly)
        acc = {}
        for par, mul_p in terms:
            assert key(mul_p) in valid_mults, f"invalid literal multiplier: {mul_p}"
            if isinstance(par, int):
                p_poly = nodes[par][1]
                use_count[par] = use_count.get(par, 0) + 1
            else:
                assert key(par) in axioms, f"missing axiom {par}"
                p_poly = par
            acc = nc_add(acc, nc_mul(p_poly, mul_p))
        for vname, lam in lambdas.items():
            if lam != 0:
                acc = nc_add(acc, {(vname, vname): lam, (vname,): -lam})
        assert acc == poly, f"N0 cut mismatch:\n  got: {acc}\n  exp: {poly}"
        nid = len(nodes)
        nodes.append((nid, poly, len(terms)))
        return nid

    C = add(const(m - 1), *[neg(var(f"Y{j}")) for j in range(1, m + 1)])

    # Step 0: derive H_0 = C + sum_{i=1}^n X_i >= 0 in ONE N_0-cut using ONLY initial axioms and X_1, (1-X_1)!
    h0_axioms = [ax_sumX] + [add(const(1), neg(var(f"Y{j}"))) for j in range(1, m + 1)]
    h0_terms = []
    for ax in h0_axioms:
        h0_terms.append((ax, var("X1")))
        h0_terms.append((ax, add(const(1), neg(var("X1")))))
    cur_H_poly = add(C, *[var(f"X{i}") for i in range(1, n + 1)])
    cur_H = add_node(cur_H_poly, h0_terms, {})

    # Steps k = 1..n: derive H_k from H_{k-1} in ONE N_0-cut (using H_{k-1} strictly ONCE!)
    for k in range(1, n + 1):
        Xk = var(f"X{k}")
        one_m_Xk = add(const(1), neg(Xk))
        terms = [(cur_H, one_m_Xk), (ax_clause[k], Xk)]
        for i in range(k + 1, n + 1):
            terms.append((var(f"X{i}"), Xk))
        nxt = add(C, *[var(f"X{i}") for i in range(k + 1, n + 1)])
        cur_H = add_node(nxt, terms, {f"X{k}": 2})
        cur_H_poly = nxt

    assert cur_H_poly == C
    for nid, cnt in use_count.items():
        assert cnt <= 1, f"Non-axiom node {nid} used {cnt} times!"
    # Total leaf-axiom multiplications across all nodes:
    total_terms = sum(nt for _, _, nt in nodes)
    max_coeff = max(abs(c) for _, p, _ in nodes for c in p.values())
    assert len(nodes) == n + 1
    assert total_terms == 2 * (m + 1) + sum((n - k + 2) for k in range(1, n + 1))
    assert max_coeff == max(1, m - 1) if m >= 2 else max_coeff == 1
    # Check bit-size of all inequalities in the derivation (coefficients in binary):
    return len(nodes), total_terms, max_coeff


def main():
    print("A. Checking exact rational PSD decomposition & ALL Def 2.15(1-3) conditions...")
    cnt = 0
    for m in range(2, 12):
        for n in range(3, 14):
            for fy in range(0, 3):
                check_psd_decomp(n, m, n_orig=n + 1, m_orig=m + fy, num_fixed_Y1=fy)
                cnt += 1
    print(f"   [OK] Passed on {cnt} (n, m, fy) tuples!")

    print("B. Checking strict tree-like LS_0 derivation (only X_j / 1-X_j multipliers, zero reuse)...")
    for m in range(1, 15):
        n_nodes, n_terms, max_c = check_strict_tree_ls0(m)
        if m in (1, 2, 3, 5, 10, 14):
            print(f"   [OK] m={m:2d} (N={2*m+2:2d}): N0-cut nodes={n_nodes:2d}, total lifted terms={n_terms:3d}, max|coeff|={max_c}")
    print("ALL INDEPENDENT CHECKS PASSED 100%!")


if __name__ == "__main__":
    main()
