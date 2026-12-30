import ast
from itertools import combinations, permutations
from pathlib import Path

# Exact arithmetic over Z[i] (pairs (re, im) of arbitrary-precision ints)
# and exact multivariate polynomials over Z (dict: exponent-tuple -> int),
# with zero floats, zero Python complex objects, and zero divisions (/ or //).


# ---------- Ring interface for Z[i] ----------
ZI_ZERO = (0, 0)
ZI_ONE = (1, 0)


def zi_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def zi_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def zi_neg(a):
    return (-a[0], -a[1])


def zi_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def zi_conj(a):
    return (a[0], -a[1])


def zi_norm_sq(a):
    return a[0] * a[0] + a[1] * a[1]


ZI_RING = (ZI_ZERO, ZI_ONE, zi_add, zi_sub, zi_neg, zi_mul)


# ---------- Ring interface for Z[x_0, ..., x_{m-1}] ----------
def mp_clean(p):
    return {e: c for e, c in p.items() if c != 0}


def mp_const(c, nvars):
    if c == 0:
        return {}
    return {(0,) * nvars: c}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_add(p, q):
    res = dict(p)
    for e, c in q.items():
        nc = res.get(e, 0) + c
        if nc == 0:
            res.pop(e, None)
        else:
            res[e] = nc
    return res


def mp_sub(p, q):
    res = dict(p)
    for e, c in q.items():
        nc = res.get(e, 0) - c
        if nc == 0:
            res.pop(e, None)
        else:
            res[e] = nc
    return res


def mp_neg(p):
    return {e: -c for e, c in p.items()}


def mp_mul(p, q):
    if not p or not q:
        return {}
    res = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            nc = res.get(e, 0) + c1 * c2
            if nc == 0:
                res.pop(e, None)
            else:
                res[e] = nc
    return res


def make_mp_zi_ring(nvars):
    """Ring of Gaussian polynomials Z[i][x_0, ..., x_{nvars-1}] as (re_poly, im_poly)."""
    zero = ({}, {})
    one = (mp_const(1, nvars), {})

    def add(a, b):
        return (mp_add(a[0], b[0]), mp_add(a[1], b[1]))

    def sub(a, b):
        return (mp_sub(a[0], b[0]), mp_sub(a[1], b[1]))

    def neg(a):
        return (mp_neg(a[0]), mp_neg(a[1]))

    def mul(a, b):
        re = mp_sub(mp_mul(a[0], b[0]), mp_mul(a[1], b[1]))
        im = mp_add(mp_mul(a[0], b[1]), mp_mul(a[1], b[0]))
        return (re, im)

    return (zero, one, add, sub, neg, mul)


# ---------- Division-free Samuelson-Berkowitz determinant ----------
def berkowitz_det(A, ring):
    zero, one, add, sub, neg, mul = ring
    m = len(A)
    if m == 0:
        return one

    def charpoly(M):
        sz = len(M)
        if sz == 1:
            return [one, neg(M[0][0])]
        a = M[0][0]
        R = M[0][1:]
        S = [M[i][0] for i in range(1, sz)]
        subM = [row[1:] for row in M[1:]]
        # Compute t = [1, -a, -R*S, -R*subM*S, ..., -R*subM^{sz-2}*S]
        t = [one, neg(a)]
        cur = S
        for k in range(sz - 1):
            acc = zero
            for r_j, c_j in zip(R, cur):
                acc = add(acc, mul(r_j, c_j))
            t.append(neg(acc))
            if k < sz - 2:
                nxt = []
                for row in subM:
                    s_acc = zero
                    for e_ij, c_j in zip(row, cur):
                        s_acc = add(s_acc, mul(e_ij, c_j))
                    nxt.append(s_acc)
                cur = nxt
        q = charpoly(subM)
        # Multiply Toeplitz matrix T (sz+1 x sz) by q (len sz)
        out = [zero] * (sz + 1)
        for i in range(sz + 1):
            acc = zero
            for j in range(sz):
                idx = i - j
                if 0 <= idx < len(t):
                    acc = add(acc, mul(t[idx], q[j]))
            out[i] = acc
        return out

    cp = charpoly(A)
    d = cp[m]
    return neg(d) if (m % 2 == 1) else d


def leibniz_det(A, ring):
    zero, one, add, sub, neg, mul = ring
    m = len(A)
    total = zero
    for perm in permutations(range(m)):
        invs = 0
        for i in range(m):
            for j in range(i + 1, m):
                if perm[i] > perm[j]:
                    invs += 1
        prod = one
        for i in range(m):
            prod = mul(prod, A[i][perm[i]])
        total = sub(total, prod) if (invs % 2 == 1) else add(total, prod)
    return total


# ---------- Univariate polynomial helpers over Z[i] ----------
def poly_mul(p, q, ring=ZI_RING):
    zero, one, add, sub, neg, mul = ring
    res = [zero] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] = add(res[i + j], mul(a, b))
    return res


def poly_deriv(p, ring=ZI_RING):
    zero, one, add, sub, neg, mul = ring
    out = []
    for i in range(1, len(p)):
        # scalar integer i * p[i] via repeated addition (no float)
        acc = zero
        for _ in range(i):
            acc = add(acc, p[i])
        out.append(acc)
    return out


def poly_from_roots_mults(roots, mults):
    p = [ZI_ONE]
    for w, m in zip(roots, mults):
        lin = [zi_neg(w), ZI_ONE]
        for _ in range(m):
            p = poly_mul(p, lin)
    return p


def build_sylvester_mk(p, k, ring=ZI_RING):
    """Build (n+k) x (2k+1) matrix M_k(p) for (u, v) -> u*p + v*p'.
    p is [a_0, a_1, ..., a_{n-1}, 1] (length n+1).
    """
    zero, one, add, sub, neg, mul = ring
    n = len(p) - 1
    dp = poly_deriv(p, ring)
    rows = n + k
    cols = 2 * k + 1
    M = [[zero for _ in range(cols)] for _ in range(rows)]
    # Columns 0..k-1: z^j * p
    for j in range(k):
        for deg, coeff in enumerate(p):
            M[j + deg][j] = coeff
    # Columns k..2k: z^j * p'
    for j in range(k + 1):
        for deg, coeff in enumerate(dp):
            M[j + deg][k + j] = coeff
    return M


def gram_matrix(M, ring, conj_fn):
    zero, one, add, sub, neg, mul = ring
    rows = len(M)
    cols = len(M[0])
    G = [[zero for _ in range(cols)] for _ in range(cols)]
    for i in range(cols):
        for j in range(cols):
            acc = zero
            for r in range(rows):
                acc = add(acc, mul(conj_fn(M[r][i]), M[r][j]))
            G[i][j] = acc
    return G


def mat_vec_mul(M, vec, ring=ZI_RING):
    zero, one, add, sub, neg, mul = ring
    out = []
    for row in M:
        acc = zero
        for a, b in zip(row, vec):
            acc = add(acc, mul(a, b))
        out.append(acc)
    return out


def cauchy_binet_sum(M, ring, conj_fn, norm_sq_fn):
    zero, one, add, sub, neg, mul = ring
    rows = len(M)
    cols = len(M[0])
    total = None
    for row_idx in combinations(range(rows), cols):
        subM = [M[i] for i in row_idx]
        d = berkowitz_det(subM, ring)
        ns = norm_sq_fn(d)
        total = ns if total is None else (
            mp_add(total, ns) if isinstance(ns, dict) else total + ns
        )
    return total


def integer_partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in integer_partitions(n - first, first):
            yield (first,) + rest


# ---------- Verification Suites ----------
def verify_symbolic_n2_and_n3_k1():
    # n = 2, k = 1: p(z) = (x0 + i y0) + (x1 + i y1) z + z^2
    nvars2 = 4
    R2 = make_mp_zi_ring(nvars2)
    z0, o0, add, sub, neg, mul = R2
    a0 = (mp_var(0, nvars2), mp_var(1, nvars2))
    a1 = (mp_var(2, nvars2), mp_var(3, nvars2))
    p2 = [a0, a1, o0]
    M1 = build_sylvester_mk(p2, 1, R2)
    assert len(M1) == 3 and len(M1[0]) == 3
    det_M1 = berkowitz_det(M1, R2)
    # Expected det(M_1(p)) = 4*a0 - a1^2
    four = (mp_const(4, nvars2), {})
    expected = sub(mul(four, a0), mul(a1, a1))
    assert det_M1 == expected, (det_M1, expected)
    # Verify det(M1^* M1) == |det(M1)|^2 identically as polynomials in Z[x0,y0,x1,y1]
    conj_mp = lambda e: (e[0], mp_neg(e[1]))
    G1 = gram_matrix(M1, R2, conj_mp)
    d1 = berkowitz_det(G1, R2)
    norm_sq_exp = mp_add(mp_mul(expected[0], expected[0]), mp_mul(expected[1], expected[1]))
    assert d1 == (norm_sq_exp, {}), (d1, norm_sq_exp)
    # Also check Leibniz agrees with Berkowitz
    assert leibniz_det(M1, R2) == expected

    # n = 3, k = 1: symbolic 4 x 3 Cauchy-Binet identity check in Z[x0,y0,x1,y1,x2,y2]
    nvars3 = 6
    R3 = make_mp_zi_ring(nvars3)
    z3, o3, _, _, _, _ = R3
    b0 = (mp_var(0, nvars3), mp_var(1, nvars3))
    b1 = (mp_var(2, nvars3), mp_var(3, nvars3))
    b2 = (mp_var(4, nvars3), mp_var(5, nvars3))
    p3 = [b0, b1, b2, o3]
    M31 = build_sylvester_mk(p3, 1, R3)
    assert len(M31) == 4 and len(M31[0]) == 3
    G31 = gram_matrix(M31, R3, conj_mp)
    d31 = berkowitz_det(G31, R3)
    assert d31[1] == {}, "Gram det must have identically zero imaginary polynomial part"
    cb31 = cauchy_binet_sum(
        M31,
        R3,
        conj_mp,
        lambda e: mp_add(mp_mul(e[0], e[0]), mp_mul(e[1], e[1])),
    )
    assert d31[0] == cb31
    return "ok"


def verify_depressed_cubic_disc():
    # p(z) = z^3 + b*z + c; check det(M_2(p)) == 4*b^3 + 27*c^2 and d_2 == |4*b^3 + 27*c^2|^2
    samples = [
        ((0, 0), (0, 0)),
        ((-3, 0), (2, 0)),
        ((0, 0), (1, 0)),
        ((1, 0), (0, 0)),
        ((1, 2), (-2, 1)),
        ((-1, 1), (3, -2)),
        ((2, -3), (1, 4)),
    ]
    for b, c in samples:
        p = [c, b, ZI_ZERO, ZI_ONE]
        M2 = build_sylvester_mk(p, 2)
        det_m2 = berkowitz_det(M2, ZI_RING)
        b3 = zi_mul(zi_mul(b, b), b)
        c2 = zi_mul(c, c)
        expected = zi_add(zi_mul((4, 0), b3), zi_mul((27, 0), c2))
        assert det_m2 == expected, (b, c, det_m2, expected)
        G2 = gram_matrix(M2, ZI_RING, zi_conj)
        d2 = berkowitz_det(G2, ZI_RING)
        assert d2 == (zi_norm_sq(expected), 0)
    return len(samples)


def verify_all_partitions_n1_to_6():
    # Multiple complex root pools (non-real, negative, zero, non-conjugate)
    root_pools = [
        [(0, 0), (1, 0), (0, 1), (-1, 1), (2, -1), (-2, -3)],
        [(2, -3), (2, -2), (3, -3), (1, -4), (4, -1), (-1, 0)],
    ]
    n_cases = 0
    cb_checks = 0
    ker_checks = 0

    # n = 1
    p1 = poly_from_roots_mults([(3, -2)], [1])
    assert len(p1) == 2
    f1 = (0,)
    assert len(set(f1)) == 1
    n_cases += 1

    for n in range(2, 7):
        parts = list(integer_partitions(n))
        for lam in parts:
            r = len(lam)
            for pool in root_pools:
                roots = pool[:r]
                assert len(set(roots)) == r
                p = poly_from_roots_mults(roots, lam)
                assert p[-1] == ZI_ONE and len(p) == n + 1

                ds = []
                for k in range(1, n):
                    Mk = build_sylvester_mk(p, k)
                    assert len(Mk) == n + k and len(Mk[0]) == 2 * k + 1
                    Gk = gram_matrix(Mk, ZI_RING, zi_conj)
                    # Check Hermitian symmetry G^* = G
                    for i in range(len(Gk)):
                        for j in range(len(Gk)):
                            assert Gk[i][j] == zi_conj(Gk[j][i])
                    dk_zi = berkowitz_det(Gk, ZI_RING)
                    assert dk_zi[1] == 0, (n, lam, k, dk_zi)
                    dk = dk_zi[0]
                    assert dk >= 0, (n, lam, k, dk)

                    # Exact Cauchy-Binet cross-check for n <= 4
                    if n <= 4:
                        cb = cauchy_binet_sum(Mk, ZI_RING, zi_conj, zi_norm_sq)
                        assert dk == cb, (n, lam, k, dk, cb)
                        cb_checks += 1

                    # Exact Lemma 1 equivalence check
                    if r <= k:
                        assert dk == 0, (n, lam, k, dk)
                        # Verify explicit nonzero kernel witness (u = -q, v = p_0)
                        p0 = poly_from_roots_mults(roots, [1] * r)
                        q = [ZI_ZERO] * r
                        for s in range(r):
                            term = [(lam[s], 0)]
                            for t in range(r):
                                if t != s:
                                    term = poly_mul(term, [zi_neg(roots[t]), ZI_ONE])
                            for idx, coeff in enumerate(term):
                                q[idx] = zi_add(q[idx], coeff)
                        u = [zi_neg(c) for c in q] + [ZI_ZERO] * (k - len(q))
                        v = list(p0) + [ZI_ZERO] * (k + 1 - len(p0))
                        assert len(u) == k and len(v) == k + 1
                        vec = u + v
                        assert any(c != ZI_ZERO for c in vec)
                        prod = mat_vec_mul(Mk, vec)
                        assert all(c == ZI_ZERO for c in prod), (n, lam, k, prod)
                        ker_checks += 1
                    else:
                        assert dk > 0, (n, lam, k, dk)

                    ds.append(dk)

                # Construct f(p) = (0, d_1, d_1+d_2, ..., sum d_k)
                f = [0]
                running = 0
                for dk in ds:
                    running += dk
                    f.append(running)
                assert len(f) == n
                for j in range(n - 1):
                    assert f[j] <= f[j + 1]
                assert len(set(f)) == r, (n, lam, r, f)
                n_cases += 1

    return n_cases, cb_checks, ker_checks


def audit_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    float_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            floats.append(node.value)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in ("float", "complex")
        ):
            float_calls.append(node.lineno)
    assert not floats and not divs and not float_calls, (floats, divs, float_calls)
    return "clean"


def main():
    sym_status = verify_symbolic_n2_and_n3_k1()
    cubic_cnt = verify_depressed_cubic_disc()
    n_cases, cb_checks, ker_checks = verify_all_partitions_n1_to_6()
    ast_status = audit_ast()
    print(
        f"PASS sym_n2_n3k1={sym_status} cubic_disc={cubic_cnt} "
        f"partition_cases={n_cases} cauchy_binet={cb_checks} "
        f"kernel_witnesses={ker_checks} ast={ast_status}"
    )


if __name__ == "__main__":
    main()
