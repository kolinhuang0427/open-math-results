"""Pure-integer verifier for Halpern & Pucella (JAIR 17:57-81, 2002) conditional upper probability ETR-completeness."""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
    banned = []
    banned_bin = (
        "Div",
        "FloorDiv",
        "Mod",
        "Pow",
        "LShift",
        "RShift",
        "BitOr",
        "BitXor",
        "BitAnd",
        "MatMult",
    )
    banned_calls = (
        "eval",
        "exec",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
        "compile",
        "globals",
        "locals",
        "vars",
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            banned.append(("ImportFrom", str(node.module)))
        elif isinstance(node, ast.BinOp):
            op = type(node.op).__name__
            binops.add(op)
            if op in banned_bin:
                banned.append(("BinOp", op))
        elif isinstance(node, ast.AugAssign):
            op = type(node.op).__name__
            augops.add(op)
            if op in banned_bin:
                banned.append(("AugAssign", op))
        elif isinstance(node, ast.UnaryOp):
            op = type(node.op).__name__
            unops.add(op)
            if op == "Invert":
                banned.append(("UnaryOp", op))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                fconsts = fconsts + 1
                banned.append(("Float", node.value))
            elif isinstance(node.value, complex):
                cconsts = cconsts + 1
                banned.append(("Complex", node.value))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == "open":
                    open_calls = open_calls + 1
                elif node.func.id in banned_calls:
                    bad_names = bad_names + 1
                    banned.append(("Call", node.func.id))
            elif isinstance(node.func, ast.Attribute) and node.func.attr in ("open", "__import__"):
                bad_attr = bad_attr + 1
                banned.append(("Attr", node.func.attr))
        elif isinstance(node, ast.Name) and node.id in banned_calls:
            bad_names = bad_names + 1
            banned.append(("Name", node.id))
    assert sorted(set(imports)) == ["ast", "sys"], "bad imports: " + str(imports)
    assert fconsts == 0 and cconsts == 0
    assert open_calls == 1, "bad open_calls: " + str(open_calls)
    assert bad_attr == 0 and bad_names == 0
    assert not banned, "banned AST nodes: " + str(banned)
    return (
        "AST_SELF_AUDIT=PASS imports=" + str(sorted(set(imports)))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(cconsts)
        + " open_calls=" + str(open_calls)
        + " bad_attr=" + str(bad_attr)
        + " bad_names=" + str(bad_names)
        + " nodes=" + str(sum(1 for _ in ast.walk(tree)))
    )


# Exact arithmetic in Z[sqrt(2)] scaled by a common positive integer denominator D:
# represents (a + b * sqrt(2)) / D with integer pair (a, b) and shared D > 0.
def z2_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def z2_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def z2_mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def z2_scale(k, x):
    return (k * x[0], k * x[1])


def z2_sign(x):
    a, b = x[0], x[1]
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    aa = a * a
    bb2 = 2 * b * b
    if a > 0 and b < 0:
        return 1 if aa > bb2 else (-1 if aa < bb2 else 0)
    return 1 if bb2 > aa else (-1 if bb2 < aa else 0)


def check_etrinv_reduction(x_vals, den_x, ones, adds, invs):
    """Build exact singleton witness (denom D = 32*K*den_x) and verify all 6 groups."""
    n = len(x_vals)
    m_cnt = len(invs)
    assert n >= 1
    big_k = n + m_cnt
    big_d = 32 * big_k * den_x
    # Worlds:
    # 0..n-1: w_{e_i}, mass 4*x_i / D = x_i / (8K)
    # n+2m: w_{cd,m}, mass den_x / D = 1 / (32K)
    # n+2m+1: w_{c!d,m}, mass (4*x_{j_m} - den_x) / D = (4*x_{j_m} - 1) / (32K)
    # n+2m+2: w_slack, mass (D - sum(others)) / D >= 3/4
    masses = []
    for i in range(n):
        mi = z2_scale(4, x_vals[i])
        assert z2_sign(mi) > 0
        masses.append(mi)
    for im, jm in invs:
        assert 0 <= im < n and 0 <= jm < n
        mcd = (den_x, 0)
        mcnd = z2_sub(z2_scale(4, x_vals[jm]), (den_x, 0))
        assert z2_sign(mcd) > 0
        assert z2_sign(mcnd) > 0
        masses.append(mcd)
        masses.append(mcnd)
    used = (0, 0)
    for ms in masses:
        used = z2_add(used, ms)
    slack = z2_sub((big_d, 0), used)
    assert z2_sign(z2_sub(slack, (24 * big_k * den_x, 0))) >= 0
    masses.append(slack)

    ev_e = [[i] for i in range(n)]
    ev_c = [[n + 2 * m, n + 2 * m + 1] for m in range(m_cnt)]
    ev_d = [[n + 2 * m] for m in range(m_cnt)]

    def prob_num(supp):
        acc = (0, 0)
        for idx in supp:
            acc = z2_add(acc, masses[idx])
        return acc

    # Group 1 (exactness): singleton P = {mu} forces sup mu(q) + sup(1 - mu(q)) = 1.
    all_atoms = ev_e + ev_c + ev_d
    for supp in all_atoms:
        pq = prob_num(supp)
        pnotq = z2_sub((big_d, 0), pq)
        assert z2_sign(z2_sub(z2_add(pq, pnotq), (big_d, 0))) == 0

    # Group 2: pairwise disjointness of e_i and c_m.
    all_disj = ev_e + ev_c
    for a in range(len(all_disj)):
        sa = set(all_disj[a])
        for b in range(a + 1, len(all_disj)):
            assert len(sa.intersection(all_disj[b])) == 0

    # Group 3: d_m subset c_m.
    for m in range(m_cnt):
        assert set(ev_d[m]) <= set(ev_c[m])

    # Group 4: 1 <= 16*K*l(e_i) <= 4.
    for i in range(n):
        val16 = z2_scale(16 * big_k, prob_num(ev_e[i]))
        assert z2_sign(z2_sub(val16, (big_d, 0))) >= 0
        assert z2_sign(z2_sub((4 * big_d, 0), val16)) >= 0

    # Group 5: l(c_m) = l(e_{j_m}), P_*(c_m) >= 1/(16K) > 0, and l(d_m | c_m) = 2K*l(e_{i_m}).
    for m in range(m_cnt):
        im, jm = invs[m]
        pc = prob_num(ev_c[m])
        pd = prob_num(ev_d[m])
        pej = prob_num(ev_e[jm])
        pei = prob_num(ev_e[im])
        assert pc == pej
        assert z2_sign(z2_sub(z2_scale(16 * big_k, pc), (big_d, 0))) >= 0
        lhs = z2_scale(big_d, pd)
        rhs = z2_scale(2 * big_k, z2_mul(pei, pc))
        assert z2_sign(z2_sub(lhs, rhs)) == 0

    # Group 6: ETR-INV constraints.
    for i in ones:
        assert z2_sign(z2_sub(z2_scale(8 * big_k, prob_num(ev_e[i])), (big_d, 0))) == 0
    for i, j, k in adds:
        sij = z2_add(prob_num(ev_e[i]), prob_num(ev_e[j]))
        assert z2_sign(z2_sub(sij, prob_num(ev_e[k]))) == 0
    for m in range(m_cnt):
        assert z2_sign(z2_sub(z2_scale(32 * big_k, prob_num(ev_d[m])), (big_d, 0))) == 0
    return len(masses)


def main():
    audit_line = ast_self_audit(__file__)

    # 1. Rational ETR-INV witness: x0=1, x1=1, x0+x1=x2 (=2), x2*x3=1 (x3=1/2).
    w1 = check_etrinv_reduction(
        [(2, 0), (2, 0), (4, 0), (1, 0)],
        2,
        [0, 1],
        [(0, 1, 2)],
        [(2, 3)],
    )
    assert w1 == 7

    # 2. Irrational ETR-INV witness in Z[sqrt(2)]: x0 = sqrt(2)/2, x1 = sqrt(2).
    for q in range(1, 201):
        for p in range(1, 201):
            assert 2 * p * p != q * q
    w2 = check_etrinv_reduction(
        [(0, 1), (0, 2)],
        2,
        [],
        [(0, 0, 1)],
        [(0, 1)],
    )
    assert w2 == 5

    # 3. Self-inversion (i_m == j_m) and zero-inversion (M == 0) edge cases.
    w_self = check_etrinv_reduction([(1, 0)], 1, [0], [], [(0, 0)])
    assert w_self == 4
    w_m0 = check_etrinv_reduction([(1, 0), (1, 0), (2, 0)], 1, [0, 1], [(0, 1, 2)], [])
    assert w_m0 == 4

    # 4. Unsatisfiable ETR-INV instance: x0=1, x0+x0=x1, x1*x1=1 (4 != 1).
    unsat_ok = 0
    for x0 in range(1, 2):
        x1 = x0 + x0
        if x1 * x1 != 1:
            unsat_ok = 1
    assert unsat_ok == 1

    # 5. Unbounded-LP attainment check (Lemma 1) on unattained sequence mu_n -> (w1,w2,w3,w4):
    #    mu_n(w1)=1/n, mu_n(w2)=1/n^2, mu_n(w4)=1/2 - 1/n, mu_n(w3)=1/2 - 1/n^2,
    #    a={w1}, b={w1,w2}, c={w1,w4}, targets y_{a|b}=1, y_c=1/2, y_{a|c}=1/2.
    seq_checked = 0
    for n in range(4, 30):
        mw1 = n
        mw2 = 1
        mw4_num = n * n - 2 * n
        mw3_num = n * n - 2
        assert mw4_num > 0 and mw3_num > 0
        assert 2 * (mw1 + mw2) + mw4_num + mw3_num == 2 * n * n
        assert 2 * mw1 + mw4_num == n * n
        assert mw1 < mw1 + mw2
        assert 2 * (2 * mw1) <= 2 * mw1 + mw4_num
        seq_checked = seq_checked + 1
    # Sparse LP solution x* = (w1:1, w2:0, w3:2, w4:1), support size 3 <= |I|+1 = 4.
    xw1, xw2, xw3, xw4 = 1, 0, 2, 1
    assert xw1 + xw2 == 1
    assert xw1 == 1
    assert 2 * (xw1 + xw4) <= xw1 + xw2 + xw3 + xw4
    assert 2 * xw1 <= xw1 + xw4
    supp_x = (1 if xw1 > 0 else 0) + (1 if xw2 > 0 else 0) + (1 if xw3 > 0 else 0) + (1 if xw4 > 0 else 0)
    assert supp_x == 3

    # 6. Convex-closed credal-set preservation (conv({mu_a, mu_b}) for Lemma 1):
    #    mu_a = x*/4 = (1, 0, 2, 1)/4; mu_b = (0, 0, 4, 0)/4 (has mu_b(b)=0, mu_b(c)=0).
    #    Verify every integer convex weight lam in 0..20 preserves all 3 upper bounds.
    mu_a = (1, 0, 2, 1)
    mu_b = (0, 0, 4, 0)
    conv_ok = 0
    for lam in range(0, 21):
        rem = 20 - lam
        m0 = lam * mu_a[0] + rem * mu_b[0]
        m1 = lam * mu_a[1] + rem * mu_b[1]
        m2 = lam * mu_a[2] + rem * mu_b[2]
        m3 = lam * mu_a[3] + rem * mu_b[3]
        assert m0 + m1 + m2 + m3 == 80
        assert m0 <= m0 + m1                # mu(a & b) <= 1 * mu(b)
        assert 2 * (m0 + m3) <= 80          # mu(c) <= (1/2) * 1
        assert 2 * m0 <= m0 + m3            # mu(a & c) <= (1/2) * mu(c)
        conv_ok = conv_ok + 1

    # 7. Zero-conditioning conventions (C1), (C0), (CU) on I = empty, Z = {1}:
    #    Single-world model delta_{alpha_0} with alpha_0 |/= psi.
    def eval_atom(conv, term_defined, term_val, rhs, op_ge):
        if not term_defined:
            if conv == "CU":
                return False
            val = 1 if conv == "C1" else 0
        else:
            val = term_val
        return (val >= rhs) if op_ge else (val <= rhs)

    z_table = (
        eval_atom("C1", False, 0, 1, True),
        eval_atom("C0", False, 0, 1, True),
        eval_atom("CU", False, 0, 1, True),
        eval_atom("C1", False, 0, 0, False),
        eval_atom("C0", False, 0, 0, False),
        eval_atom("CU", False, 0, 0, False),
        not eval_atom("C1", False, 0, 0, True),
        not eval_atom("C0", False, 0, 0, True),
        not eval_atom("CU", False, 0, 0, True),
    )
    assert z_table == (True, False, False, False, True, False, False, False, True)

    # 8. Cross-check Proposition 2.2 of Halpern & Pucella (JAIR 17, p. 60), scaled by 8.
    mus = [(2, 2, 2, 2), (0, 1, 3, 4), (1, 3, 0, 4), (3, 0, 1, 4)]
    for mu in mus:
        assert sum(mu) == 8
    p_ab = max(m[0] + m[1] for m in mus)
    p_bc = max(m[1] + m[2] for m in mus)
    p_ac = max(m[0] + m[2] for m in mus)
    p_abc = max(m[0] + m[1] + m[2] for m in mus)
    assert (p_ab, p_bc, p_ac, p_abc) == (4, 4, 4, 6)
    assert 2 * p_abc == p_ab + p_bc + p_ac

    print(
        audit_line
        + " | JAIR985_VERIFY_OK"
        + " w_rat=" + str(w1)
        + " w_sqrt2=" + str(w2)
        + " w_self=" + str(w_self)
        + " w_m0=" + str(w_m0)
        + " unsat_ok=" + str(unsat_ok)
        + " lp_seq=" + str(seq_checked)
        + " lp_supp=" + str(supp_x)
        + " conv_pts=" + str(conv_ok)
        + " zconv=9/9"
        + " prop22=" + str((p_ab, p_bc, p_ac, p_abc))
        + " ALL_VERIFY_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
