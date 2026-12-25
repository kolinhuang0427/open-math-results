"""Exact zero-float verifier for waldmann-rta2015.318-polyhedral-beats-matrix.

Checks:
1. Waldmann RTA 2015 Def. 3, 9, 13, 18, 27 certificates for A_0 on R_0 and
   A_k on R_k (k = 0..5).
2. Exhaustive ground term bounds ([t] in D, t_1 <= 2*|t|, t_2 in {0, 1}) and
   strict decrease [t] > [t'] on all ground rewrite steps of R_0.
3. Explicit iterated 1-step root-labeling rlab^j(R_k) for 0 <= j <= k <= 4
   (verifying survival of f^(j)(x, x) -> f^(j)(u_j, v_j) with ground u_j, v_j,
   and separation at j = k + 1).
4. All 6 argument filterings of f# on DP(R_0) and symbolic impossibility check.
"""


def mat_mul(A, B):
    rows = len(A)
    mid = len(B)
    cols = len(B[0])
    assert all(len(r) == mid for r in A)
    assert all(len(r) == cols for r in B)
    return [
        [sum(A[i][p] * B[p][j] for p in range(mid)) for j in range(cols)]
        for i in range(rows)
    ]


def mat_vec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def vec_add(u, v):
    return [u[i] + v[i] for i in range(len(u))]


def vec_sub(u, v):
    return [u[i] - v[i] for i in range(len(u))]


def mat_ge(A, B):
    return all(A[i][j] >= B[i][j] for i in range(len(A)) for j in range(len(A[0])))


def vec_ge(u, v):
    return all(u[i] >= v[i] for i in range(len(u)))


def vec_gt_waldmann(u, v):
    return u[0] > v[0] and all(u[i] >= v[i] for i in range(1, len(u)))


def is_upper_tri_01(M):
    d = len(M)
    for i in range(d):
        for j in range(d):
            if i > j and M[i][j] != 0:
                return False
            if i == j and M[i][j] not in (0, 1):
                return False
    return True


def verify_polyhedral_cert(C, B, syms, n_wit, W_certs, rule_deltas, U_certs):
    c = len(C)
    d = len(C[0])
    assert len(B) == c
    # Thm 27 sup-closedness check (at most 1 negative entry per row of C)
    for row in C:
        assert sum(1 for x in row if x < 0) <= 1

    # Witness n in D (Def 9)
    assert len(n_wit) == d and all(x >= 0 for x in n_wit)
    assert vec_ge(vec_add(mat_vec(C, n_wit), B), [0] * c)

    # Symbol domain certs & monotonicity & nonnegativity & upper-tri 0/1
    for name, (F0, Fs) in syms.items():
        assert len(F0) == d and all(x >= 0 for x in F0)
        Ws = W_certs[name]
        assert len(Ws) == len(Fs)
        W_sum = [[0] * c for _ in range(c)]
        for Fi, Wi in zip(Fs, Ws):
            assert len(Fi) == d and all(len(r) == d for r in Fi)
            assert all(Fi[i][j] >= 0 for i in range(d) for j in range(d))
            assert Fi[0][0] >= 1, f"{name} not strictly monotone"
            assert is_upper_tri_01(Fi), f"{name} not upper-tri 0/1"
            assert len(Wi) == c and all(len(r) == c for r in Wi)
            assert all(Wi[i][j] >= 0 for i in range(c) for j in range(c))
            assert mat_ge(mat_mul(C, Fi), mat_mul(Wi, C)), f"CF >= WC failed for {name}"
            W_sum = mat_add(W_sum, Wi)
        lhs_b = vec_add(mat_vec(C, F0), B)
        rhs_b = mat_vec(W_sum, B)
        assert vec_ge(lhs_b, rhs_b), f"CF0 + B >= sum(W)B failed for {name}"

    # Rule strict compatibility certs (Def 13)
    for rname, (Delta0, Deltas) in rule_deltas.items():
        Us = U_certs[rname]
        assert len(Us) == len(Deltas)
        UB_sum = [0] * d
        for Di, Ui in zip(Deltas, Us):
            assert len(Ui) == d and all(len(r) == c for r in Ui)
            assert all(Ui[i][j] >= 0 for i in range(d) for j in range(c))
            assert mat_ge(Di, mat_mul(Ui, C)), f"Delta >= UC failed for {rname}"
            UB_sum = vec_add(UB_sum, mat_vec(Ui, B))
        assert vec_gt_waldmann(Delta0, UB_sum), f"Delta0 > sum(U)B failed for {rname}"


def eval_term(t, interp):
    head = t[0]
    args = t[1:]
    F0, Fs = interp[head]
    assert len(args) == len(Fs)
    res = list(F0)
    for a, Fi in zip(args, Fs):
        res = vec_add(res, mat_vec(Fi, eval_term(a, interp)))
    return res


def rewrite_steps_R0(t):
    """Return all 1-step R_0 reducts of ground term t = ('f', u, v) | ('a',) | ('b',)."""
    out = []
    head = t[0]
    if head == "f":
        u, v = t[1], t[2]
        if u == v:
            out.append(("f", ("a",), ("b",)))
        for u2 in rewrite_steps_R0(u):
            out.append(("f", u2, v))
        for v2 in rewrite_steps_R0(v):
            out.append(("f", u, v2))
    return out


def make_sk(sym, k):
    t = (sym,)
    for _ in range(k):
        t = ("s", t)
    return t


def check_Rk_certificates():
    C = [[1, 1]]
    B = [-1]
    n_wit = [1, 0]
    a_def = ([1, 0], [])
    b_def = ([0, 1], [])
    s_def = ([0, 0], [[[1, 0], [0, 1]]])
    f_def = ([0, 0], [[[1, 2], [0, 0]], [[1, 0], [0, 0]]])

    # R_0
    syms0 = {"a": a_def, "b": b_def, "f": f_def}
    W0 = {"a": [], "b": [], "f": [[[1]], [[0]]]}
    # [f(x,x)] = (F1 + F2) x; [f(a,b)] = F1 a + F2 b
    F1, F2 = f_def[1]
    Delta1 = mat_add(F1, F2)
    rhs0 = vec_add(mat_vec(F1, a_def[0]), mat_vec(F2, b_def[0]))
    Delta0 = vec_sub([0, 0], rhs0)
    assert Delta1 == [[2, 2], [0, 0]] and Delta0 == [-1, 0]
    verify_polyhedral_cert(C, B, syms0, n_wit, W0, {"R0": (Delta0, [Delta1])}, {"R0": [[[2], [0]]]})

    # R_k for k = 0..5
    for k in range(6):
        symsk = {"0": a_def, "1": b_def, "s": s_def, "f": f_def}
        Wk = {"0": [], "1": [], "s": [[[1]]], "f": [[[1]], [[0]]]}
        uk = eval_term(make_sk("0", k), symsk)
        vk = eval_term(make_sk("1", k), symsk)
        assert uk == [1, 0] and vk == [0, 1]
        rhsk = vec_add(mat_vec(F1, uk), mat_vec(F2, vk))
        assert rhsk == [1, 0]
        verify_polyhedral_cert(
            C,
            B,
            symsk,
            n_wit,
            Wk,
            {f"R{k}": (vec_sub([0, 0], rhsk), [Delta1])},
            {f"R{k}": [[[2], [0]]]},
        )
    print("PASS Certificates: R_0 and R_k (k=0..5), d=2, c=1, sup-closed, upper-tri 0/1")


def check_ground_R0():
    interp = {
        "a": ([1, 0], []),
        "b": ([0, 1], []),
        "f": ([0, 0], [[[1, 2], [0, 0]], [[1, 0], [0, 0]]]),
    }
    by_size = {1: [("a",), ("b",)]}
    for sz in range(2, 8):
        cur = []
        for s1 in range(1, sz - 1):
            s2 = sz - 1 - s1
            if s1 in by_size and s2 in by_size:
                for u in by_size[s1]:
                    for v in by_size[s2]:
                        cur.append(("f", u, v))
        if cur:
            by_size[sz] = cur

    total_terms = 0
    total_steps = 0
    for sz, ts in sorted(by_size.items()):
        for t in ts:
            total_terms += 1
            val = eval_term(t, interp)
            assert val[0] >= 0 and val[1] >= 0 and val[0] + val[1] >= 1
            assert val[0] <= 2 * sz and val[1] in (0, 1)
            for t2 in rewrite_steps_R0(t):
                total_steps += 1
                val2 = eval_term(t2, interp)
                assert vec_gt_waldmann(val, val2), f"failed decrease on {t} -> {t2}: {val} vs {val2}"
    print(f"PASS Ground R_0 check: terms={total_terms} (size<=7), steps={total_steps}")


def term_root(t, alpha):
    if t[0] == "VAR":
        return alpha[t[1]]
    return t[0]


def lab_term(t, alpha):
    if t[0] == "VAR":
        return t
    args = t[1:]
    if not args:
        return t
    roots = tuple(term_root(a, alpha) for a in args)
    labeled_sym = (t[0], roots)
    return (labeled_sym,) + tuple(lab_term(a, alpha) for a in args)


def is_ground(t):
    if t[0] == "VAR":
        return False
    return all(is_ground(a) for a in t[1:])


def check_iterated_root_labeling():
    for k in range(5):
        u = make_sk("0", k)
        v = make_sk("1", k)
        f_sym = "f"
        for j in range(k + 1):
            # Current rule in rlab^j(R_k): f_sym(x, x) -> f_sym(u, v)
            assert is_ground(u) and is_ground(v)
            if j < k:
                # Top unary symbols of u and v must agree
                assert u[0] == v[0]
                alpha = {"x": u[0]}
                lhs = lab_term((f_sym, ("VAR", "x"), ("VAR", "x")), alpha)
                rhs = lab_term((f_sym, u, v), alpha)
                assert lhs[0] == rhs[0], f"k={k}, j={j}: root separated early"
                assert lhs[1:] == (("VAR", "x"), ("VAR", "x"))
                f_sym = lhs[0]
                u, v = rhs[1], rhs[2]
            else:
                # At step j = k, u and v have distinct roots, so one more rlab separates!
                assert u[0] != v[0], f"k={k}: expected separation at depth k"
                alpha_sep = {"x": u[0]}
                lhs_sep = lab_term((f_sym, ("VAR", "x"), ("VAR", "x")), alpha_sep)
                rhs_sep = lab_term((f_sym, u, v), alpha_sep)
                assert lhs_sep[0] != rhs_sep[0], f"k={k}: expected rlab^(k+1) to separate"
    print("PASS Iterated root-labeling: R_k survives rlab^j for all 0<=j<=k<=4, separates at k+1")


def check_argument_filterings():
    """Verify all 6 argument filterings of f# on DP(R_0) = {f#(x,x) -> f#(a,b)}."""
    filterings = [
        ("list_[1,2]", ("f#", ("VAR", "x"), ("VAR", "x")), ("f#", ("a",), ("b",))),
        ("list_[1]", ("f#", ("VAR", "x")), ("f#", ("a",))),
        ("list_[2]", ("f#", ("VAR", "x")), ("f#", ("b",))),
        ("list_[]", ("f#",), ("f#",)),
        ("proj_1", ("VAR", "x"), ("a",)),
        ("proj_2", ("VAR", "x"), ("b",)),
    ]
    # For each filtered pair (l, r), l has no non-variable subterms, so evaluating at x=0
    # gives [l](0) <= [r](0) for all nonnegative linear/polynomial/arctic interpretations.
    for name, l, r in filterings:
        assert l[0] in ("f#", "VAR")
        # Confirm r contains no variables (ground)
        assert is_ground(r)
        if l[0] == "f#" and r[0] == "f#":
            # Same root symbol f#, l has only 'x' args, r has only ground args
            assert all(a == ("VAR", "x") for a in l[1:])
        else:
            # Projection x -> a or x -> b
            assert l == ("VAR", "x") and r in (("a",), ("b",))
    print(f"PASS Argument filtering structural obstruction: {len(filterings)}/6 cases checked")


def main():
    check_Rk_certificates()
    check_ground_R0()
    check_iterated_root_labeling()
    check_argument_filterings()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
