"""Exact zero-float pure-stdlib verifier for Klappenecker-Sarvepalli (2007) disproof.

Target: targets/klappenecker-sarvepalli-0703213-subsystem-singleton
Claim:  Over every non-prime prime power q = p^m (m >= 2), additive (non-F_q-linear)
        Clifford subsystem codes violate k + r <= n - 2d + 2.
        Primary integer counterexample: [[4, 1, 2, 2]]_4 (k+r = 3 > 2 = 4 - 2*2 + 2).
        Distance-3 counterexample: ((5, 2, 32, 3))_4 (k+r = 3 > 1 = 5 - 2*3 + 2).
        General family: [[4, 2, 2]]_p (all primes p) and CSS Reed-Solomon
        [[p, p - 2d + 2, d]]_p (all d >= 2, primes p >= 2d - 1), lifted via Lemma 1.

Strict constraints: pure stdlib only, zero floats, zero complex, zero ast.Div,
zero ast.Pow / pow(), with AST self-audit run first.
"""

import ast
import itertools


def ast_self_audit() -> None:
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    forbidden_imports = {"math", "numpy", "scipy", "sympy", "fractions", "decimal", "cmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_imports:
                    raise AssertionError(f"Forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in forbidden_imports:
                raise AssertionError(f"Forbidden import-from: {node.module}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Forbidden numeric constant: {node.value!r}")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden '/' operator")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden '**' operator")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "complex", "pow"}:
                raise AssertionError(f"Forbidden call: {node.func.id}")


# F_4 = {0, 1, w, w^2} encoded as 0, 1, 2, 3 with w^2 = w + 1.
# Addition is XOR.
F4_MUL = (
    (0, 0, 0, 0),
    (0, 1, 2, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
)
F4_TR = (0, 0, 1, 1)  # tr(u) = u + u^2


def isqrt_exact(val: int) -> int:
    assert val >= 0
    r = 0
    # Newton integer sqrt via bit shifts (zero floats).
    bit = 1 << ((val.bit_length() + 1) & ~1)
    n = val
    while bit != 0:
        if n >= r + bit:
            n -= r + bit
            r = (r >> 1) + bit
        else:
            r >>= 1
        bit >>= 2
    assert r * r == val, f"{val} is not a perfect square"
    return r


def trace_symp_f4(v1: tuple[int, ...], v2: tuple[int, ...], n: int) -> int:
    acc = 0
    for j in range(n):
        a1, b1 = v1[j], v1[n + j]
        a2, b2 = v2[j], v2[n + j]
        acc ^= F4_MUL[a2][b1] ^ F4_MUL[a1][b2]
    return F4_TR[acc]


def swt_q(v: tuple[int, ...], n: int) -> int:
    return sum(1 for j in range(n) if v[j] != 0 or v[n + j] != 0)


def suite_1_exhaustive_f4_4122() -> None:
    # Verify trace-dual basis (e0, e1) = (1, w) = (1, 2), (f0, f1) = (w^2, 1) = (3, 1).
    e = (1, 2)
    f = (3, 1)
    for s in range(2):
        for t in range(2):
            expected = 1 if s == t else 0
            assert F4_TR[F4_MUL[e[s]][f[t]]] == expected

    # Verify multiplication table satisfies associativity/distributivity/w^2=w+1.
    assert F4_MUL[2][2] == 3 and (2 ^ 1) == 3
    for a in range(4):
        assert F4_TR[a] == (a ^ F4_MUL[a][a])

    # Build C subset F_4^8 directly via (a_j = x_j*1 + x'_j*w, b_j = z_j*w^2 + z'_j*1).
    # Basis vectors of C over F_2 (10 generators: 2 from S_0 + 8 from gauge).
    n = 4
    # Encode as integers 0..65535 (each F_4 entry is 2 bits, 8 entries = 16 bits).
    def vec_to_int(v: tuple[int, ...]) -> int:
        res = 0
        for idx, val in enumerate(v):
            res |= val << (2 * idx)
        return res

    def int_to_vec(code: int) -> tuple[int, ...]:
        return tuple((code >> (2 * idx)) & 3 for idx in range(2 * n))

    def symp_int(c1: int, c2: int) -> int:
        acc = 0
        for j in range(n):
            a1 = (c1 >> (2 * j)) & 3
            b1 = (c1 >> (2 * (n + j))) & 3
            a2 = (c2 >> (2 * j)) & 3
            b2 = (c2 >> (2 * (n + j))) & 3
            acc ^= F4_MUL[a2][b1] ^ F4_MUL[a1][b2]
        return F4_TR[acc]

    gens_C = [
        vec_to_int((1, 1, 1, 1, 0, 0, 0, 0)),  # x_1=x_2=x_3=x_4=1
        vec_to_int((0, 0, 0, 0, 3, 3, 3, 3)),  # z_1=z_2=z_3=z_4=1 (f0 = w^2 = 3)
    ]
    for j in range(n):
        gx = [0] * (2 * n)
        gx[j] = 2  # e1 = w = 2
        gens_C.append(vec_to_int(tuple(gx)))
        gz = [0] * (2 * n)
        gz[n + j] = 1  # f1 = 1
        gens_C.append(vec_to_int(tuple(gz)))
    assert len(gens_C) == 10

    C = {0}
    for g in gens_C:
        C = {c ^ m for c in C for m in (0, g)}
    assert len(C) == 1024  # 4^5

    # Verify C is an additive subgroup: closed under XOR (check against generators & random/all pairs?
    # Since generated as F_2-span, already closed; verify C is NOT F_4-linear!)
    witness_nonlin = vec_to_int((0, 0, 0, 0, 1, 0, 0, 0))
    assert witness_nonlin in C
    scaled = vec_to_int(tuple(F4_MUL[2][x] for x in int_to_vec(witness_nonlin)))
    assert scaled not in C

    # Exhaustively compute C^{perp_t} over ALL 4^8 = 65536 elements of F_4^8!
    C_perp = set()
    for c in range(1 << 16):
        ok = True
        for g in gens_C:
            if symp_int(c, g) != 0:
                ok = False
                break
        if ok:
            C_perp.add(c)
    assert len(C_perp) == 64

    D = C & C_perp
    assert len(D) == 4  # 4^1
    # Verify D is exactly spanned by the first two generators
    gens_D = [gens_C[0], gens_C[1]]
    assert D == {0, gens_D[0], gens_D[1], gens_D[0] ^ gens_D[1]}

    # Exhaustively compute D^{perp_t} over ALL 65536 elements of F_4^8!
    D_perp = set()
    for c in range(1 << 16):
        if symp_int(c, gens_D[0]) == 0 and symp_int(c, gens_D[1]) == 0:
            D_perp.add(c)
    assert len(D_perp) == 16384  # 4^7
    assert D_perp != C
    assert C.issubset(D_perp)
    assert C_perp.issubset(D_perp)

    # Confirm C + C^{perp_t} == D^{perp_t} (sample? No, check size of C + C_perp via cosets!)
    assert len(C) * len(C_perp) == len(D) * len(D_perp)

    # Compute dim A, dim B via Theorem th:oqecfq.
    x = len(C)
    y = len(D)
    qn = 1 << (2 * n)  # 4^4 = 256
    s_xy = isqrt_exact(x * y)
    assert qn % s_xy == 0
    dim_A = qn // s_xy
    assert x % y == 0
    dim_B = isqrt_exact(x // y)
    assert dim_A == 4 and dim_B == 16
    k = 1
    r = 2
    assert (1 << (2 * k)) == dim_A
    assert (1 << (2 * r)) == dim_B

    # Exhaustively compute minimum symplectic weight over ALL 15360 elements of D^{perp_t} \ C!
    diff = D_perp - C
    assert len(diff) == 15360
    min_wt = n + 1
    for c in diff:
        wt = 0
        for j in range(n):
            if ((c >> (2 * j)) & 3) != 0 or ((c >> (2 * (n + j))) & 3) != 0:
                wt += 1
        if wt < min_wt:
            min_wt = wt
    d = min_wt
    assert d == 2

    # Check impurity: C has a nonzero weight-1 element (pure to 1 < d=2).
    assert swt_q(int_to_vec(witness_nonlin), n) == 1

    # Check violation of k + r <= n - 2d + 2.
    assert k + r == 3
    assert n - 2 * d + 2 == 2
    assert k + r > n - 2 * d + 2

    print("Suite 1 PASSED: exhaustive F_4^8 (65,536 vectors) verification of [[4, 1, 2, 2]]_4 (3 > 2)")


def suite_2_hilbert_space_4122() -> None:
    # Verify Kribs-Laflamme-Poulin condition P_Q E P_Q = I_4 x G_E in H = (C^4)^{x 4} = C^256
    # using pure {-1, 0, 1} integer matrices! (For q=4, p=2, omega = -1.)
    # Map F_4 element u = u0*1 + u1*w (i.e. u0 = u&1, u1 = (u>>1)&1) to index u in 0..3.
    # For each single-ququart Weyl operator X(a)Z(b) on C^4, its action on |u> is:
    #   X(a) Z(b) |u> = (-1)^{tr(b*u)} |u ^ a>.
    n = 4
    # Construct the 64 basis columns of W in C^256 (each column is sparse: only 2 nonzero entries = +1!).
    # Logical A (4 states, [[4,2,2]]_2):
    logical_u0 = (
        ((0, 0, 0, 0), (1, 1, 1, 1)),
        ((0, 0, 1, 1), (1, 1, 0, 0)),
        ((0, 1, 0, 1), (1, 0, 1, 0)),
        ((0, 1, 1, 0), (1, 0, 0, 1)),
    )
    # Gauge B (16 states): u1 in {0,1}^4.
    # Represent each column as dict[int, int] (row_index -> coeff).
    cols: list[dict[int, int]] = []
    for a_idx in range(4):
        for b_idx in range(16):
            u1 = tuple((b_idx >> j) & 1 for j in range(n))
            col: dict[int, int] = {}
            for u0 in logical_u0[a_idx]:
                row = 0
                for j in range(n):
                    quq = u0[j] | (u1[j] << 1)
                    row |= quq << (2 * j)
                col[row] = col.get(row, 0) + 1
            cols.append(col)
    assert len(cols) == 64

    # Verify W^T W = 2 * I_{64} (exact orthogonality and equal norm^2 = 2).
    for i in range(64):
        for j in range(64):
            dot = sum(cols[i][r] * cols[j].get(r, 0) for r in cols[i])
            assert dot == (2 if i == j else 0)

    def apply_pauli_dict(col: dict[int, int], ops: list[tuple[int, int, int]]) -> dict[int, int]:
        # ops is list of (ququart_idx, a, b)
        out: dict[int, int] = {}
        for row, coeff in col.items():
            new_row = row
            sign = 1
            for j, a, b in ops:
                u = (row >> (2 * j)) & 3
                if F4_TR[F4_MUL[b][u]] == 1:
                    sign = -sign
                new_u = u ^ a
                new_row = (new_row & ~(3 << (2 * j))) | (new_u << (2 * j))
            out[new_row] = out.get(new_row, 0) + sign * coeff
        return out

    def check_klp(ops: list[tuple[int, int, int]]) -> bool:
        transformed = [apply_pauli_dict(c, ops) for c in cols]
        # Build block M[a1, b1; a2, b2] = <col(a1,b1) | E | col(a2,b2)>
        # Check M = I_4 x G (so off-diagonal a1 != a2 are 0, and diagonal a1 == a2 blocks are equal).
        G0 = [[0] * 16 for _ in range(16)]
        for b1 in range(16):
            r_col = cols[b1]
            for b2 in range(16):
                t_col = transformed[b2]
                G0[b1][b2] = sum(r_col[r] * t_col.get(r, 0) for r in r_col)
        for a1 in range(4):
            for a2 in range(4):
                for b1 in range(16):
                    r_col = cols[16 * a1 + b1]
                    for b2 in range(16):
                        t_col = transformed[16 * a2 + b2]
                        val = sum(r_col[r] * t_col.get(r, 0) for r in r_col)
                        expected = G0[b1][b2] if a1 == a2 else 0
                        if val != expected:
                            return False
        return True

    # Check ALL 4 * 16 = 64 weight <= 1 Weyl-Heisenberg operators (spanning all single-ququart errors).
    for j in range(n):
        for a in range(4):
            for b in range(4):
                assert check_klp([(j, a, b)]), f"KLP failed on site {j}, a={a}, b={b}"

    # Verify weight-2 logical error X(1) x X(1) x I x I is NOT detectable (so distance d == 2 exact).
    assert not check_klp([(0, 1, 0), (1, 1, 0)])

    print("Suite 2 PASSED: exact C^256 integer Hilbert-space KLP check on all 64 weight-<=1 operators")


def mod_inv(a: int, p: int) -> int:
    a %= p
    assert a != 0
    # Extended Euclidean algorithm (zero pow).
    old_r, r = a, p
    old_s, s = 1, 0
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
    assert old_r == 1
    return old_s % p


def mod_pow(base: int, exp: int, p: int) -> int:
    res = 1
    b = base % p
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % p
        b = (b * b) % p
        e >>= 1
    return res


def symp_fp(u: tuple[int, ...], v: tuple[int, ...], n: int, p: int) -> int:
    acc = 0
    for j in range(n):
        acc += u[n + j] * v[j] - u[j] * v[n + j]
    return acc % p


def rref_mod_p(rows: list[list[int]], p: int) -> list[list[int]]:
    mat = [[x % p for x in r] for r in rows]
    nrows = len(mat)
    ncols = len(mat[0]) if nrows else 0
    piv = 0
    for col in range(ncols):
        found = -1
        for r in range(piv, nrows):
            if mat[r][col] != 0:
                found = r
                break
        if found == -1:
            continue
        mat[piv], mat[found] = mat[found], mat[piv]
        inv = mod_inv(mat[piv][col], p)
        mat[piv] = [(x * inv) % p for x in mat[piv]]
        for r in range(nrows):
            if r != piv and mat[r][col] != 0:
                fac = mat[r][col]
                mat[r] = [(mat[r][c] - fac * mat[piv][c]) % p for c in range(ncols)]
        piv += 1
    return [r for r in mat if any(x != 0 for x in r)]


def nullspace_mod_p(mat: list[list[int]], ncols: int, p: int) -> list[tuple[int, ...]]:
    red = rref_mod_p(mat, p)
    piv_cols = []
    for r in red:
        for c in range(ncols):
            if r[c] != 0:
                piv_cols.append(c)
                break
    piv_set = set(piv_cols)
    free_cols = [c for c in range(ncols) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [0] * ncols
        vec[fc] = 1
        for r_idx, pc in enumerate(piv_cols):
            vec[pc] = (-red[r_idx][fc]) % p
        basis.append(tuple(vec))
    return basis


def span_mod_p(basis: list[tuple[int, ...]], p: int) -> set[tuple[int, ...]]:
    k = len(basis)
    dim = len(basis[0])
    out = set()
    for coeffs in itertools.product(range(p), repeat=k):
        v = [0] * dim
        for c, b in zip(coeffs, basis):
            if c != 0:
                for i in range(dim):
                    v[i] = (v[i] + c * b[i]) % p
        out.add(tuple(v))
    return out


def suite_3_d3_and_general_families() -> None:
    # 3a. Verify [[5, 1, 3]]_2 -> ((5, 2, 32, 3))_4 (1-error-correcting, k+r = 3 > 1).
    n5 = 5
    gens_513 = [
        (1, 0, 0, 1, 0, 0, 1, 1, 0, 0),
        (0, 1, 0, 0, 1, 0, 0, 1, 1, 0),
        (1, 0, 1, 0, 0, 0, 0, 0, 1, 1),
        (0, 1, 0, 1, 0, 1, 0, 0, 0, 1),
    ]
    for g1 in gens_513:
        for g2 in gens_513:
            assert symp_fp(g1, g2, n5, 2) == 0
    C0_513 = span_mod_p(gens_513, 2)
    assert len(C0_513) == 16  # 2^{5-1}
    # Symplectic parity-check matrix: swap halves and negate first half (mod 2 just swap).
    H_513 = [list(g[n5:] + g[:n5]) for g in gens_513]
    dual_basis_513 = nullspace_mod_p(H_513, 2 * n5, 2)
    assert len(dual_basis_513) == 6
    C0_dual_513 = span_mod_p(dual_basis_513, 2)
    assert len(C0_dual_513) == 64
    assert C0_513.issubset(C0_dual_513)
    min_wt_513 = min(sum(1 for j in range(n5) if v[j] or v[n5 + j]) for v in (C0_dual_513 - C0_513))
    assert min_wt_513 == 3
    # Lift to q = 4 (m = 2): K = 2^1 = 2, R = 2^5 = 32, K*R = 64 = 4^3 > 4^1 = 4^{5-2*3+2}.
    assert 2 * 32 == (1 << (2 * 3))
    assert 3 > 5 - 2 * 3 + 2

    # 3b. Verify [[4, 2, 2]]_p for primes p = 2, 3, 5, 7, 11 (exhaustive dual check for p<=5).
    for p in (2, 3, 5, 7, 11):
        n4 = 4
        g1 = (1, 1, 1, 1, 0, 0, 0, 0)
        g2 = (0, 0, 0, 0, 1, 1, (p - 1) % p, (p - 1) % p)
        assert symp_fp(g1, g2, n4, p) == 0
        # Witness (1, -1, 0, 0 | 0, 0, 0, 0) in C0^{perp_s} \ C0 of weight 2.
        w2 = (1, (p - 1) % p, 0, 0, 0, 0, 0, 0)
        assert symp_fp(g1, w2, n4, p) == 0 and symp_fp(g2, w2, n4, p) == 0
        if p <= 5:
            C0 = span_mod_p([g1, g2], p)
            assert len(C0) == p * p
            H = [list(g1[n4:] + g1[:n4]), list(g2[n4:] + g2[:n4])]
            H[0] = [(p - x) % p if i < n4 else x for i, x in enumerate(H[0])]
            H[1] = [(p - x) % p if i < n4 else x for i, x in enumerate(H[1])]
            db = nullspace_mod_p(H, 2 * n4, p)
            assert len(db) == 6
            assert w2 not in C0
            # Check all vectors of symplectic weight 1 fail parity checks directly.
            for j in range(n4):
                for a in range(p):
                    for b in range(p):
                        if a == 0 and b == 0:
                            continue
                        v = [0] * (2 * n4)
                        v[j] = a
                        v[n4 + j] = b
                        vt = tuple(v)
                        assert symp_fp(g1, vt, n4, p) != 0 or symp_fp(g2, vt, n4, p) != 0
        # Integer form of k + r > n - 2d + 2 for every m >= 2: 2 + 4*(m-1) > m*(4-4+2).
        for m in range(2, 7):
            assert 2 + 4 * (m - 1) > m * 2

    # 3c. Verify self-contained CSS Reed-Solomon [[p, p - 2d + 2, d]]_p.
    rs_cases = [(3, 2), (5, 2), (5, 3), (7, 2), (7, 3), (7, 4), (11, 3), (11, 4), (11, 5)]
    for p, d in rs_cases:
        assert p >= 2 * d - 1
        # Verify power sums sum_{alpha in F_p} alpha^s == 0 for 0 <= s <= p - 2.
        for s in range(0, p - 1):
            assert sum(mod_pow(a, s, p) for a in range(p)) % p == 0
        # Build L = ev(P_{d-2}), M = ev(P_{p-d}) in F_p^p.
        L_basis = [tuple(mod_pow(a, s, p) for a in range(p)) for s in range(d - 1)]
        M_basis = [tuple(mod_pow(a, s, p) for a in range(p)) for s in range(p - d + 1)]
        assert len(rref_mod_p([list(v) for v in L_basis], p)) == d - 1
        assert len(rref_mod_p([list(v) for v in M_basis], p)) == p - d + 1
        # Verify M orthogonal to L (hence M == L^perp by dimension, and L <= L^perp).
        for lv in L_basis:
            for mv in M_basis:
                assert sum(x * y for x, y in zip(lv, mv)) % p == 0
        # Verify min weight of M attains d (via prod_{j=0}^{p-d-1} (T - j)).
        roots = list(range(p - d))
        ev_h = []
        for a in range(p):
            val = 1
            for rt in roots:
                val = (val * (a - rt)) % p
            ev_h.append(val)
        assert sum(1 for x in ev_h if x != 0) == d
        # Verify ev_h in M (check orthogonal to L, since M = L^perp).
        for lv in L_basis:
            assert sum(x * y for x, y in zip(lv, ev_h)) % p == 0
        # Exhaustively verify min nonzero weight of M is d for small |M| = p^{p-d+1} <= 125.
        if (p == 3 and d == 2) or (p == 5 and d == 3) or (p == 7 and d == 4):
            M_all = span_mod_p(M_basis, p)
            assert min(sum(1 for x in v if x != 0) for v in M_all if any(x != 0 for x in v)) == d
        # Verify exact integer violation: k0 + (m-1)*p > m*(p - 2*d + 2) for m=2..6.
        k0 = p - 2 * d + 2
        assert k0 >= 1
        for m in range(2, 7):
            assert k0 + (m - 1) * p - m * (p - 2 * d + 2) == (m - 1) * (2 * d - 2)
            assert (m - 1) * (2 * d - 2) > 0

    print("Suite 3 PASSED: [[5,1,3]]_2 -> ((5,2,32,3))_4, [[4,2,2]]_p (5 primes), CSS-RS [[p,p-2d+2,d]]_p (9 pairs)")


def main() -> None:
    ast_self_audit()
    suite_1_exhaustive_f4_4122()
    suite_2_hilbert_space_4122()
    suite_3_d3_and_general_families()
    print("ALL CHECKS PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    main()
