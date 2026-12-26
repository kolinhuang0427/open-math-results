"""Pure-integer (+, -, * only), zero-float, AST-self-audited verifier for PROOF.md
on (S_3, ., [,]) and (D_{2p}, ., [,]) (horvath-dmtcs536-s3-commutator)."""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_calls = {
        "pow", "round", "eval", "exec", "compile", "__import__",
        "divmod", "float", "complex", "Decimal", "Fraction",
    }
    banned_ops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor,
    )
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"disallowed from-import: {node.module}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal: {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError(f"banned binop: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            raise AssertionError(f"banned augassign: {type(node.op).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                raise AssertionError(f"banned call: {node.func.id}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in banned_calls:
                raise AssertionError(f"banned attr call: {node.func.attr}")
    return nodes


def mod_p(x, p):
    while x >= p:
        x -= p
    while x < 0:
        x += p
    return x


def mod2(x):
    return mod_p(x, 2)


def pow2_mod_p(d, p):
    res = 1
    for _ in range(d):
        res = mod_p(res + res, p)
    return res


def grp_mul(x, y, p):
    a1, b1 = x
    a2, b2 = y
    sgn = 1 if b1 == 0 else p - 1
    return (mod_p(a1 + sgn * a2, p), mod2(b1 + b2))


def grp_inv(x, p):
    a, b = x
    sgn = p - 1 if b == 0 else 1
    return (mod_p(sgn * a, p), b)


def grp_comm(x, y, p):
    return grp_mul(grp_mul(grp_inv(x, p), grp_inv(y, p), p), grp_mul(x, y, p), p)


def verify_lemma1_commutator():
    # Exhaustively verify Lemma 1 closed form on D_{2p} for p in {3, 5, 7}.
    checked = 0
    for p in (3, 5, 7):
        elems = [(a, b) for a in range(p) for b in (0, 1)]
        for a1, b1 in elems:
            for a2, b2 in elems:
                s1 = 1 if b1 == 0 else p - 1
                s2 = 1 if b2 == 0 else p - 1
                cf_a = mod_p(-2 * s1 * b2 * a1 + 2 * s2 * b1 * a2, p)
                assert grp_comm((a1, b1), (a2, b2), p) == (cf_a, 0)
                if p == 3:
                    cf3 = mod_p(s1 * b2 * a1 - s2 * b1 * a2, 3)
                    assert cf3 == cf_a
                checked += 1
    return checked


# Vectors over F_2^n represented as tuples of 0/1 ints (no bitwise ops).
def vec_zero(n):
    return tuple(0 for _ in range(n))


def vec_unit(n, idx):
    return tuple(1 if j == idx else 0 for j in range(n))


def vec_xor(u, v):
    return tuple(mod2(a + b) for a, b in zip(u, v))


def form_xor(f1, f2):
    return (vec_xor(f1[0], f2[0]), mod2(f1[1] + f2[1]))


def eval_form(f, b_vec):
    s = f[1]
    for a, b in zip(f[0], b_vec):
        if a == 1 and b == 1:
            s += 1
    return mod2(s)


def compile_nf(node, n, p):
    kind = node[0]
    if kind == "const":
        a, b = node[1]
        B = (vec_zero(n), b)
        am = mod_p(a, p)
        terms = [] if am == 0 else [(0, am, (vec_zero(n), 0), [])]
        return B, terms
    if kind == "var":
        idx = node[1]
        B = (vec_unit(n, idx - 1), 0)
        return B, [(idx, 1, (vec_zero(n), 0), [])]
    if kind == "inv":
        B1, T1 = compile_nf(node[1], n, p)
        T = [(vi, mod_p(-c, p), form_xor(D, B1), list(eqs)) for (vi, c, D, eqs) in T1]
        return B1, T
    if kind == "mul":
        B1, T1 = compile_nf(node[1], n, p)
        B2, T2 = compile_nf(node[2], n, p)
        T = list(T1)
        for vi, c, D, eqs in T2:
            T.append((vi, c, form_xor(D, B1), list(eqs)))
        return form_xor(B1, B2), T
    if kind == "comm":
        B1, T1 = compile_nf(node[1], n, p)
        B2, T2 = compile_nf(node[2], n, p)
        c1m = mod_p(-2, p)
        c2m = mod_p(2, p)
        eq_b2_1 = (B2[0], mod2(1 + B2[1]))
        eq_b1_1 = (B1[0], mod2(1 + B1[1]))
        T = []
        for vi, c, D, eqs in T1:
            T.append((vi, mod_p(c * c1m, p), form_xor(D, B1), eqs + [eq_b2_1]))
        for vi, c, D, eqs in T2:
            T.append((vi, mod_p(c * c2m, p), form_xor(D, B2), eqs + [eq_b1_1]))
        return (vec_zero(n), 0), T
    raise AssertionError(kind)


def split_signs(terms, p):
    by_var = {}
    for vi, c, D, eqs in terms:
        cm = mod_p(c, p)
        if cm == 0:
            continue
        eq0 = (D[0], D[1])
        eq1 = (D[0], mod2(1 + D[1]))
        by_var.setdefault(vi, []).append((cm, eqs + [eq0]))
        by_var.setdefault(vi, []).append((mod_p(-cm, p), eqs + [eq1]))
    return by_var


def leaf_count(node):
    if node[0] in ("const", "var"):
        return 1
    if node[0] == "inv":
        return leaf_count(node[1])
    return leaf_count(node[1]) + leaf_count(node[2])


def eval_ast(node, env, p):
    kind = node[0]
    if kind == "const":
        return node[1]
    if kind == "var":
        return env[node[1] - 1]
    if kind == "inv":
        return grp_inv(eval_ast(node[1], env, p), p)
    if kind == "mul":
        return grp_mul(eval_ast(node[1], env, p), eval_ast(node[2], env, p), p)
    if kind == "comm":
        return grp_comm(eval_ast(node[1], env, p), eval_ast(node[2], env, p), p)
    raise AssertionError(kind)


def gf2_dim(eqs, n):
    basis = {}
    for vec, rhs in eqs:
        v = list(vec)
        r = mod2(rhs)
        piv = -1
        for i in range(n):
            if v[i] == 1:
                if i in basis:
                    bv, br = basis[i]
                    for j in range(i, n):
                        v[j] = mod2(v[j] + bv[j])
                    r = mod2(r + br)
                else:
                    piv = i
                    break
        if piv != -1:
            basis[piv] = (v, r)
        else:
            if r == 1:
                return -1
    return n - len(basis)


def sum_on_K(tlist, K_eqs, n, p):
    tot = 0
    for c, eqs in tlist:
        d = gf2_dim(eqs + K_eqs, n)
        if d >= 0:
            tot = mod_p(tot + c * pow2_mod_p(d, p), p)
    return tot


def all_tuples(seq, k):
    if k == 0:
        return [()]
    sub = all_tuples(seq, k - 1)
    out = []
    for x in seq:
        for t in sub:
            out.append((x,) + t)
    return out


def eval_subspace_sum(tlist, b_vec, p):
    tot = 0
    for c, eqs in tlist:
        ok = True
        for vec, rhs in eqs:
            s = 0
            for a, b in zip(vec, b_vec):
                if a == 1 and b == 1:
                    s += 1
            if mod2(s) != rhs:
                ok = False
                break
        if ok:
            tot = mod_p(tot + c, p)
    return tot


def verify_lemma2_and_lemma3_and_theorems13():
    # Deterministic suite of nested expressions (terms + polynomials + inverses) on S_3 (n=3) and D_10 (n=2).
    x1, x2, x3 = ("var", 1), ("var", 2), ("var", 3)
    c10, c21, c01 = ("const", (1, 0)), ("const", (2, 1)), ("const", (0, 1))
    s3_pairs = [
        (("comm", ("comm", x1, x2), x3), ("comm", ("comm", x2, x1), ("inv", x3))),
        (("mul", ("comm", x1, ("mul", x2, x3)), c10), ("comm", ("mul", x1, c21), x2)),
        (("comm", ("comm", x1, x2), ("comm", x2, x3)), ("const", (0, 0))),
        (("mul", ("comm", c10, x1), ("mul", ("comm", c10, x2), ("comm", c10, ("mul", x1, x2)))), ("const", (0, 0))),
        (("mul", ("comm", x1, x2), ("mul", x3, ("inv", x3))), ("comm", x1, x2)),
        (("mul", ("comm", ("comm", c10, ("mul", x1, c01)), ("mul", x2, c01)), ("const", (2, 0))), ("const", (0, 0))),
        (("mul", x1, c01), ("mul", c01, ("inv", x1))),
        (("comm", ("mul", x1, x2), ("mul", x2, x3)), ("mul", ("comm", x1, x3), c21)),
    ]
    d10_pairs = [
        (("comm", x1, x2), ("inv", ("comm", x2, x1))),
        (("mul", ("comm", ("const", (1, 0)), x1), ("const", (3, 0))), ("const", (0, 0))),
        (("mul", ("comm", x1, ("mul", x2, ("const", (0, 1)))), ("const", (2, 1))), ("const", (1, 1))),
    ]

    checked_pairs = 0
    checked_mk = 0
    for p, n, pairs in [(3, 3, s3_pairs), (5, 2, d10_pairs)]:
        elems = [(a, b) for a in range(p) for b in (0, 1)]
        envs = all_tuples(elems, n)
        b_vecs = all_tuples([0, 1], n)
        K_list = [
            [],
            [(vec_unit(n, 0), 0)],
            [(tuple(1 for _ in range(n)), 1)],
            [(vec_unit(n, 0), 1), (vec_unit(n, n - 1), 0)],
        ]
        for s_node, t_node in pairs:
            Bs, Ts = compile_nf(s_node, n, p)
            Bt, Tt = compile_nf(t_node, n, p)
            Bdiff = form_xor(Bs, Bt)
            Tdiff = list(Ts) + [(vi, mod_p(-c, p), D, eqs) for (vi, c, D, eqs) in Tt]
            by_var = split_signs(Tdiff, p)
            total_terms = 0
            for vlist in by_var.values():
                total_terms += len(vlist)
            assert total_terms <= 2 * (leaf_count(s_node) + leaf_count(t_node))

            # Exhaustive truth-table verification of Lemma 2
            brute_equiv = True
            brute_solv = False
            for env in envs:
                vs = eval_ast(s_node, env, p)
                vt = eval_ast(t_node, env, p)
                if vs == vt:
                    brute_solv = True
                else:
                    brute_equiv = False
                b_vec = tuple(e[1] for e in env)
                b_nf = eval_form(Bdiff, b_vec)
                a_nf = 0
                for vi, tlist in by_var.items():
                    aval = 1 if vi == 0 else env[vi - 1][0]
                    a_nf = mod_p(a_nf + aval * eval_subspace_sum(tlist, b_vec, p), p)
                assert b_nf == mod2(vs[1] + vt[1])
                assert a_nf == mod_p(vs[0] - vt[0], p)

            # Verify equivalence criterion
            nf_equiv = (Bdiff == (vec_zero(n), 0))
            if nf_equiv:
                for vi in range(n + 1):
                    tlist = by_var.get(vi, [])
                    for bv in b_vecs:
                        if eval_subspace_sum(tlist, bv, p) != 0:
                            nf_equiv = False
                            break
                    if not nf_equiv:
                        break
            assert nf_equiv == brute_equiv

            # Verify Lemma 3 exactness on all test subspaces K
            for K_eqs in K_list:
                for vi in range(n + 1):
                    tlist = by_var.get(vi, [])
                    mk_fast = sum_on_K(tlist, K_eqs, n, p)
                    mk_brute = 0
                    for bv in b_vecs:
                        in_k = True
                        for vec, rhs in K_eqs:
                            s = 0
                            for a, b in zip(vec, bv):
                                if a == 1 and b == 1:
                                    s += 1
                            if mod2(s) != rhs:
                                in_k = False
                                break
                        if in_k:
                            mk_brute = mod_p(mk_brute + eval_subspace_sum(tlist, bv, p), p)
                    assert mk_fast == mk_brute
                    checked_mk += 1

            # Verify equation solvability reduction (for p=3 and p=5 via 1 - g_0^{p-1})
            if Bdiff == (vec_zero(n), 1):
                nf_solv = False
            else:
                H_B = [(Bdiff[0], Bdiff[1])]
                nf_solv = False
                for vi in range(1, n + 1):
                    tlist = [(c, eqs + H_B) for (c, eqs) in by_var.get(vi, [])]
                    for bv in b_vecs:
                        if eval_subspace_sum(tlist, bv, p) != 0:
                            nf_solv = True
                            break
                    if nf_solv:
                        break
                if not nf_solv:
                    # Build h_0 = 1_{H_B} * (1 - g_0^{p-1}) explicitly as affine-subspace sum
                    g0 = by_var.get(0, [])
                    cur = [(1, H_B)]
                    for _ in range(p - 1):
                        nxt = []
                        for c1, e1 in cur:
                            for c2, e2 in g0:
                                nxt.append((mod_p(c1 * c2, p), e1 + e2))
                        cur = nxt
                    h0 = [(1, H_B)] + [(mod_p(-c, p), e) for (c, e) in cur]
                    for bv in b_vecs:
                        if eval_subspace_sum(h0, bv, p) != 0:
                            nf_solv = True
                            break
            assert nf_solv == brute_solv
            checked_pairs += 1
    return checked_pairs, checked_mk


def verify_lemma4_vv_exact():
    # 1. Exact integer check of Bonferroni inequality 1_{X=1} >= X - X*(X-1) for X = 0..20.
    for X in range(21):
        ind = 1 if X == 1 else 0
        assert ind >= X - X * (X - 1)
    # 2. Exact integer check of Valiant-Vazirani bound for ALL |S| in [2, 2^n] for n = 1..8:
    #    For unique k in [2, n+1] with 2^{k-2} < |S| <= 2^{k-1}, verify
    #    8 * (|S| * 2^k - |S|*(|S|-1)) > 2^{2k} (strictly > 1/8!).
    checked_s = 0
    for n in range(1, 9):
        max_s = 1
        for _ in range(n):
            max_s = max_s + max_s
        for s_size in range(2, max_s + 1):
            # find unique k with 2^{k-2} < s_size <= 2^{k-1}
            pow_km2 = 1
            k = 2
            while pow_km2 + pow_km2 < s_size:
                pow_km2 = pow_km2 + pow_km2
                k += 1
            pow_km1 = pow_km2 + pow_km2
            pow_k = pow_km1 + pow_km1
            assert 2 <= k <= n + 1 and pow_km2 < s_size <= pow_km1
            lhs = 8 * (s_size * pow_k - s_size * (s_size - 1))
            rhs = pow_k * pow_k
            assert lhs > rhs
            checked_s += 1
    # 3. Exact pairwise independence check on F_2^3 with k = 2 (all 2^{2*3 + 2} = 256 (A, v) pairs!):
    #    For every b != b' in F_2^3, count(A b = v) == 64 (256/4) and count(A b = v and A b' = v) == 16 (256/16).
    b3 = all_tuples([0, 1], 3)
    rows = all_tuples([0, 1], 3)
    A_list = [(r1, r2) for r1 in rows for r2 in rows]
    v_list = all_tuples([0, 1], 2)
    # Precompute indicator table hits[b_idx] = list of (A_idx, v_idx)
    hits = []
    for b in b3:
        h = []
        for ai, (r1, r2) in enumerate(A_list):
            y1 = eval_form((r1, 0), b)
            y2 = eval_form((r2, 0), b)
            for vi, (v1, v2) in enumerate(v_list):
                if y1 == v1 and y2 == v2:
                    h.append((ai, vi))
        assert len(h) == 64
        hits.append(set(h))
    pair_checks = 0
    for i in range(8):
        for j in range(i + 1, 8):
            assert len(hits[i].intersection(hits[j])) == 16
            pair_checks += 1
    # 4. Exact amplification check: 2 * 7^6 < 8^6 (so (7/8)^6 < 1/2).
    p7 = 7 * 7 * 7 * 7 * 7 * 7
    p8 = 8 * 8 * 8 * 8 * 8 * 8
    assert 2 * p7 < p8
    return checked_s, pair_checks


def roabp_cube_is_zero(cubes, n, p):
    # Theorem 4 deterministic O(m^3 n) algorithm for sum_j w_j * 1_{C_j}(b) mod p.
    # Each cube is (w, pattern) where pattern[i] in {-1 (free), 0 (b_i=0), 1 (b_i=1)}.
    m = len(cubes)
    if m == 0:
        return True
    inv_tbl = {}
    for x in range(1, p):
        for y in range(1, p):
            if mod_p(x * y, p) == 1:
                inv_tbl[x] = y

    def rref_basis(vecs):
        basis = {}
        for vec in vecs:
            v = [mod_p(x, p) for x in vec]
            piv = -1
            for col in range(m):
                if v[col] != 0:
                    if col in basis:
                        bv = basis[col]
                        fac = v[col]
                        for j in range(col, m):
                            v[j] = mod_p(v[j] - fac * bv[j], p)
                    else:
                        inv_v = inv_tbl[v[col]]
                        for j in range(col, m):
                            v[j] = mod_p(v[j] * inv_v, p)
                        piv = col
                        break
            if piv != -1:
                basis[piv] = v
        return list(basis.values())

    V = rref_basis([[mod_p(w, p) for (w, _) in cubes]])
    for i in range(n):
        nxt = []
        for v in V:
            v0 = [v[j] if cubes[j][1][i] != 1 else 0 for j in range(m)]
            v1 = [v[j] if cubes[j][1][i] != 0 else 0 for j in range(m)]
            nxt.append(v0)
            nxt.append(v1)
        V = rref_basis(nxt)
    for v in V:
        s = 0
        for x in v:
            s = mod_p(s + x, p)
        if s != 0:
            return False
    return True


def verify_theorem4_roabp():
    # Test Theorem 4 deterministic ROABP algorithm on zero and nonzero mod-3 cube sums against brute force.
    n = 4
    b_vecs = all_tuples([0, 1], n)
    instances = [
        # Partition identity: 1 - (b0=1) - (b0=0,b1=1) - (b0=0,b1=0) === 0 mod 3
        [(1, (-1, -1, -1, -1)), (2, (1, -1, -1, -1)), (2, (0, 1, -1, -1)), (2, (0, 0, -1, -1))],
        # Add single-point perturbation (0, 0, 1, 1): nonzero at 1 of 16 points!
        [(1, (-1, -1, -1, -1)), (2, (1, -1, -1, -1)), (2, (0, 1, -1, -1)), (2, (0, 0, -1, -1)), (1, (0, 0, 1, 1))],
        # Mod-3 triple cancel: 3 copies of cube (1, -1, 0, -1) split differently
        [(1, (1, -1, 0, -1)), (1, (1, 0, 0, -1)), (1, (1, 1, 0, -1)), (1, (1, -1, 0, 0)), (1, (1, -1, 0, 1))],
        # Nonzero overlapping cubes mod 3
        [(1, (0, -1, 1, -1)), (1, (-1, 0, 1, -1)), (1, (0, 0, -1, 1)), (2, (0, 0, 1, 1))],
    ]
    checked = 0
    for cubes in instances:
        fast_zero = roabp_cube_is_zero(cubes, n, 3)
        brute_zero = True
        for bv in b_vecs:
            s = 0
            for w, pat in cubes:
                ok = True
                for i in range(n):
                    if pat[i] != -1 and pat[i] != bv[i]:
                        ok = False
                        break
                if ok:
                    s = mod_p(s + w, 3)
            if s != 0:
                brute_zero = False
                break
        assert fast_zero == brute_zero
        checked += 1
    return checked


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")

    c1 = verify_lemma1_commutator()
    print(f"LEMMA1_COMM_OK pairs={c1}")

    cp, cmk = verify_lemma2_and_lemma3_and_theorems13()
    print(f"LEMMA23_THM13_OK expr_pairs={cp} mk_checks={cmk}")

    cs, pc = verify_lemma4_vv_exact()
    print(f"LEMMA4_VV_EXACT_OK s_sizes={cs} pairwise_f2_3={pc}")

    ct4 = verify_theorem4_roabp()
    print(f"THM4_ROABP_DET_P_OK instances={ct4}")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
