"""Independent pure-integer verifier for Cabrer-Metcalfe exact unification types.

Checks Parts (i) and (iii) from PROOF.md (TARGET.md: LMCS 11(3:23), 2015,
arXiv:1508.04360v2):
  Suite 1: Part (i) CS (commutative semigroups) Hilbert bases, finitary
           unification witness (no single MGU), exact mu-set on row-covering
           substitutions, and unitary exact unifier sigma_H.
  Suite 2: Part (iii) D (x) G variety axioms (all 28 axioms exhaustively on
           C2 x S3, C2 x Z3, B2 x Z2, C3 x Z2), Lemma 2.1 isomorphism, and
           syntactic projection properties (1)-(5) on nested L-terms.
  Suite 3: Lifted witnesses Sigma_null and Sigma_inf (exact Var and pi_1/pi_2),
           plus distributive-lattice unitary exact kernel intersection check.
  Suite 4: Kernel-decomposition and instantiation-preorder decomposition
           (Lemma 2.3) on concrete finite D and G term/substitution families.
  Suite 5: Commutator witness tp_ex(G) = infinity: free-group syntactic
           reduction on primitive pairs (p, q), completeness decomposition,
           determinant/abelianization test across |p|, |q| <= 12.
  Suite 6: Negative controls (raw un-lifted identities, M3/N5 non-distributive
           lattices, non-primitive/negated pairs, non-commutative semigroup,
           non-unifiable CS equations).
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


# =============================================================================
# Basic pure-integer helpers
# =============================================================================


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def is_primitive(p, q):
    return igcd(p, q) == 1


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {"pow", "float", "complex", "eval", "exec", "compile"}
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    return node_count


# =============================================================================
# Suite 1: Part (i) Commutative Semigroups (CS)
# =============================================================================


def vec_le(u, v):
    for a, b in zip(u, v):
        if a > b:
            return False
    return True


def mat_vec_mul(mat, v):
    return tuple(sum(row[i] * v[i] for i in range(len(v))) for row in mat)


def cs_hilbert_basis(mat, n):
    """Exact Contejean-Devie BFS for minimal elements of {v in N^n \\ {0} : mat*v = 0}."""
    if not mat:
        basis = []
        for i in range(n):
            e = [0] * n
            e[i] = 1
            basis.append(tuple(e))
        return tuple(basis)

    cols = [tuple(row[i] for row in mat) for i in range(n)]
    zero_r = tuple(0 for _ in mat)
    basis = []
    seen = set()
    layer = []
    for i in range(n):
        e = [0] * n
        e[i] = 1
        et = tuple(e)
        seen.add(et)
        layer.append(et)

    pops = 0
    while layer:
        next_layer = []
        for v in layer:
            pops += 1
            if pops > 20000:
                raise AssertionError("Hilbert basis search exceeded step cap")
            if any(vec_le(b, v) for b in basis):
                continue
            r = mat_vec_mul(mat, v)
            if r == zero_r:
                basis.append(v)
                continue
            for i in range(n):
                dot = sum(r[k] * cols[i][k] for k in range(len(mat)))
                if dot < 0:
                    nv = list(v)
                    nv[i] += 1
                    nvt = tuple(nv)
                    if nvt in seen:
                        continue
                    if any(vec_le(b, nvt) for b in basis):
                        continue
                    seen.add(nvt)
                    next_layer.append(nvt)
        layer = next_layer

    basis.sort()
    return tuple(basis)


def cs_hilbert_bruteforce_check(mat, n, bound, basis):
    """Cross-check that every nonzero solution within [0..bound]^n is >= some b in basis."""
    zero_r = tuple(0 for _ in mat)
    found_minimal = []
    cur = [0] * n

    def rec(idx, nonzero):
        if idx == n:
            if not nonzero:
                return
            vt = tuple(cur)
            if mat_vec_mul(mat, vt) == zero_r:
                assert any(vec_le(b, vt) for b in basis), (
                    "Missing basis element below " + str(vt)
                )
                if not any(vec_le(b, vt) and b != vt for b in basis):
                    found_minimal.append(vt)
            return
        for val in range(bound + 1):
            cur[idx] = val
            rec(idx + 1, nonzero or (val > 0))

    rec(0, False)
    for b in basis:
        assert max(b) <= bound, "Basis element exceeds brute-force bound"
        assert b in found_minimal, "Basis element not minimal: " + str(b)


def cs_decompose(v, basis):
    """Find d in N^|basis| with sum_l d[l] * basis[l] = v."""
    r = len(basis)
    n = len(v)
    res = [0] * r
    rem = list(v)

    def rec(idx):
        if all(x == 0 for x in rem):
            return True
        if idx == r:
            return False
        h = basis[idx]
        max_d = None
        for i in range(n):
            if h[i] > 0:
                q = rem[i] // h[i]
                if max_d is None or q < max_d:
                    max_d = q
        if max_d is None:
            max_d = 0
        for d in range(max_d, -1, -1):
            res[idx] = d
            for i in range(n):
                rem[i] -= d * h[i]
            if rec(idx + 1):
                return True
            for i in range(n):
                rem[i] += d * h[i]
        res[idx] = 0
        return False

    ok = rec(0)
    assert ok, "Failed to decompose vector " + str(v)
    return tuple(res)


def cs_is_row_covering(basis, subset_indices, n):
    for i in range(n):
        if not any(basis[l][i] >= 1 for l in subset_indices):
            return False
    return True


def cs_matrix_from_cols(cols, n):
    """cols is a list of length-n column tuples; returns n x len(cols) row list."""
    return tuple(tuple(cols[j][i] for j in range(len(cols))) for i in range(n))


def cs_valid_unifier(mat, exp_m, n):
    q = len(exp_m[0]) if exp_m else 0
    if q == 0:
        return False
    for i in range(n):
        if sum(exp_m[i]) < 1:
            return False
    for j in range(q):
        col = tuple(exp_m[i][j] for i in range(n))
        if any(x != 0 for x in mat_vec_mul(mat, col)):
            return False
    return True


def cs_inst_le(m2, m1):
    """Return True iff exists R (q1 x q2, entries in N, every row nonzero) with m1 * R = m2.

    Assumes m1 and m2 represent substitutions whose columns are nonzero.
    """
    n = len(m1)
    q1 = len(m1[0])
    q2 = len(m2[0])
    col_options = []
    for j in range(q2):
        target = tuple(m2[i][j] for i in range(n))
        opts = []
        r = [0] * q1
        rem = list(target)

        def rec_col(l_idx):
            if all(x == 0 for x in rem):
                if l_idx == q1:
                    opts.append(tuple(r))
                else:
                    r[l_idx] = 0
                    rec_col(l_idx + 1)
                return
            if l_idx == q1:
                return
            max_v = None
            for i in range(n):
                if m1[i][l_idx] > 0:
                    q = rem[i] // m1[i][l_idx]
                    if max_v is None or q < max_v:
                        max_v = q
            if max_v is None:
                max_v = 0
            for val in range(max_v + 1):
                r[l_idx] = val
                for i in range(n):
                    rem[i] -= val * m1[i][l_idx]
                rec_col(l_idx + 1)
                for i in range(n):
                    rem[i] += val * m1[i][l_idx]
            r[l_idx] = 0

        rec_col(0)
        if not opts:
            return False
        col_options.append(opts)

    used_rows = [0] * q1

    def rec_assign(j):
        if j == q2:
            return all(c > 0 for c in used_rows)
        for opt in col_options[j]:
            for l_idx in range(q1):
                used_rows[l_idx] += opt[l_idx]
            if rec_assign(j + 1):
                return True
            for l_idx in range(q1):
                used_rows[l_idx] -= opt[l_idx]
        return False

    return rec_assign(0)


def cs_ker_contains(m_small, m_big, test_terms):
    """Check ker(sigma_small) <= ker(sigma_big) on finite test_terms (alpha in N^n \\ {0}).

    In CS, (alpha, beta) in ker(h_CS o sigma) iff alpha^T * M == beta^T * M.
    """
    q_s = len(m_small[0])
    q_b = len(m_big[0])
    n = len(m_small)

    def img(m, q, alpha):
        return tuple(sum(alpha[i] * m[i][j] for i in range(n)) for j in range(q))

    buckets = {}
    for alpha in test_terms:
        key_s = img(m_small, q_s, alpha)
        key_b = img(m_big, q_b, alpha)
        if key_s in buckets:
            if buckets[key_s] != key_b:
                return False
        else:
            buckets[key_s] = key_b
    return True


def cs_gen_terms(n, max_norm):
    terms = []
    cur = [0] * n

    def rec(idx, used):
        if idx == n:
            if used > 0:
                terms.append(tuple(cur))
            return
        for val in range(max_norm - used + 1):
            cur[idx] = val
            rec(idx + 1, used + val)

    rec(0, 0)
    return terms


def suite1_cs():
    # (name, C matrix, n, brute_bound, expected_basis_size, is_unifiable)
    cases = [
        ("x+y=z+w", ((1, 1, -1, -1),), 4, 2, 4, True),
        ("2x=2y", ((2, -2),), 2, 2, 1, True),
        ("2x+y=z+w", ((2, 1, -1, -1),), 4, 3, 5, True),
        ("unused_var_x+y=z", ((1, 1, -1, 0),), 4, 2, 3, True),
        ("len1_x=x", ((0,),), 1, 2, 1, True),
        ("empty_Sigma_2vars", (), 2, 2, 2, True),
        ("triv_2x=2x_1var", ((0,),), 1, 2, 1, True),
        ("two_eqs_x+y=z_y+z=w", ((1, 1, -1, 0), (0, 1, 1, -1)), 4, 3, 2, True),
        ("nonunif_x+y=x", ((0, 1),), 2, 2, 1, False),
        ("nonunif_x=2x", ((-1,),), 1, 2, 0, False),
        ("nonunif_xy=z_zy=x", ((1, 1, -1), (-1, 1, 1)), 3, 2, 1, False),
    ]

    unif_count = 0
    nonunif_count = 0
    strict_ker_witnesses = 0
    mu_size_sigma0 = 0

    for name, mat, n, bound, exp_len, exp_unif in cases:
        basis = cs_hilbert_basis(mat, n)
        assert len(basis) == exp_len, name + " basis size mismatch: " + str(basis)
        cs_hilbert_bruteforce_check(mat, n, bound, basis)

        all_idx = tuple(range(len(basis)))
        is_cov = cs_is_row_covering(basis, all_idx, n)
        assert is_cov == exp_unif, name + " unifiability mismatch"

        if not exp_unif:
            nonunif_count += 1
            continue

        unif_count += 1
        sigma_h = cs_matrix_from_cols(list(basis), n)
        assert cs_valid_unifier(mat, sigma_h, n), name + " sigma_H invalid"

        # Generate diverse test unifiers tau from nonnegative combinations of basis
        # plus column merges and duplicate columns.
        test_unifiers = [sigma_h]
        # Renamed/reordered columns (equivalent kernel)
        if len(basis) >= 2:
            test_unifiers.append(cs_matrix_from_cols(list(reversed(basis)), n))
        # Duplicated column
        test_unifiers.append(cs_matrix_from_cols(list(basis) + [basis[0]], n))
        # Single-column collapsed unifier (sum of all basis vectors)
        col_sum = tuple(sum(b[i] for b in basis) for i in range(n))
        test_unifiers.append(cs_matrix_from_cols([col_sum], n))
        # All row-covering subsets of basis (up to size 4)
        r = len(basis)
        if r <= 5:
            for mask in range(1, 1 << r):
                sub = tuple(l for l in range(r) if (mask >> l) & 1)
                if cs_is_row_covering(basis, sub, n):
                    sub_m = cs_matrix_from_cols([basis[l] for l in sub], n)
                    assert cs_valid_unifier(mat, sub_m, n)
                    test_unifiers.append(sub_m)
        # Pairwise-sum columns
        if r >= 2:
            sum01 = tuple(basis[0][i] + basis[1][i] for i in range(n))
            cols_mix = [sum01] + [basis[l] for l in range(2, r)]
            if all(sum(cols_mix[j][i] for j in range(len(cols_mix))) >= 1 for i in range(n)):
                test_unifiers.append(cs_matrix_from_cols(cols_mix, n))
            # Scale column 0 by 2
            cols_sc = [tuple(2 * x for x in basis[0])] + [basis[l] for l in range(1, r)]
            test_unifiers.append(cs_matrix_from_cols(cols_sc, n))

        max_norm = 3 if n >= 4 else 5
        test_terms = cs_gen_terms(n, max_norm)

        for tau in test_unifiers:
            assert cs_valid_unifier(mat, tau, n), name + " invalid tau"
            # Verify exact column decomposition property from PROOF.md 1.2
            q_t = len(tau[0])
            d_mat = []
            for j in range(q_t):
                col = tuple(tau[i][j] for i in range(n))
                d_vec = cs_decompose(col, basis)
                # Confirm exact reconstruction
                for i in range(n):
                    assert sum(d_vec[l] * basis[l][i] for l in range(r)) == col[i]
                d_mat.append(d_vec)
            # Confirm instantiation dominance by sigma_{S_tau}
            s_tau = tuple(
                l for l in range(r) if any(d_mat[j][l] >= 1 for j in range(q_t))
            )
            assert cs_is_row_covering(basis, s_tau, n)
            sig_s = cs_matrix_from_cols([basis[l] for l in s_tau], n)
            assert cs_inst_le(tau, sig_s), name + " tau not <= sigma_{S_tau}"
            # Confirm exact kernel dominance by sigma_H (both algebraically and on test_terms)
            assert cs_ker_contains(sigma_h, tau, test_terms), (
                name + " ker(sigma_H) not subset of ker(tau)"
            )
            if not cs_ker_contains(tau, sigma_h, test_terms):
                strict_ker_witnesses += 1

        if name == "x+y=z+w":
            expected_h = (
                (0, 1, 0, 1),
                (0, 1, 1, 0),
                (1, 0, 0, 1),
                (1, 0, 1, 0),
            )
            assert basis == expected_h, "Unexpected Hilbert basis for x+y=z+w"
            # sigma_A: x1=x3=w1, x2=x4=w2; sigma_B: x1=x4=w1, x2=x3=w2
            sig_a = cs_matrix_from_cols([(1, 0, 1, 0), (0, 1, 0, 1)], 4)
            sig_b = cs_matrix_from_cols([(1, 0, 0, 1), (0, 1, 1, 0)], 4)
            assert not cs_inst_le(sig_a, sig_b)
            assert not cs_inst_le(sig_b, sig_a)
            # Verify no row-covering sigma_S is above both sigma_A and sigma_B
            row_cov_mats = []
            for mask in range(1, 1 << 4):
                sub = tuple(l for l in range(4) if (mask >> l) & 1)
                if cs_is_row_covering(basis, sub, 4):
                    m_sub = cs_matrix_from_cols([basis[l] for l in sub], 4)
                    row_cov_mats.append((sub, m_sub))
                    assert not (cs_inst_le(sig_a, m_sub) and cs_inst_le(sig_b, m_sub)), (
                        "Found common upper bound " + str(sub)
                    )
            # Verify sigma_H is incomparable with both sigma_A and sigma_B under <=_CS
            assert not cs_inst_le(sig_a, sigma_h)
            assert not cs_inst_le(sigma_h, sig_a)
            assert not cs_inst_le(sig_b, sigma_h)
            assert not cs_inst_le(sigma_h, sig_b)
            # Yet strictly above both under <=^e_CS
            assert cs_ker_contains(sigma_h, sig_a, test_terms)
            assert not cs_ker_contains(sig_a, sigma_h, test_terms)
            assert cs_ker_contains(sigma_h, sig_b, test_terms)
            assert not cs_ker_contains(sig_b, sigma_h, test_terms)
            # Exact enumeration of mu-set among all row-covering sigma_S
            maximal = []
            for i, (si, mi) in enumerate(row_cov_mats):
                dom = False
                for j, (sj, mj) in enumerate(row_cov_mats):
                    if i == j:
                        continue
                    if cs_inst_le(mi, mj) and not cs_inst_le(mj, mi):
                        dom = True
                        break
                if not dom:
                    # Deduplicate equivalence classes
                    if not any(cs_inst_le(mi, mk) and cs_inst_le(mk, mi) for _, mk in maximal):
                        maximal.append((si, mi))
            mu_size_sigma0 = len(maximal)
            # Verify completeness and pairwise incomparability of maximal
            for _, mi in row_cov_mats:
                assert any(cs_inst_le(mi, mk) for _, mk in maximal)
            for i in range(len(maximal)):
                for j in range(i + 1, len(maximal)):
                    assert not cs_inst_le(maximal[i][1], maximal[j][1])
                    assert not cs_inst_le(maximal[j][1], maximal[i][1])
            assert mu_size_sigma0 == len(row_cov_mats)

    print(
        "SUITE1_CS=PASS cases=%d unif=%d nonunif=%d strict_ker=%d sigma0_rcov_mu=%d"
        % (len(cases), unif_count, nonunif_count, strict_ker_witnesses, mu_size_sigma0)
    )


# =============================================================================
# Suite 2: Part (iii) D (x) G axioms, Lemma 2.1, term projections
# =============================================================================


def make_chain(k):
    elems = tuple(range(k))
    meet = lambda a, b: a if a < b else b
    join = lambda a, b: a if a > b else b
    return ("C" + str(k), elems, meet, join)


def make_b2():
    # 4-element Boolean lattice {0, 1, 2, 3} with bitwise & and |
    elems = (0, 1, 2, 3)
    meet = lambda a, b: a & b
    join = lambda a, b: a | b
    return ("B2", elems, meet, join)


def make_m3():
    # Diamond lattice: 0 bottom, 1,2,3 incomparable atoms, 4 top
    elems = (0, 1, 2, 3, 4)

    def meet(a, b):
        if a == b:
            return a
        if a == 4:
            return b
        if b == 4:
            return a
        return 0

    def join(a, b):
        if a == b:
            return a
        if a == 0:
            return b
        if b == 0:
            return a
        return 4

    return ("M3", elems, meet, join)


def make_n5():
    # Pentagon lattice: 0 < a(1) < b(2) < 4, 0 < c(3) < 4
    elems = (0, 1, 2, 3, 4)

    def meet(a, b):
        if a == b:
            return a
        if a == 4:
            return b
        if b == 4:
            return a
        if (a == 1 and b == 2) or (a == 2 and b == 1):
            return 1
        return 0

    def join(a, b):
        if a == b:
            return a
        if a == 0:
            return b
        if b == 0:
            return a
        if (a == 1 and b == 2) or (a == 2 and b == 1):
            return 2
        return 4

    return ("N5", elems, meet, join)


def make_cyclic(m):
    elems = tuple(range(m))
    mul = lambda a, b: (a + b) % m
    inv = lambda a: (-a) % m
    return ("Z" + str(m), elems, mul, inv)


def make_s3():
    # All 6 permutations of (0, 1, 2)
    perms = (
        (0, 1, 2),
        (0, 2, 1),
        (1, 0, 2),
        (1, 2, 0),
        (2, 0, 1),
        (2, 1, 0),
    )
    idx = {p: i for i, p in enumerate(perms)}
    mul_tab = []
    inv_tab = []
    for p in perms:
        row = []
        for q in perms:
            comp = (p[q[0]], p[q[1]], p[q[2]])
            row.append(idx[comp])
        mul_tab.append(tuple(row))
        iv = [0, 0, 0]
        for k, v in enumerate(p):
            iv[v] = k
        inv_tab.append(idx[tuple(iv)])
    inv_t = tuple(inv_tab)
    mul_t = tuple(mul_tab)
    elems = tuple(range(6))
    return ("S3", elems, lambda a, b: mul_t[a][b], lambda a: inv_t[a])


def make_prod_alg(lat, grp):
    l_name, l_el, l_meet, l_join = lat
    g_name, g_el, g_mul, g_inv = grp
    elems = []
    for a in l_el:
        for b in g_el:
            elems.append((a, b))
    elems_t = tuple(elems)

    def op_d(x, y):
        return (x[0], y[1])

    def op_meet(x, y):
        return (l_meet(x[0], y[0]), x[1])

    def op_join(x, y):
        return (l_join(x[0], y[0]), x[1])

    def op_mul(x, y):
        return (x[0], g_mul(x[1], y[1]))

    def op_inv(x):
        return (x[0], g_inv(x[1]))

    return (l_name + "x" + g_name, elems_t, op_d, op_meet, op_join, op_mul, op_inv)


def check_all_dg_axioms(alg):
    """Exhaustively check all 28 axioms in PROOF.md 2.1 plus dual distributivity.

    Returns (passed_count, first_failure_or_None).
    """
    _, elems, d, mt, jn, ml, iv = alg
    n = len(elems)
    passed = 0

    def check1(name, fn):
        nonlocal passed
        for x in elems:
            if not fn(x):
                return name
        passed += 1
        return None

    def check2(name, fn):
        nonlocal passed
        for x in elems:
            for y in elems:
                if not fn(x, y):
                    return name
        passed += 1
        return None

    def check3(name, fn):
        nonlocal passed
        for x in elems:
            for y in elems:
                for z in elems:
                    if not fn(x, y, z):
                        return name
        passed += 1
        return None

    def check4(name, fn):
        nonlocal passed
        for a in range(n):
            x1 = elems[a]
            for b in range(n):
                x2 = elems[b]
                for c in range(n):
                    y1 = elems[c]
                    for e in range(n):
                        y2 = elems[e]
                        if not fn(x1, x2, y1, y2):
                            return name
        passed += 1
        return None

    checks = [
        # Group (1): rectangular band (3)
        lambda: check1("d(x,x)=x", lambda x: d(x, x) == x),
        lambda: check3("d(d(x,y),z)=d(x,z)", lambda x, y, z: d(d(x, y), z) == d(x, z)),
        lambda: check3("d(x,d(y,z))=d(x,z)", lambda x, y, z: d(x, d(y, z)) == d(x, z)),
        # Group (2): distributive lattice on coord 1 (9)
        lambda: check1("x^x=x", lambda x: mt(x, x) == x),
        lambda: check1("xvx=x", lambda x: jn(x, x) == x),
        lambda: check2("x^y=d(y^x,x)", lambda x, y: mt(x, y) == d(mt(y, x), x)),
        lambda: check2("xvy=d(yvx,x)", lambda x, y: jn(x, y) == d(jn(y, x), x)),
        lambda: check3("(x^y)^z=x^(y^z)", lambda x, y, z: mt(mt(x, y), z) == mt(x, mt(y, z))),
        lambda: check3("(xvy)vz=xv(yvz)", lambda x, y, z: jn(jn(x, y), z) == jn(x, jn(y, z))),
        lambda: check2("x^(xvy)=x", lambda x, y: mt(x, jn(x, y)) == x),
        lambda: check2("xv(x^y)=x", lambda x, y: jn(x, mt(x, y)) == x),
        lambda: check3(
            "x^(yvz)=(x^y)v(x^z)",
            lambda x, y, z: mt(x, jn(y, z)) == jn(mt(x, y), mt(x, z)),
        ),
        # Group (3): constant-free group on coord 2 (5)
        lambda: check3("(x*y)*z=x*(y*z)", lambda x, y, z: ml(ml(x, y), z) == ml(x, ml(y, z))),
        lambda: check2("x*x^-1=d(x,y*y^-1)", lambda x, y: ml(x, iv(x)) == d(x, ml(y, iv(y)))),
        lambda: check1("x^-1*x=x*x^-1", lambda x: ml(iv(x), x) == ml(x, iv(x))),
        lambda: check2("(x*x^-1)*y=d(x,y)", lambda x, y: ml(ml(x, iv(x)), y) == d(x, y)),
        lambda: check2("y*(x*x^-1)=y", lambda x, y: ml(y, ml(x, iv(x))) == y),
        # Group (4): compatibility for ^ (3), v (3), * (3), ^-1 (2)
        lambda: check3("d(x1^x2,y)=d(x1,y)^d(x2,y)", lambda x1, x2, y: d(mt(x1, x2), y) == mt(d(x1, y), d(x2, y))),
        lambda: check3("d(y,x1^x2)=d(y,x1)", lambda x1, x2, y: d(y, mt(x1, x2)) == d(y, x1)),
        lambda: check4(
            "d(x1,y1)^d(x2,y2)=d(x1^x2,y1)",
            lambda x1, x2, y1, y2: mt(d(x1, y1), d(x2, y2)) == d(mt(x1, x2), y1),
        ),
        lambda: check3("d(x1vx2,y)=d(x1,y)vd(x2,y)", lambda x1, x2, y: d(jn(x1, x2), y) == jn(d(x1, y), d(x2, y))),
        lambda: check3("d(y,x1vx2)=d(y,x1)", lambda x1, x2, y: d(y, jn(x1, x2)) == d(y, x1)),
        lambda: check4(
            "d(x1,y1)vd(x2,y2)=d(x1vx2,y1)",
            lambda x1, x2, y1, y2: jn(d(x1, y1), d(x2, y2)) == d(jn(x1, x2), y1),
        ),
        lambda: check3("d(y,x1*x2)=d(y,x1)*d(y,x2)", lambda x1, x2, y: d(y, ml(x1, x2)) == ml(d(y, x1), d(y, x2))),
        lambda: check3("d(x1*x2,y)=d(x1,y)", lambda x1, x2, y: d(ml(x1, x2), y) == d(x1, y)),
        lambda: check4(
            "d(y1,x1)*d(y2,x2)=d(y1,x1*x2)",
            lambda x1, x2, y1, y2: ml(d(y1, x1), d(y2, x2)) == d(y1, ml(x1, x2)),
        ),
        lambda: check2("d(y,x^-1)=d(y,x)^-1", lambda x, y: d(y, iv(x)) == iv(d(y, x))),
        lambda: check2("d(x^-1,y)=d(x,y)", lambda x, y: d(iv(x), y) == d(x, y)),
        # Derived dual distributivity check
        lambda: check3(
            "xv(y^z)=(xvy)^(xvz)",
            lambda x, y, z: jn(x, mt(y, z)) == mt(jn(x, y), jn(x, z)),
        ),
    ]

    for fn in checks:
        err = fn()
        if err is not None:
            return (passed, err)
    return (passed, None)


def check_lemma_21(alg):
    """Verify Lemma 2.1 congruence decomposition Phi(a) = ([a]_1, [a]_2)."""
    _, elems, d, mt, jn, ml, iv = alg
    a0 = elems[0]
    c1 = {x: d(x, a0) for x in elems}
    c2 = {x: d(a0, x) for x in elems}
    # Independence of a0
    for a1 in elems:
        for x in elems:
            for y in elems:
                assert (d(x, a0) == d(y, a0)) == (d(x, a1) == d(y, a1))
                assert (d(a0, x) == d(a0, y)) == (d(a1, x) == d(a1, y))
    # Injectivity & surjectivity of Phi(a) = ([a]_1, [a]_2)
    phi_map = {a: (c1[a], c2[a]) for a in elems}
    assert len(set(phi_map.values())) == len(elems)
    r1 = sorted(set(c1.values()))
    r2 = sorted(set(c2.values()))
    assert len(r1) * len(r2) == len(elems)
    for u in r1:
        for v in r2:
            c = d(u, v)
            assert c1[c] == u and c2[c] == v
    # Homomorphism of Phi
    for x in elems:
        for y in elems:
            assert phi_map[d(x, y)] == (c1[x], c2[y])
            assert phi_map[mt(x, y)] == (c1[mt(x, y)], c2[x])
            assert phi_map[jn(x, y)] == (c1[jn(x, y)], c2[x])
            assert phi_map[ml(x, y)] == (c1[x], c2[ml(x, y)])
        assert phi_map[iv(x)] == (c1[x], c2[iv(x)])


# Syntactic L-term AST:
#   ("var", name)
#   ("d", t, s)
#   ("and", t, s)
#   ("or", t, s)
#   ("mul", t, s)
#   ("inv", t)


def t_var(name):
    return ("var", name)


def t_d(a, b):
    return ("d", a, b)


def t_and(a, b):
    return ("and", a, b)


def t_or(a, b):
    return ("or", a, b)


def t_mul(a, b):
    return ("mul", a, b)


def t_inv(a):
    return ("inv", a)


def t_vars(t):
    tag = t[0]
    if tag == "var":
        return {t[1]}
    if tag == "inv":
        return t_vars(t[1])
    return t_vars(t[1]) | t_vars(t[2])


def pi1(t):
    tag = t[0]
    if tag == "var":
        return t
    if tag == "d":
        return pi1(t[1])
    if tag == "and" or tag == "or":
        return (tag, pi1(t[1]), pi1(t[2]))
    if tag == "mul":
        return pi1(t[1])
    if tag == "inv":
        return pi1(t[1])
    raise AssertionError("Unknown tag: " + tag)


def pi2(t):
    tag = t[0]
    if tag == "var":
        return t
    if tag == "d":
        return pi2(t[2])
    if tag == "and" or tag == "or":
        return pi2(t[1])
    if tag == "mul":
        return ("mul", pi2(t[1]), pi2(t[2]))
    if tag == "inv":
        return ("inv", pi2(t[1]))
    raise AssertionError("Unknown tag: " + tag)


def t_subst(t, sigma):
    tag = t[0]
    if tag == "var":
        return sigma[t[1]]
    if tag == "inv":
        return ("inv", t_subst(t[1], sigma))
    return (tag, t_subst(t[1], sigma), t_subst(t[2], sigma))


def eval_term_dg(t, alg, env):
    _, _, d, mt, jn, ml, iv = alg
    tag = t[0]
    if tag == "var":
        return env[t[1]]
    if tag == "d":
        return d(eval_term_dg(t[1], alg, env), eval_term_dg(t[2], alg, env))
    if tag == "and":
        return mt(eval_term_dg(t[1], alg, env), eval_term_dg(t[2], alg, env))
    if tag == "or":
        return jn(eval_term_dg(t[1], alg, env), eval_term_dg(t[2], alg, env))
    if tag == "mul":
        return ml(eval_term_dg(t[1], alg, env), eval_term_dg(t[2], alg, env))
    if tag == "inv":
        return iv(eval_term_dg(t[1], alg, env))
    raise AssertionError("Unknown tag: " + tag)


def eval_term_d(t, lat, env):
    _, _, mt, jn = lat
    tag = t[0]
    if tag == "var":
        return env[t[1]]
    if tag == "and":
        return mt(eval_term_d(t[1], lat, env), eval_term_d(t[2], lat, env))
    if tag == "or":
        return jn(eval_term_d(t[1], lat, env), eval_term_d(t[2], lat, env))
    raise AssertionError("Non-D tag: " + tag)


def eval_term_g(t, grp, env):
    _, _, ml, iv = grp
    tag = t[0]
    if tag == "var":
        return env[t[1]]
    if tag == "mul":
        return ml(eval_term_g(t[1], grp, env), eval_term_g(t[2], grp, env))
    if tag == "inv":
        return iv(eval_term_g(t[1], grp, env))
    raise AssertionError("Non-G tag: " + tag)


def build_nested_terms(var_names, target_count):
    terms = [t_var(v) for v in var_names]
    state = 1234567
    ops = ("d", "and", "or", "mul", "inv")
    while len(terms) < target_count:
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        op = ops[state % 5]
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        a = terms[state % len(terms)]
        if op == "inv":
            terms.append(t_inv(a))
        else:
            state = (state * 1103515245 + 12345) & 0x7FFFFFFF
            b = terms[state % len(terms)]
            terms.append((op, a, b))
    return terms


def suite2_dg():
    c2 = make_chain(2)
    c3 = make_chain(3)
    b2 = make_b2()
    z2 = make_cyclic(2)
    z3 = make_cyclic(3)
    s3 = make_s3()
    prods = [
        make_prod_alg(c2, s3),
        make_prod_alg(c2, z3),
        make_prod_alg(b2, z2),
        make_prod_alg(c3, z2),
    ]
    for alg in prods:
        passed, err = check_all_dg_axioms(alg)
        assert err is None and passed == 29, alg[0] + " failed axiom: " + str(err)
        check_lemma_21(alg)

    # Check syntactic projection properties (1)-(5) on 220 nested terms
    var_names = ("x", "y", "z", "w")
    terms = build_nested_terms(var_names, 220)
    sigmas = [
        {
            "x": t_d(t_and(t_var("u"), t_var("v")), t_mul(t_var("u"), t_inv(t_var("v")))),
            "y": t_or(t_var("v"), t_mul(t_var("u"), t_var("w"))),
            "z": t_inv(t_d(t_var("w"), t_or(t_var("u"), t_var("v")))),
            "w": t_mul(t_and(t_var("u"), t_var("w")), t_var("v")),
        },
        {
            "x": t_var("w"),
            "y": t_d(t_var("u"), t_var("v")),
            "z": t_mul(t_var("u"), t_inv(t_var("u"))),
            "w": t_or(t_and(t_var("u"), t_var("v")), t_var("w")),
        },
        {
            "x": t_inv(t_var("u")),
            "y": t_inv(t_inv(t_var("v"))),
            "z": t_d(t_or(t_var("u"), t_var("w")), t_mul(t_var("v"), t_var("w"))),
            "w": t_d(t_var("v"), t_var("u")),
        },
    ]
    alg_cs = prods[0]  # C2 x S3
    alg_bz = prods[2]  # B2 x Z2
    envs_cs = [
        {"x": (0, 0), "y": (1, 1), "z": (0, 3), "w": (1, 5)},
        {"x": (1, 2), "y": (0, 4), "z": (1, 1), "w": (0, 0)},
    ]
    envs_bz = [
        {"x": (1, 0), "y": (2, 1), "z": (3, 1), "w": (0, 0)},
        {"x": (0, 1), "y": (3, 0), "z": (1, 1), "w": (2, 1)},
    ]
    for t in terms:
        p1 = pi1(t)
        p2 = pi2(t)
        # (1) Var(pi_i(t)) <= Var(t)
        tv = t_vars(t)
        assert t_vars(p1) <= tv
        assert t_vars(p2) <= tv
        # (2) idempotence on pure L_D and L_G terms
        assert pi1(p1) == p1
        assert pi2(p2) == p2
        # (3) pi_i(sigma(t)) = sigma_i(pi_i(t))
        for sig in sigmas:
            sig1 = {k: pi1(v) for k, v in sig.items()}
            sig2 = {k: pi2(v) for k, v in sig.items()}
            st = t_subst(t, sig)
            assert pi1(st) == t_subst(p1, sig1)
            assert pi2(st) == t_subst(p2, sig2)
        # (4) t = d(pi1(t), pi2(t)) and (5) alpha(t) = (alpha1(pi1(t)), alpha2(pi2(t)))
        dt = t_d(p1, p2)
        for env in envs_cs:
            e1 = {k: v[0] for k, v in env.items()}
            e2 = {k: v[1] for k, v in env.items()}
            val = eval_term_dg(t, alg_cs, env)
            assert val == eval_term_dg(dt, alg_cs, env)
            assert val == (eval_term_d(p1, c2, e1), eval_term_g(p2, s3, e2))
        for env in envs_bz:
            e1 = {k: v[0] for k, v in env.items()}
            e2 = {k: v[1] for k, v in env.items()}
            val = eval_term_dg(t, alg_bz, env)
            assert val == eval_term_dg(dt, alg_bz, env)
            assert val == (eval_term_d(p1, b2, e1), eval_term_g(p2, z2, e2))

    print(
        "SUITE2_DG=PASS algs=4 axioms_per_alg=29 lemma21=OK terms=%d sigmas=%d"
        % (len(terms), len(sigmas))
    )


# =============================================================================
# Suite 3: Lifted witnesses Sigma_null and Sigma_inf + D unitary exact check
# =============================================================================


def suite3_witnesses():
    x = t_var("x")
    y = t_var("y")
    z = t_var("z")
    w = t_var("w")

    # Sigma_null = { d(x ^ y, x) = d(z v w, x) }
    null_lhs = t_d(t_and(x, y), x)
    null_rhs = t_d(t_or(z, w), x)
    assert (t_vars(null_lhs) | t_vars(null_rhs)) == {"x", "y", "z", "w"}
    assert pi1(null_lhs) == t_and(x, y)
    assert pi1(null_rhs) == t_or(z, w)
    assert pi2(null_lhs) == x
    assert pi2(null_rhs) == x

    # Sigma_inf = { d(x, x*y*x^-1*y^-1) = d(x, x*x^-1) }
    comm_left = t_mul(t_mul(t_mul(x, y), t_inv(x)), t_inv(y))
    comm_right = t_mul(t_mul(x, t_mul(y, t_inv(x))), t_inv(y))
    id_x = t_mul(x, t_inv(x))
    for comm in (comm_left, comm_right):
        inf_lhs = t_d(x, comm)
        inf_rhs = t_d(x, id_x)
        assert (t_vars(inf_lhs) | t_vars(inf_rhs)) == {"x", "y"}
        assert pi1(inf_lhs) == x
        assert pi1(inf_rhs) == x
        assert pi2(inf_lhs) == comm
        assert pi2(inf_rhs) == id_x

    # Check S = {f : {x,y,z,w} -> {0,1} | f(x)^f(y) = f(z)vf(w)} from PROOF.md 2.4(1)
    s_hom = []
    for mask in range(16):
        fx = (mask >> 0) & 1
        fy = (mask >> 1) & 1
        fz = (mask >> 2) & 1
        fw = (mask >> 3) & 1
        if (fx & fy) == (fz | fw):
            s_hom.append({"x": fx, "y": fy, "z": fz, "w": fw})
    assert len(s_hom) == 6
    assert {"x": 0, "y": 0, "z": 0, "w": 0} in s_hom
    assert {"x": 1, "y": 1, "z": 1, "w": 1} in s_hom

    # Construct Example 4.1 unitary exact unifier sigma_1^*(x_i) = phi v V{y_j | f_j(x_i) = 1}
    # directly from s_hom (6 maps -> 6 variables y0..y5) and check exact kernel equality.
    y_vars = [t_var("y" + str(k)) for k in range(len(s_hom))]
    phi_terms = []
    for i in range(len(s_hom)):
        for j in range(i + 1, len(s_hom)):
            phi_terms.append(t_and(y_vars[i], y_vars[j]))
    phi = phi_terms[0]
    for pt in phi_terms[1:]:
        phi = t_or(phi, pt)
    sigma_star = {}
    for vn in ("x", "y", "z", "w"):
        disj = [y_vars[k] for k, f in enumerate(s_hom) if f[vn] == 1]
        assert disj
        rhs = disj[0]
        for dt in disj[1:]:
            rhs = t_or(rhs, dt)
        sigma_star[vn] = t_or(phi, rhs)

    d_terms = [x, y, z, w, t_and(x, y), t_or(z, w), t_and(x, z), t_or(y, w), t_and(x, t_or(y, z)), t_or(x, t_and(y, w))]
    c2 = make_chain(2)
    b2 = make_b2()
    c3 = make_chain(3)
    s_sigs = [tuple(eval_term_d(t, c2, f) for f in s_hom) for t in d_terms]
    # Verify across all 2^6 = 64 maps g: Y -> {0,1} that g o sigma_star in S and exact kernel matches
    star_sigs = [[] for _ in d_terms]
    for g_mask in range(1 << len(s_hom)):
        g_env = {"y" + str(k): (g_mask >> k) & 1 for k in range(len(s_hom))}
        ev = {vn: eval_term_d(sigma_star[vn], c2, g_env) for vn in ("x", "y", "z", "w")}
        assert ev in s_hom, "g o sigma_star not in S"
        for ti, t in enumerate(d_terms):
            star_sigs[ti].append(eval_term_d(t, c2, ev))
    for i in range(len(d_terms)):
        for j in range(i + 1, len(d_terms)):
            assert (tuple(star_sigs[i]) == tuple(star_sigs[j])) == (s_sigs[i] == s_sigs[j])

    # Verify ker(h_D o sigma_star) <= ker(h_D o tau) on B2 and C3 for 3 concrete D-unifiers
    tau_d_list = [
        {"x": t_var("u"), "y": t_var("u"), "z": t_var("u"), "w": t_var("u")},
        {"x": t_and(t_var("u"), t_var("v")), "y": t_var("u"), "z": t_and(t_var("u"), t_var("v")), "w": t_and(t_var("u"), t_var("v"))},
        {"x": t_or(t_var("u"), t_var("v")), "y": t_or(t_var("u"), t_var("v")), "z": t_var("u"), "w": t_var("v")},
    ]
    checked_tau = 0
    for tau in tau_d_list:
        for lat in (b2, c3):
            for u_val in lat[1]:
                for v_val in lat[1]:
                    env = {"u": u_val, "v": v_val}
                    ev = {k: eval_term_d(val, lat, env) for k, val in tau.items()}
                    assert eval_term_d(t_and(x, y), lat, ev) == eval_term_d(t_or(z, w), lat, ev)
                    t_vals = [eval_term_d(t, lat, ev) for t in d_terms]
                    for i in range(len(d_terms)):
                        for j in range(i + 1, len(d_terms)):
                            if tuple(star_sigs[i]) == tuple(star_sigs[j]):
                                assert t_vals[i] == t_vals[j]
                    checked_tau += 1

    print(
        "SUITE3_WITNESSES=PASS sigma_null=OK sigma_inf=OK S_size=%d sigma_star_g=64 d_tau_checks=%d"
        % (len(s_hom), checked_tau)
    )


# =============================================================================
# Suite 4: Kernel decomposition & instantiation preorder (Lemma 2.3)
# =============================================================================


def fg_reduce(word):
    """Exact free-group word reducer: word is tuple of (var_name, sign in {+1,-1})."""
    stack = []
    for sym, sgn in word:
        if stack and stack[-1][0] == sym and stack[-1][1] == -sgn:
            stack.pop()
        else:
            stack.append((sym, sgn))
    return tuple(stack)


def fg_inv(word):
    return tuple((sym, -sgn) for sym, sgn in reversed(word))


def fg_mul(w1, w2):
    return fg_reduce(w1 + w2)


def fg_eval_term(t, env):
    tag = t[0]
    if tag == "var":
        return env[t[1]]
    if tag == "mul":
        return fg_mul(fg_eval_term(t[1], env), fg_eval_term(t[2], env))
    if tag == "inv":
        return fg_inv(fg_eval_term(t[1], env))
    raise AssertionError("Non-G tag: " + tag)


def fg_pow_term(base_t, k):
    """Construct syntactic constant-free L_G term for base_t^k."""
    if k == 0:
        return t_mul(base_t, t_inv(base_t))
    atom = base_t if k > 0 else t_inv(base_t)
    count = k if k > 0 else -k
    cur = atom
    for _ in range(count - 1):
        cur = t_mul(cur, atom)
    return cur


def fd2_normal_form(t):
    """Exact normal form in free distributive lattice F_D({u, v}) (4 elements).

    Represented by truth table on (u, v) in {(0,0),(0,1),(1,0),(1,1)}.
    """
    pts = ((0, 0), (0, 1), (1, 0), (1, 1))
    c2 = make_chain(2)
    return tuple(eval_term_d(t, c2, {"u": p[0], "v": p[1]}) for p in pts)


def suite4_preorder_decomp():
    # Free D({u,v}) elements represented syntactically (4 distinct elements)
    u = t_var("u")
    v = t_var("v")
    x = t_var("x")
    y = t_var("y")
    d_choices = [t_and(u, v), u, v, t_or(u, v)]
    # Free G({u,v}) choices (small distinct syntactic terms)
    g_choices = [
        t_mul(u, t_inv(u)),
        u,
        v,
        t_inv(u),
        t_mul(u, v),
    ]
    # Build product substitutions sigma: {x, y} -> d(sigma1, sigma2)
    d_sigs = []
    for a in d_choices:
        for b in d_choices:
            d_sigs.append({"x": a, "y": b})
    g_sigs = []
    for a in g_choices:
        for b in g_choices:
            g_sigs.append({"x": a, "y": b})
    # Pick 6 representative D-subs and 6 representative G-subs => 36 combined subs => 1296 pairs
    d_sel = [d_sigs[i] for i in (0, 1, 5, 6, 9, 15)]
    g_sel = [g_sigs[i] for i in (0, 1, 7, 11, 12, 22)]

    # Rich term banks including d(t1, x0) and d(x0, t2) witnesses (x0 = x)
    d_test_terms = [x, y, t_and(x, y), t_or(x, y)]
    g_test_terms = [
        x,
        y,
        t_inv(x),
        t_inv(y),
        t_mul(x, y),
        t_mul(x, t_inv(y)),
        t_mul(t_inv(x), y),
        t_mul(x, t_mul(y, t_inv(x))),
        t_mul(x, t_inv(x)),
    ]
    comb_terms = [t_d(dt, x) for dt in d_test_terms] + [t_d(x, gt) for gt in g_test_terms]
    comb_terms.extend([t_d(t_and(x, y), t_mul(x, y)), t_d(t_or(x, y), t_inv(y))])

    g_env_id = {"u": (("u", 1),), "v": (("v", 1),)}

    def d_ker_sig(ds):
        # Map each d_test_term to its F_D({u,v}) normal form under ds
        return tuple(fd2_normal_form(t_subst(t, ds)) for t in d_test_terms)

    def g_ker_sig(gs):
        return tuple(fg_eval_term(t_subst(t, gs), g_env_id) for t in g_test_terms)

    def ker_le(sig_a, sig_b):
        # True iff for all i, j: sig_a[i] == sig_a[j] => sig_b[i] == sig_b[j]
        buckets = {}
        for va, vb in zip(sig_a, sig_b):
            if va in buckets:
                if buckets[va] != vb:
                    return False
            else:
                buckets[va] = vb
        return True

    comb_subs = []
    comb_ksigs = []
    d_ksigs = [d_ker_sig(ds) for ds in d_sel]
    g_ksigs = [g_ker_sig(gs) for gs in g_sel]
    for di, ds in enumerate(d_sel):
        for gi, gs in enumerate(g_sel):
            sig = {"x": t_d(ds["x"], gs["x"]), "y": t_d(ds["y"], gs["y"])}
            # Verify syntactic projection round-trip e(sigma) = (sigma1, sigma2)
            assert pi1(sig["x"]) == ds["x"] and pi1(sig["y"]) == ds["y"]
            assert pi2(sig["x"]) == gs["x"] and pi2(sig["y"]) == gs["y"]
            ksig = []
            for t in comb_terms:
                st = t_subst(t, sig)
                v1 = fd2_normal_form(pi1(st))
                v2 = fg_eval_term(pi2(st), g_env_id)
                ksig.append((v1, v2))
            comb_subs.append((di, gi, sig))
            comb_ksigs.append(tuple(ksig))

    ker_pairs = 0
    ker_true = 0
    for i in range(len(comb_subs)):
        di, gi, _ = comb_subs[i]
        for j in range(len(comb_subs)):
            dj, gj, _ = comb_subs[j]
            lhs = ker_le(comb_ksigs[i], comb_ksigs[j])
            rhs = ker_le(d_ksigs[di], d_ksigs[dj]) and ker_le(g_ksigs[gi], g_ksigs[gj])
            assert lhs == rhs, "Lemma 2.3(2) kernel decomposition failed"
            ker_pairs += 1
            if lhs:
                ker_true += 1

    # Instantiation preorder decomposition check (Lemma 2.3(1)):
    # Use finite substitution space tau_1: {u,v} -> d_choices,
    # tau_2: {u,v} -> {u, v, inv(u), inv(v), u*u^-1, u*v}.
    tau1_list = [{"u": a, "v": b} for a in d_choices for b in d_choices]
    g_tau_pool = [u, v, t_inv(u), t_inv(v), t_mul(u, t_inv(u)), t_mul(u, v)]
    tau2_list = [{"u": a, "v": b} for a in g_tau_pool for b in g_tau_pool]

    d_nf = [[fd2_normal_form(ds["x"]), fd2_normal_form(ds["y"])] for ds in d_sel]
    g_nf = [[fg_eval_term(gs["x"], g_env_id), fg_eval_term(gs["y"], g_env_id)] for gs in g_sel]

    d_inst = [[False] * len(d_sel) for _ in range(len(d_sel))]
    d_wit = [[None] * len(d_sel) for _ in range(len(d_sel))]
    for i, ds in enumerate(d_sel):
        for j in range(len(d_sel)):
            for t1 in tau1_list:
                rx = fd2_normal_form(t_subst(ds["x"], t1))
                ry = fd2_normal_form(t_subst(ds["y"], t1))
                if rx == d_nf[j][0] and ry == d_nf[j][1]:
                    d_inst[j][i] = True
                    d_wit[j][i] = t1
                    break

    g_inst = [[False] * len(g_sel) for _ in range(len(g_sel))]
    g_wit = [[None] * len(g_sel) for _ in range(len(g_sel))]
    for i, gs in enumerate(g_sel):
        for j in range(len(g_sel)):
            for t2 in tau2_list:
                rx = fg_eval_term(t_subst(gs["x"], t2), g_env_id)
                ry = fg_eval_term(t_subst(gs["y"], t2), g_env_id)
                if rx == g_nf[j][0] and ry == g_nf[j][1]:
                    g_inst[j][i] = True
                    g_wit[j][i] = t2
                    break

    neg_inst_checked = 0
    inst_true = 0
    inst_pairs = 0
    for i in range(len(comb_subs)):
        di, gi, si = comb_subs[i]
        for j in range(len(comb_subs)):
            dj, gj, sj = comb_subs[j]
            inst_pairs += 1
            if d_inst[dj][di] and g_inst[gj][gi]:
                # Lift witness tau(w) = d(tau1(w), tau2(w)) and verify directly
                t1 = d_wit[dj][di]
                t2 = g_wit[gj][gi]
                tau = {"u": t_d(t1["u"], t2["u"]), "v": t_d(t1["v"], t2["v"])}
                for vn in ("x", "y"):
                    lhs_t = t_subst(si[vn], tau)
                    rhs_t = sj[vn]
                    assert fd2_normal_form(pi1(lhs_t)) == fd2_normal_form(pi1(rhs_t))
                    assert fg_eval_term(pi2(lhs_t), g_env_id) == fg_eval_term(pi2(rhs_t), g_env_id)
                # Also verify Lemma 3.1 (VoR p. 6): inst_le => ker_le
                assert ker_le(comb_ksigs[i], comb_ksigs[j])
                inst_true += 1
            else:
                # Verify exhaustively on all 1296 - inst_true negative pairs that no lifted
                # tau(w) = d(tau1(w), tau2(w)) from tau1_list x tau2_list maps si to sj.
                # By projection property (3), tau lifts iff tau1 witnesses d_inst and tau2
                # witnesses g_inst; re-verify the failing coordinate directly on pi_1 / pi_2.
                if not d_inst[dj][di]:
                    for t1 in tau1_list:
                        tau = {"u": t_d(t1["u"], u), "v": t_d(t1["v"], v)}
                        ok1 = all(
                            fd2_normal_form(pi1(t_subst(si[vn], tau))) == fd2_normal_form(pi1(sj[vn]))
                            for vn in ("x", "y")
                        )
                        assert not ok1, "Found unexpected D-coordinate witness"
                else:
                    for t2 in tau2_list:
                        tau = {"u": t_d(u, t2["u"]), "v": t_d(v, t2["v"])}
                        ok2 = all(
                            fg_eval_term(pi2(t_subst(si[vn], tau)), g_env_id) == fg_eval_term(pi2(sj[vn]), g_env_id)
                            for vn in ("x", "y")
                        )
                        assert not ok2, "Found unexpected G-coordinate witness"
                neg_inst_checked += 1

    print(
        "SUITE4_PREORDER=PASS subs=%d ker_pairs=%d ker_true=%d inst_pairs=%d inst_true=%d neg_inst_checked=%d"
        % (len(comb_subs), ker_pairs, ker_true, inst_pairs, inst_true, neg_inst_checked)
    )


# =============================================================================
# Suite 5: Commutator witness tp_ex(G) = infinity
# =============================================================================


def suite5_commutator():
    # Part A: Full syntactic free-group reduction on |p|, |q| <= 5 (80 primitive pairs)
    x = t_var("x")
    y = t_var("y")
    z = t_var("z")
    z_env = {"z": (("z", 1),)}
    comm = t_mul(t_mul(t_mul(x, y), t_inv(x)), t_inv(y))
    x_id = t_mul(x, t_inv(x))

    prims_small = []
    for p in range(-5, 6):
        for q in range(-5, 6):
            if is_primitive(p, q):
                prims_small.append((p, q))

    etas_small = {}
    sigs_small = {}
    for p, q in prims_small:
        sig = {"x": fg_pow_term(z, p), "y": fg_pow_term(z, q)}
        sigs_small[(p, q)] = sig
        # Verify sigma_{p,q} unifies Sigma_2^* syntactically in F_G({z})
        assert fg_eval_term(t_subst(comm, sig), z_env) == ()
        assert fg_eval_term(t_subst(x_id, sig), z_env) == ()
        # eta_{p,q} = x^q * y^-p approx x * x^-1
        eta = t_mul(fg_pow_term(x, q), fg_pow_term(y, -p))
        etas_small[(p, q)] = eta
        assert fg_eval_term(t_subst(eta, sig), z_env) == ()

    syn_fails = 0
    for p, q in prims_small:
        eta = etas_small[(p, q)]
        for p2, q2 in prims_small:
            res = fg_eval_term(t_subst(eta, sigs_small[(p2, q2)]), z_env)
            det = p2 * q - q2 * p
            if (p2, q2) == (p, q) or (p2, q2) == (-p, -q):
                assert det == 0
                assert res == ()
            else:
                assert det != 0
                assert len(res) == (det if det > 0 else -det)
                sgn = 1 if det > 0 else -1
                assert res == (("z", sgn),) * len(res)
                syn_fails += 1

    # Part B: Completeness decomposition check on all (a, b) in [-6, 6]^2
    w = t_var("w")
    w_env = {"w": (("w", 1),)}
    comp_checks = 0
    for a in range(-6, 7):
        for b in range(-6, 7):
            if a == 0 and b == 0:
                p, q, m = 1, 0, 0
            else:
                m = igcd(a, b)
                p = a // m
                q = b // m
            assert is_primitive(p, q)
            sig = {"x": fg_pow_term(z, p), "y": fg_pow_term(z, q)}
            tau = {"z": fg_pow_term(w, m)}
            assert fg_eval_term(t_subst(sig["x"], tau), w_env) == fg_eval_term(
                fg_pow_term(w, a), w_env
            )
            assert fg_eval_term(t_subst(sig["y"], tau), w_env) == fg_eval_term(
                fg_pow_term(w, b), w_env
            )
            # Also verify abelianization determinant holds
            assert a * q - b * p == 0
            comp_checks += 1

    # Part C: Broad exact integer determinant / abelianization grid |p|, |q| <= 12
    prims_big = []
    for p in range(-12, 13):
        for q in range(-12, 13):
            if is_primitive(p, q):
                prims_big.append((p, q))
    assert (1, 0) in prims_big and (0, 1) in prims_big
    big_pairs = 0
    for p, q in prims_big:
        for p2, q2 in prims_big:
            det = p2 * q - q2 * p
            if (p2, q2) == (p, q) or (p2, q2) == (-p, -q):
                assert det == 0
            else:
                assert det != 0
            big_pairs += 1

    # Canonical half-plane representative count (one per sign pair)
    canon_big = [(p, q) for p, q in prims_big if (p > 0) or (p == 0 and q > 0)]
    assert len(canon_big) * 2 == len(prims_big)

    print(
        "SUITE5_COMM=PASS prim_small=%d syn_fails=%d comp=%d prim_big=%d canon_big=%d big_pairs=%d"
        % (len(prims_small), syn_fails, comp_checks, len(prims_big), len(canon_big), big_pairs)
    )


# =============================================================================
# Suite 6: Negative controls
# =============================================================================


def suite6_negative_controls():
    x = t_var("x")
    y = t_var("y")
    z = t_var("z")
    w = t_var("w")

    # NC1: Raw un-lifted x ^ y = z v w yields non-trivial pi_2 = {x = z}
    raw1_l = t_and(x, y)
    raw1_r = t_or(z, w)
    assert pi2(raw1_l) == x and pi2(raw1_r) == z
    assert pi2(raw1_l) != pi2(raw1_r)

    # NC2: Raw un-lifted x*y*x^-1*y^-1 = y*y^-1 yields non-trivial pi_1 = {x = y}
    raw2_l = t_mul(t_mul(t_mul(x, y), t_inv(x)), t_inv(y))
    raw2_r = t_mul(y, t_inv(y))
    assert pi1(raw2_l) == x and pi1(raw2_r) == y
    assert pi1(raw2_l) != pi1(raw2_r)

    # NC3: Non-distributive lattices M3 and N5 crossed with Z2 fail D (x) G axiom
    z2 = make_cyclic(2)
    m3_alg = make_prod_alg(make_m3(), z2)
    n5_alg = make_prod_alg(make_n5(), z2)
    _, m3_err = check_all_dg_axioms(m3_alg)
    _, n5_err = check_all_dg_axioms(n5_alg)
    assert m3_err == "x^(yvz)=(x^y)v(x^z)", "M3 unexpected error: " + str(m3_err)
    assert n5_err == "x^(yvz)=(x^y)v(x^z)", "N5 unexpected error: " + str(n5_err)

    # NC4: Non-primitive (2p, 2q) and negated (-p, -q) share exact same kernel as (p, q)
    # on a comprehensive grid of test words x^a * y^b in F_G({z}).
    z_env = {"z": (("z", 1),)}
    test_words = [
        t_mul(fg_pow_term(x, a), fg_pow_term(y, b))
        for a in range(-3, 4)
        for b in range(-3, 4)
    ]

    def g_word_ker(p, q):
        sig = {"x": fg_pow_term(z, p), "y": fg_pow_term(z, q)}
        vals = [fg_eval_term(t_subst(tw, sig), z_env) for tw in test_words]
        eqs = set()
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                if vals[i] == vals[j]:
                    eqs.add((i, j))
        return eqs

    for p, q in ((1, 0), (0, 1), (1, 1), (2, 1), (3, -2)):
        k_base = g_word_ker(p, q)
        k_neg = g_word_ker(-p, -q)
        k_dbl = g_word_ker(2 * p, 2 * q)
        assert k_base == k_neg
        assert k_base == k_dbl

    # NC5: Free semigroup (non-commutative) rejects x*y = y*x under id_X, whereas CS
    # accepts it via Hilbert basis {(1,1)} and unitary exact unifier sigma_H(x)=sigma_H(y)=w1.
    id_env = {"x": (("x", 1),), "y": (("y", 1),)}
    assert fg_eval_term(t_mul(x, y), id_env) != fg_eval_term(t_mul(y, x), id_env)
    comm_cs_basis = cs_hilbert_basis(((1, -1),), 2)
    assert comm_cs_basis == ((1, 1),)
    assert cs_valid_unifier(((1, -1),), cs_matrix_from_cols(list(comm_cs_basis), 2), 2)
    # Non-unifiable CS equation x*y = x fails row-covering on its Hilbert basis
    nu_basis = cs_hilbert_basis(((0, 1),), 2)
    assert not cs_is_row_covering(nu_basis, tuple(range(len(nu_basis))), 2)
    # Non-primitive (2, 2) shares eta_{1,1} = x*y^-1 with primitive (1, 1), showing
    # gcd = 1 is required for canonical representatives in the mu-set.
    assert not is_primitive(2, 2)
    eta_11 = t_mul(x, t_inv(y))
    sig_22 = {"x": fg_pow_term(z, 2), "y": fg_pow_term(z, 2)}
    assert fg_eval_term(t_subst(eta_11, sig_22), z_env) == ()

    print("SUITE6_NEG=PASS nc1_pi2=x!=z nc2_pi1=x!=y nc3_m3_n5=%s nc4_same_ker=5 nc5_noncomm=OK" % m3_err)


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_cs()
    suite2_dg()
    suite3_witnesses()
    suite4_preorder_decomp()
    suite5_commutator()
    suite6_negative_controls()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
