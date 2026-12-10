"""Exact rational verifier for targets/cmr-1304.5010-mz-vs-irrep-bias.

Verifies all key theorems, exact identities, and benchmark constructions for
relating representation-theoretic epsilon-bias (Chen-Moore-Russell, APPROX/RANDOM
2013, LNCS 8096, pp. 436-451, arXiv:1304.5010v4) and Meka-Zuckerman epsilon-bias
(Meka-Zuckerman, APPROX/RANDOM 2009, LNCS 5687, pp. 658-672) over G^n.

Arithmetic discipline:
- Pure Python stdlib exact int / fractions.Fraction only.
- Zero float, zero complex, zero ast.Div (/), zero ast.Pow (**), zero pow(),
  zero math, zero random, zero third-party packages.
- Operator norms squared ||M||_{op, P}^2 == lam are certified in exact rational
  arithmetic via complete-diagonal-pivoting LDL^T positive-semidefiniteness of
  Q(lam) = lam * P - M^T P M (exact upper bound) plus an explicit rational
  nonzero vector v in ker(Q(lam)) with v^T P v > 0 (exact lower bound).
"""

from fractions import Fraction
from itertools import permutations, product


def frac(num, den=1):
    return Fraction(num, den)


def int_pow(base, exp):
    assert isinstance(base, int) and isinstance(exp, int) and exp >= 0
    res = 1
    for _ in range(exp):
        res *= base
    return res


def mat_mul_int(A, B):
    m = len(A)
    k = len(B)
    n = len(B[0])
    out = [[0 for _ in range(n)] for _ in range(m)]
    for i in range(m):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a == 0:
                continue
            Bt = B[t]
            for j in range(n):
                b = Bt[j]
                if b != 0:
                    oi[j] += a * b
    return out


def mat_mul_frac(A, B):
    m = len(A)
    k = len(B)
    n = len(B[0])
    out = [[frac(0) for _ in range(n)] for _ in range(m)]
    for i in range(m):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a == 0:
                continue
            Bt = B[t]
            for j in range(n):
                b = Bt[j]
                if b != 0:
                    oi[j] += a * b
    return out


def mat_transpose(A):
    m = len(A)
    n = len(A[0])
    return [[A[i][j] for i in range(m)] for j in range(n)]


def mat_vec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def mat_kron_int(A, B):
    ma, na = len(A), len(A[0])
    mb, nb = len(B), len(B[0])
    out = [[0 for _ in range(na * nb)] for _ in range(ma * mb)]
    for ia in range(ma):
        for ja in range(na):
            a = A[ia][ja]
            if a == 0:
                continue
            for ib in range(mb):
                row = out[ia * mb + ib]
                Bib = B[ib]
                base = ja * nb
                for jb in range(nb):
                    b = Bib[jb]
                    if b != 0:
                        row[base + jb] = a * b
    return out


def mat_to_frac(A, den=1):
    return [[frac(x, den) for x in row] for row in A]


def is_symmetric_psd(M):
    """Exact decision procedure for M >= 0 over Q via complete diagonal pivoting LDL^T."""
    n = len(M)
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if A[i][j] != A[j][i]:
                return False
    for k in range(n):
        best_p = k
        best_val = A[k][k]
        for i in range(k, n):
            if A[i][i] < 0:
                return False
            if A[i][i] > best_val:
                best_val = A[i][i]
                best_p = i
        if best_val == 0:
            for i in range(k, n):
                for j in range(k, n):
                    if A[i][j] != 0:
                        return False
            return True
        if best_p != k:
            A[k], A[best_p] = A[best_p], A[k]
            for i in range(n):
                A[i][k], A[i][best_p] = A[i][best_p], A[i][k]
        piv = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            if aik == 0:
                continue
            factor = Fraction(aik, piv)
            Ai = A[i]
            Ak = A[k]
            for j in range(k + 1, n):
                akj = Ak[j]
                if akj != 0:
                    Ai[j] -= factor * akj
    return True


def is_symmetric_pd(M):
    """Exact check that M is symmetric positive definite over Q."""
    n = len(M)
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if A[i][j] != A[j][i]:
                return False
    for k in range(n):
        piv = A[k][k]
        if piv <= 0:
            return False
        for i in range(k + 1, n):
            aik = A[i][k]
            if aik == 0:
                continue
            factor = Fraction(aik, piv)
            Ai = A[i]
            Ak = A[k]
            for j in range(k + 1, n):
                akj = Ak[j]
                if akj != 0:
                    Ai[j] -= factor * akj
    return True


def find_kernel_vector(M):
    """Find a nonzero rational vector v with M v = 0, or None if nonsingular."""
    n = len(M)
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    pivot_cols = []
    row = 0
    for col in range(n):
        piv = None
        for r in range(row, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        A[row], A[piv] = A[piv], A[row]
        pv = A[row][col]
        A[row] = [Fraction(x, pv) for x in A[row]]
        for r in range(n):
            if r != row and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[row][c] for c in range(n)]
        pivot_cols.append(col)
        row += 1
    if len(pivot_cols) == n:
        return None
    piv_set = set(pivot_cols)
    free_col = next(c for c in range(n) if c not in piv_set)
    v = [frac(0) for _ in range(n)]
    v[free_col] = frac(1)
    for r, pc in enumerate(pivot_cols):
        v[pc] = -A[r][free_col]
    return v


def op_norm_sq_le(M_int, tot, P_int, lam):
    """Exact check that ||(1/tot) M_int||_{op, P}^2 <= lam.

    Equivalently: lam * tot^2 * P - M_int^T P M_int >= 0.
    Computes M_int^T P M_int in pure int before converting to Fraction!
    """
    n = len(P_int)
    PM = mat_mul_int(P_int, M_int)
    MT_P_M = mat_mul_int(mat_transpose(M_int), PM)
    scale = lam * (tot * tot)
    Q = [[scale * P_int[i][j] - frac(MT_P_M[i][j]) for j in range(n)] for i in range(n)]
    return is_symmetric_psd(Q), Q


def verify_rep_int(G, mul, rep, P_int):
    """Verify integer matrix representation preserves symmetric PD integer Gram P."""
    assert is_symmetric_pd(mat_to_frac(P_int))
    for g in G:
        Rg = rep[g]
        assert mat_mul_int(mat_mul_int(mat_transpose(Rg), P_int), Rg) == P_int
    for g in G:
        for h in G:
            assert rep[mul(g, h)] == mat_mul_int(rep[g], rep[h])


def verify_mz_bias(G, e, mul, weights, n, any_order=False):
    """Compute exact Fraction beta_MZ for integer-weighted multiset on G^n."""
    tot = sum(weights.values())
    assert tot > 0
    assert all(w >= 0 for w in weights.values())
    inv_G = frac(1, len(G))
    orders = list(permutations(range(n))) if any_order else [tuple(range(n))]
    max_err = frac(0)
    for perm in orders:
        for bits in product([0, 1], repeat=n):
            if not any(bits):
                continue
            counts = {g: 0 for g in G}
            for tup, w in weights.items():
                if w == 0:
                    continue
                p = e
                for pos in perm:
                    if bits[pos]:
                        p = mul(p, tup[pos])
                counts[p] += w
            for g in G:
                err = abs(frac(counts[g], tot) - inv_G)
                if err > max_err:
                    max_err = err
    return max_err


def expect_tensor_int(weights, reps_tuple):
    """Compute pure-integer unnormalized sum sum_{tup} w[tup] * (rho_1(g_1) x ... x rho_n(g_n))."""
    n = len(reps_tuple)
    if n == 2:
        r1, r2 = reps_tuple
        first_tup = next(iter(weights))
        d1 = len(r1[first_tup[0]])
        d2 = len(r2[first_tup[1]])
        # Group by g1 to factor sum_{g1} r1(g1) x (sum_{g2} w(g1, g2) r2(g2))
        by_g1 = {}
        for (g1, g2), w in weights.items():
            if w == 0:
                continue
            if g1 not in by_g1:
                by_g1[g1] = [[0 for _ in range(d2)] for _ in range(d2)]
            B = by_g1[g1]
            R2g = r2[g2]
            for i in range(d2):
                Bi = B[i]
                R2i = R2g[i]
                for j in range(d2):
                    val = R2i[j]
                    if val != 0:
                        Bi[j] += w * val
        out = [[0 for _ in range(d1 * d2)] for _ in range(d1 * d2)]
        for g1, B in by_g1.items():
            R1g = r1[g1]
            for ia in range(d1):
                for ja in range(d1):
                    a = R1g[ia][ja]
                    if a == 0:
                        continue
                    for ib in range(d2):
                        row = out[ia * d2 + ib]
                        Bib = B[ib]
                        base = ja * d2
                        for jb in range(d2):
                            b = Bib[jb]
                            if b != 0:
                                row[base + jb] += a * b
        return out

    # General n (e.g., n = 3): pure integer accumulation
    first_tup = next(iter(weights))
    d = 1
    for k in range(n):
        d *= len(reps_tuple[k][first_tup[k]])
    out = [[0 for _ in range(d)] for _ in range(d)]
    for tup, w in weights.items():
        if w == 0:
            continue
        mat = reps_tuple[0][tup[0]]
        for k in range(1, n):
            mat = mat_kron_int(mat, reps_tuple[k][tup[k]])
        for i in range(d):
            oi = out[i]
            mi = mat[i]
            for j in range(d):
                val = mi[j]
                if val != 0:
                    oi[j] += w * val
    return out


def verify_beta_rep_sq_exact(reps_dict, grams_dict, weights, n, expected_sq):
    """Verify exact beta_rep(weights)^2 == expected_sq across all nontrivial blocks."""
    tot = sum(weights.values())
    names = list(reps_dict.keys())
    hit_witness = False
    for rnames in product(names, repeat=n):
        if all(rn == "1" for rn in rnames):
            continue
        M_int = expect_tensor_int(weights, tuple(reps_dict[rn] for rn in rnames))
        P_int = grams_dict[rnames[0]]
        for k in range(1, n):
            P_int = mat_kron_int(P_int, grams_dict[rnames[k]])
        ok, Q = op_norm_sq_le(M_int, tot, P_int, expected_sq)
        assert ok, f"Upper bound {expected_sq} failed on block {rnames}"
        if not hit_witness:
            v = find_kernel_vector(Q)
            if v is not None:
                P_frac = mat_to_frac(P_int)
                M_frac = mat_to_frac(M_int, tot)
                Mv = mat_vec(M_frac, v)
                denom = dot(v, mat_vec(P_frac, v))
                numer = dot(Mv, mat_vec(P_frac, Mv))
                if denom > 0 and numer == expected_sq * denom:
                    hit_witness = True
    assert hit_witness, f"No witness achieved exact norm^2 = {expected_sq}"


def prod_tuple(e, mul, tup):
    r = e
    for x in tup:
        r = mul(r, x)
    return r


def commutator_and_transversal(G, e, mul):
    inv = {g: next(h for h in G if mul(g, h) == e) for g in G}
    gens = set(mul(mul(g, h), mul(inv[g], inv[h])) for g in G for h in G)
    N = set([e])
    while True:
        nxt = set(N)
        for a in N:
            for b in gens:
                nxt.add(mul(a, b))
        if len(nxt) == len(N):
            break
        N = nxt
    R = []
    cov = set()
    for g in G:
        if g not in cov:
            R.append(g)
            for x in N:
                cov.add(mul(g, x))
    return N, R


def check_r2_bound(G, mul):
    """Verify the nonabelian square-root multiplicity bound r_2(x) <= 3|G|/4."""
    r2 = {g: 0 for g in G}
    for g in G:
        r2[mul(g, g)] += 1
    rmax = max(r2.values())
    assert 4 * rmax <= 3 * len(G)
    return r2, rmax


# =========================================================================
# Exact Integer Representations for Groups Z_2, Z_3, Z_2^2, Z_4, S_3, D_4, Q_8, A_4, A_5
# =========================================================================

def build_Z4():
    G = [0, 1, 2, 3]
    e = 0
    mul = lambda a, b: (a + b) % 4
    inv = lambda a: (-a) % 4
    # Irreps: 1, (-1)^x, and 2D real rotation (i^x (+) (-i)^x) with Gram I_2
    R90 = [[0, -1], [1, 0]]
    I2 = [[1, 0], [0, 1]]
    pows = [I2]
    for _ in range(3):
        pows.append(mat_mul_int(pows[-1], R90))
    reps = {
        "1": {g: [[1]] for g in G},
        "sgn": {g: [[1 if g % 2 == 0 else -1]] for g in G},
        "chi_pair": {g: pows[g] for g in G},
    }
    grams = {"1": [[1]], "sgn": [[1]], "chi_pair": I2}
    for name in reps:
        verify_rep_int(G, mul, reps[name], grams[name])
    return G, e, mul, inv, reps, grams


def build_V4():
    G = [(0, 0), (1, 0), (0, 1), (1, 1)]
    e = (0, 0)
    mul = lambda a, b: ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2)
    inv = lambda a: a
    reps = {
        "1": {g: [[1]] for g in G},
        "c1": {g: [[1 if g[0] == 0 else -1]] for g in G},
        "c2": {g: [[1 if g[1] == 0 else -1]] for g in G},
        "c3": {g: [[1 if (g[0] + g[1]) % 2 == 0 else -1]] for g in G},
    }
    grams = {k: [[1]] for k in reps}
    for name in reps:
        verify_rep_int(G, mul, reps[name], grams[name])
    return G, e, mul, inv, reps, grams


def build_S3():
    G = list(permutations([0, 1, 2]))
    e = (0, 1, 2)
    mul = lambda g, h: tuple(g[h[i]] for i in range(3))
    inv = lambda g: tuple(g.index(i) for i in range(3))

    def sgn_int(g):
        s = sum(1 for i in range(3) for j in range(i + 1, 3) if g[i] > g[j])
        return 1 if s % 2 == 0 else -1

    def tau_mat(g):
        def coords(i, j):
            v = [0, 0, 0]
            v[i] += 1
            v[j] -= 1
            return [v[0], -v[2]]
        col0 = coords(g[0], g[1])
        col1 = coords(g[1], g[2])
        return [[col0[0], col1[0]], [col0[1], col1[1]]]

    reps = {
        "1": {g: [[1]] for g in G},
        "sgn": {g: [[sgn_int(g)]] for g in G},
        "tau": {g: tau_mat(g) for g in G},
    }
    grams = {"1": [[1]], "sgn": [[1]], "tau": [[2, -1], [-1, 2]]}
    for name in reps:
        verify_rep_int(G, mul, reps[name], grams[name])
    return G, e, mul, inv, reps, grams, [1, 1, 2]


def build_D4():
    G = [(a, b) for a in range(4) for b in range(2)]
    e = (0, 0)
    mul = lambda x, y: ((x[0] + (1 if x[1] == 0 else -1) * y[0]) % 4, (x[1] + y[1]) % 2)
    inv = lambda x: next(h for h in G if mul(x, h) == e)
    R = [[0, -1], [1, 0]]
    S = [[1, 0], [0, -1]]
    I2 = [[1, 0], [0, 1]]

    def mpow(M, k):
        res = I2
        for _ in range(k):
            res = mat_mul_int(res, M)
        return res

    reps = {
        "1": {g: [[1]] for g in G},
        "c1": {(a, b): [[1 if a % 2 == 0 else -1]] for a, b in G},
        "c2": {(a, b): [[1 if b % 2 == 0 else -1]] for a, b in G},
        "c3": {(a, b): [[1 if (a + b) % 2 == 0 else -1]] for a, b in G},
        "rho2": {(a, b): mat_mul_int(mpow(R, a), mpow(S, b)) for a, b in G},
    }
    grams = {k: ([[1]] if k != "rho2" else I2) for k in reps}
    for name in reps:
        verify_rep_int(G, mul, reps[name], grams[name])
    return G, e, mul, inv, reps, grams, [1, 1, 1, 1, 2]


def build_Q8():
    table = {
        ('1', '1'): (1, '1'), ('1', 'i'): (1, 'i'), ('1', 'j'): (1, 'j'), ('1', 'k'): (1, 'k'),
        ('i', '1'): (1, 'i'), ('i', 'i'): (-1, '1'), ('i', 'j'): (1, 'k'), ('i', 'k'): (-1, 'j'),
        ('j', '1'): (1, 'j'), ('j', 'i'): (-1, 'k'), ('j', 'j'): (-1, '1'), ('j', 'k'): (1, 'i'),
        ('k', '1'): (1, 'k'), ('k', 'i'): (1, 'j'), ('k', 'j'): (-1, 'i'), ('k', 'k'): (-1, '1'),
    }
    axes = ['1', 'i', 'j', 'k']
    G = [(s, a) for s in (1, -1) for a in axes]
    e = (1, '1')

    def mul(x, y):
        s, a = table[(x[1], y[1])]
        return (x[0] * y[0] * s, a)

    inv = lambda x: next(h for h in G if mul(x, h) == e)

    def quat_mat(g):
        M = [[0 for _ in range(4)] for _ in range(4)]
        for j, aj in enumerate(axes):
            s, ai = mul(g, (1, aj))
            M[axes.index(ai)][j] = s
        return M

    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    reps = {
        "1": {g: [[1]] for g in G},
        "ci": {g: [[1 if g[1] in ('1', 'i') else -1]] for g in G},
        "cj": {g: [[1 if g[1] in ('1', 'j') else -1]] for g in G},
        "ck": {g: [[1 if g[1] in ('1', 'k') else -1]] for g in G},
        "rho2x2": {g: quat_mat(g) for g in G},
    }
    grams = {k: ([[1]] if k != "rho2x2" else I4) for k in reps}
    for name in reps:
        verify_rep_int(G, mul, reps[name], grams[name])
    # Verify rho2x2 == rho2 (+) rho2 via sum |chi|^2 == 4 * |G|
    assert sum(int_pow(sum(reps["rho2x2"][g][i][i] for i in range(4)), 2) for g in G) == 4 * len(G)
    return G, e, mul, inv, reps, grams, [1, 1, 1, 1, 2]


def build_A4():
    def is_even(p):
        return sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0
    G = [p for p in permutations(range(4)) if is_even(p)]
    e = (0, 1, 2, 3)
    mul = lambda g, h: tuple(g[h[i]] for i in range(4))
    inv = lambda g: tuple(g.index(i) for i in range(4))
    V4 = set(g for g in G if mul(g, g) == e)
    c3 = (1, 2, 0, 3)
    cos1 = set(mul(c3, v) for v in V4)

    def q_idx(g):
        if g in V4:
            return 0
        if g in cos1:
            return 1
        return 2

    C0 = [[1, 0], [0, 1]]
    C1 = [[0, -1], [1, -1]]
    C2 = mat_mul_int(C1, C1)
    C_mats = [C0, C1, C2]

    def rho3_mat(g):
        def coords(i, j):
            v = [0, 0, 0, 0]
            v[i] += 1
            v[j] -= 1
            return [v[0], v[1], v[2]]
        cols = [coords(g[k], g[3]) for k in range(3)]
        return [[cols[j][i] for j in range(3)] for i in range(3)]

    P3 = [[2 if i == j else 1 for j in range(3)] for i in range(3)]
    reps = {
        "1": {g: [[1]] for g in G},
        "omega_pair": {g: C_mats[q_idx(g)] for g in G},
        "rho3": {g: rho3_mat(g) for g in G},
    }
    grams = {"1": [[1]], "omega_pair": [[2, -1], [-1, 2]], "rho3": P3}
    for name in reps:
        verify_rep_int(G, mul, reps[name], grams[name])
    return G, e, mul, inv, reps, grams, [1, 1, 1, 3]


def build_A5():
    def is_even(p):
        return sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j]) % 2 == 0
    G = [p for p in permutations(range(5)) if is_even(p)]
    e = (0, 1, 2, 3, 4)
    mul = lambda g, h: tuple(g[h[i]] for i in range(5))
    inv = lambda g: tuple(g.index(i) for i in range(5))

    def rho4_mat(g):
        def coords(i, j):
            v = [0, 0, 0, 0, 0]
            v[i] += 1
            v[j] -= 1
            return [v[0], v[1], v[2], v[3]]
        cols = [coords(g[k], g[4]) for k in range(4)]
        return [[cols[j][i] for j in range(4)] for i in range(4)]

    P4 = [[2 if i == j else 1 for j in range(4)] for i in range(4)]

    c5 = (1, 2, 3, 4, 0)
    t2 = (0, 4, 3, 2, 1)
    C5 = [e]
    for _ in range(4):
        C5.append(mul(C5[-1], c5))
    C5_set = frozenset(C5)
    D5_set = frozenset(list(C5) + [mul(x, t2) for x in C5])
    assert len(D5_set) == 10

    d5_cosets = []
    c5_pairs = []
    for g in G:
        dcos = frozenset(mul(g, h) for h in D5_set)
        if dcos not in d5_cosets:
            d5_cosets.append(dcos)
            c_pos = frozenset(mul(g, h) for h in C5_set)
            c_neg = frozenset(mul(g, mul(h, t2)) for h in C5_set)
            assert (c_pos | c_neg) == dcos and len(c_pos) == 5 and len(c_neg) == 5
            c5_pairs.append((c_pos, c_neg))
    assert len(d5_cosets) == 6
    d5_idx = {c: i for i, c in enumerate(d5_cosets)}

    def rho5_mat(g):
        perm6 = [d5_idx[frozenset(mul(g, h) for h in dcos)] for dcos in d5_cosets]
        def coords(i, j):
            v = [0, 0, 0, 0, 0, 0]
            v[i] += 1
            v[j] -= 1
            return [v[k] for k in range(5)]
        cols = [coords(perm6[k], perm6[5]) for k in range(5)]
        return [[cols[j][i] for j in range(5)] for i in range(5)]

    P5 = [[2 if i == j else 1 for j in range(5)] for i in range(5)]

    c5_lookup = {}
    for i, (cp, cn) in enumerate(c5_pairs):
        c5_lookup[cp] = (i, 1)
        c5_lookup[cn] = (i, -1)

    def rho6_mat(g):
        M = [[0 for _ in range(6)] for _ in range(6)]
        for j, (cp, _) in enumerate(c5_pairs):
            img = frozenset(mul(g, h) for h in cp)
            i, sgn = c5_lookup[img]
            M[i][j] = sgn
        return M

    I6 = [[1 if i == j else 0 for j in range(6)] for i in range(6)]
    reps = {
        "1": {g: [[1]] for g in G},
        "rho6": {g: rho6_mat(g) for g in G},
        "rho4": {g: rho4_mat(g) for g in G},
        "rho5": {g: rho5_mat(g) for g in G},
    }
    grams = {"1": [[1]], "rho6": I6, "rho4": P4, "rho5": P5}
    for name in reps:
        verify_rep_int(G, mul, reps[name], grams[name])
    # Exact character inner products confirming complete irrep decomposition:
    # rho6 = rho3a (+) rho3b (norm^2 = 2), rho4 (norm^2 = 1), rho5 (norm^2 = 1), all pairwise orthogonal!
    tr_map = {k: {g: sum(reps[k][g][i][i] for i in range(len(reps[k][e]))) for g in G} for k in reps}
    for k1 in reps:
        for k2 in reps:
            ip = sum(tr_map[k1][g] * tr_map[k2][g] for g in G)
            if k1 != k2:
                assert ip == 0
            else:
                assert ip == (120 if k1 == "rho6" else 60)
    return G, e, mul, inv, reps, grams, [1, 3, 3, 4, 5], D5_set, C5


def lift_subgroup_subset(G, mul, inv, H_set, S_H):
    """Construction 2A: lift duplicate-free MZ=0 subset S_H subset H^2 to G^2."""
    T_L = []
    cov = set()
    for g in G:
        if g not in cov:
            T_L.append(g)
            for h in H_set:
                cov.add(mul(g, h))
    T_R = [inv(x) for x in T_L]
    S = {}
    for x in T_L:
        for y in T_R:
            for (h1, h2) in S_H:
                pair = (mul(x, h1), mul(h2, y))
                assert pair not in S, "Duplicate element in lifted subset!"
                S[pair] = 1
    assert len(S) == len(T_L) * len(T_R) * len(S_H)
    return S


def build_Z2():
    G = [0, 1]
    e = 0
    mul = lambda a, b: (a + b) % 2
    inv = lambda a: a
    reps = {"1": {0: [[1]], 1: [[1]]}, "chi": {0: [[1]], 1: [[-1]]}}
    grams = {"1": [[1]], "chi": [[1]]}
    for name in reps:
        verify_rep_int(G, mul, reps[name], grams[name])
    return G, e, mul, inv, reps, grams


def build_Z3():
    G = [0, 1, 2]
    e = 0
    mul = lambda a, b: (a + b) % 3
    inv = lambda a: (-a) % 3
    C0 = [[1, 0], [0, 1]]
    C1 = [[0, -1], [1, -1]]
    C2 = mat_mul_int(C1, C1)
    reps = {"1": {g: [[1]] for g in G}, "chi_pair": {0: C0, 1: C1, 2: C2}}
    grams = {"1": [[1]], "chi_pair": [[2, -1], [-1, 2]]}
    for name in reps:
        verify_rep_int(G, mul, reps[name], grams[name])
    return G, e, mul, inv, reps, grams


def test_suite_1_base_groups():
    print("[Suite 1] Boundary cases (Z_2, n=1) & minimal base subgroups (Z_3, Z_2^2, Z_4)")
    # Z_2 exact equivalence beta_rep == 2 * beta_MZ (n = 2 and n = 3)
    G2, e2, mul2, _, reps2, grams2 = build_Z2()
    w_z2_n2 = {(0, 0): 3, (0, 1): 1, (1, 0): 1, (1, 1): 1}
    bmz2 = verify_mz_bias(G2, e2, mul2, w_z2_n2, 2)
    verify_beta_rep_sq_exact(reps2, grams2, w_z2_n2, 2, (2 * bmz2) * (2 * bmz2))
    w_z2_n3 = {(0, 0, 0): 4, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1, (1, 1, 1): 1}
    bmz3 = verify_mz_bias(G2, e2, mul2, w_z2_n3, 3)
    verify_beta_rep_sq_exact(reps2, grams2, w_z2_n3, 3, (2 * bmz3) * (2 * bmz3))
    print(f"  Z_2 exact equivalence: n=2 (beta_MZ={bmz2}, beta_rep=2*beta_MZ), n=3 (beta_MZ={bmz3}, beta_rep=2*beta_MZ) [OK]")

    # n = 1 equivalence on S_3: (6/5)*beta_MZ <= beta_rep <= 6*beta_MZ
    Gs, es, muls, _, repss, gramss, _ = build_S3()
    w_n1 = {(g,): (3 if g == es else 1) for g in Gs}
    bmz_n1 = verify_mz_bias(Gs, es, muls, w_n1, 1)
    assert bmz_n1 == frac(5, 24)
    verify_beta_rep_sq_exact(repss, gramss, w_n1, 1, frac(1, 16))
    assert frac(6, 5) * bmz_n1 == frac(1, 4) and frac(1, 4) <= 6 * bmz_n1
    print("  S_3 n=1 equivalence: beta_MZ = 5/24, beta_rep = 1/4 = (6/5)*beta_MZ <= 6*beta_MZ [OK]")

    # Z_3 base subset S_{Z3} = {(0,0), (1,1), (2,2)} of size 3
    G, e, mul, inv, reps, grams = build_Z3()
    S_z3 = {(0, 0): 1, (1, 1): 1, (2, 2): 1}
    assert len(S_z3) == 3
    assert verify_mz_bias(G, e, mul, S_z3, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, S_z3, 2, frac(1))
    print("  Z_3 base subset (|S|=3): beta_MZ = 0, beta_rep^2 = 1 [OK]")

    # Z_2^2 (Klein four-group) base subset S_{V4} of size 4
    G, e, mul, inv, reps, grams = build_V4()
    S_v4 = {((0, 0), (0, 0)): 1, ((1, 0), (0, 1)): 1, ((0, 1), (1, 1)): 1, ((1, 1), (1, 0)): 1}
    assert len(S_v4) == 4
    assert verify_mz_bias(G, e, mul, S_v4, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, S_v4, 2, frac(1))
    print("  V_4 base subset (|S|=4): beta_MZ = 0, beta_rep^2 = 1 [OK]")

    # Z_4 base subset S_{Z4} of size 8
    G, e, mul, inv, reps, grams = build_Z4()
    S_z4 = {(0, 0): 1, (2, 2): 1, (1, 1): 1, (3, 3): 1, (0, 1): 1, (2, 3): 1, (1, 2): 1, (3, 0): 1}
    assert len(S_z4) == 8
    assert verify_mz_bias(G, e, mul, S_z4, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, S_z4, 2, frac(1, 2))
    print("  Z_4 base subset (|S|=8): beta_MZ = 0, beta_rep^2 = 1/2 [OK]")


def test_suite_2_S3():
    print("[Suite 2] Nonabelian group S_3 (n=2, 3): Dir 1 (S_R, S_n^*) & Dir 2 (2A, 2B, S x W)")
    G, e, mul, inv, reps, grams, dims = build_S3()
    check_r2_bound(G, mul)
    N, R = commutator_and_transversal(G, e, mul)
    assert len(N) == 3 and len(R) == 2
    R_set = set(R)

    for n, exp_rep_sq in [(2, frac(1, 4)), (3, frac(1, 16))]:
        # Dir 1: Genuine subset S_R
        S_R = {t: 1 for t in product(G, repeat=n) if prod_tuple(e, mul, t) in R_set}
        assert len(S_R) == int_pow(len(G), n) // len(N)
        bmz = verify_mz_bias(G, e, mul, S_R, n)
        assert bmz == frac(len(N) - 1, len(G))
        verify_beta_rep_sq_exact(reps, grams, S_R, n, exp_rep_sq)
        print(f"  S_3 n={n} S_R (|S|={len(S_R)}): beta_MZ = {bmz}, beta_rep^2 = {exp_rep_sq} [OK]")

        # Dir 1: Exact-ratio extremizer S_n^*
        F_n = {}
        for g in G:
            tr_sgn = reps["sgn"][g][0][0]
            tr_tau = reps["tau"][g][0][0] + reps["tau"][g][1][1]
            F_n[g] = tr_sgn + int_pow(2, n) * tr_tau
        M_n = -min(F_n.values())
        S_star = {t: M_n + F_n[prod_tuple(e, mul, t)] for t in product(G, repeat=n)}
        bmz_s = verify_mz_bias(G, e, mul, S_star, n)
        verify_beta_rep_sq_exact(reps, grams, S_star, n, frac(1, M_n * M_n))
        expected_ratio = frac(sum(int_pow(d, n + 1) for d in dims[1:]), len(G))
        assert bmz_s * M_n == expected_ratio
        print(f"  S_3 n={n} S_n^* (M_n={M_n}): beta_MZ = {bmz_s}, beta_rep = 1/{M_n}, ratio = {expected_ratio} [OK]")

    # Dir 2A: Minimal subgroup lifting from H = A_3 = Z_3 (S_H = {(h, h)})
    S_H_a3 = [(h, h) for h in N]
    S_lift_a3 = lift_subgroup_subset(G, mul, inv, N, S_H_a3)
    assert len(S_lift_a3) == 12
    assert verify_mz_bias(G, e, mul, S_lift_a3, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, S_lift_a3, 2, frac(1, 4))
    print("  S_3 n=2 Dir 2A lift from A_3 (|S|=12): beta_MZ = 0, beta_rep^2 = 1/4 [OK]")

    # Dir 2 extension to n=3: S_lift_a3 x S_3
    S_lift_n3 = {(g1, g2, g3): 1 for (g1, g2) in S_lift_a3 for g3 in G}
    assert len(S_lift_n3) == 72
    assert verify_mz_bias(G, e, mul, S_lift_n3, 3) == 0
    verify_beta_rep_sq_exact(reps, grams, S_lift_n3, 3, frac(1, 4))
    print("  S_3 n=3 Dir 2A extension (|S|=72): beta_MZ = 0, beta_rep^2 = 1/4 [OK]")

    # Dir 2 Corollary 3.3: Cartesian product T = S_lift_a3 x W on S_3^3
    W_small = [g for g in G if g != e]
    T_prod = {(g1, g2, g3): 1 for (g1, g2) in S_lift_a3 for g3 in W_small}
    assert len(T_prod) == 60
    assert verify_mz_bias(G, e, mul, T_prod, 3) == frac(1, 6)
    verify_beta_rep_sq_exact(reps, grams, T_prod, 3, frac(1, 4))
    print("  S_3 n=3 Dir 2 product T = S x W (|T|=60): beta_MZ(T) = beta_MZ(W) = 1/6, beta_rep^2 = 1/4 [OK]")

    # Dir 2B: Any-order spectral construction on S_3^2 (f1 = sgn, f2 zero-sum on A_3 cosets)
    a = (1, 0, 2)
    b = (1, 2, 0)
    def gpow(x, k):
        r = e
        for _ in range(k % 6):
            r = mul(r, x)
        return r
    f1 = {g: reps["sgn"][g][0][0] for g in G}
    f2 = {}
    for x in (0, 1):
        for y in (0, 1, 2):
            f2[mul(gpow(b, y), gpow(a, x))] = 0 if y == 0 else (1 if y == 1 else -1)
    mu_2b = {(g1, g2): 1 + f1[g1] * f2[g2] for g1 in G for g2 in G}
    assert verify_mz_bias(G, e, mul, mu_2b, 2, any_order=True) == 0
    verify_beta_rep_sq_exact(reps, grams, mu_2b, 2, frac(1, 3))
    print("  S_3 n=2 Dir 2B any-order spectral: any-order beta_MZ = 0, beta_rep^2 = 1/3 [OK]")


def test_suite_3_D4_Q8_A4():
    print("[Suite 3] Nonabelian groups D_4, Q_8, A_4 (n=2): Dir 1 & Dir 2 (2A + quotient subgroups)")
    # --- D_4 ---
    G, e, mul, inv, reps, grams, dims = build_D4()
    check_r2_bound(G, mul)
    N, R = commutator_and_transversal(G, e, mul)
    R_set = set(R)
    S_R = {t: 1 for t in product(G, repeat=2) if prod_tuple(e, mul, t) in R_set}
    assert verify_mz_bias(G, e, mul, S_R, 2) == frac(1, 8)
    verify_beta_rep_sq_exact(reps, grams, S_R, 2, frac(1, 8))
    F_2 = {g: sum(int_pow(len(reps[k][e]), 2) * sum(reps[k][g][i][i] for i in range(len(reps[k][e]))) for k in reps if k != "1") for g in G}
    M_2 = -min(F_2.values())
    S_star = {t: M_2 + F_2[prod_tuple(e, mul, t)] for t in product(G, repeat=2)}
    assert verify_mz_bias(G, e, mul, S_star, 2) * M_2 == frac(11, 8)
    verify_beta_rep_sq_exact(reps, grams, S_star, 2, frac(1, M_2 * M_2))
    H_d4 = {((a1, b1), (a2, b2)): 1 for (a1, b1) in G for (a2, b2) in G if (a2 % 2 == b1 and b2 == (a1 + b1) % 2)}
    assert len(H_d4) == 16 and verify_mz_bias(G, e, mul, H_d4, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, H_d4, 2, frac(1))
    H_v4_in_d4 = [(0, 0), (2, 0), (0, 1), (2, 1)]
    S_H_v4 = [((0, 0), (0, 0)), ((2, 0), (0, 1)), ((0, 1), (2, 1)), ((2, 1), (2, 0))]
    S_lift_d4 = lift_subgroup_subset(G, mul, inv, set(H_v4_in_d4), S_H_v4)
    assert len(S_lift_d4) == 16 and verify_mz_bias(G, e, mul, S_lift_d4, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, S_lift_d4, 2, frac(1, 2))
    print("  D_4 n=2: S_R (beta_MZ=1/8, beta_rep^2=1/8), S_2^* (ratio=11/8), H_d4 (beta_rep=1), 2A lift (beta_rep^2=1/2) [OK]")

    # --- Q_8 ---
    G, e, mul, inv, reps, grams, dims = build_Q8()
    check_r2_bound(G, mul)
    N, R = commutator_and_transversal(G, e, mul)
    R_set = set(R)
    S_R = {t: 1 for t in product(G, repeat=2) if prod_tuple(e, mul, t) in R_set}
    assert verify_mz_bias(G, e, mul, S_R, 2) == frac(1, 8)
    verify_beta_rep_sq_exact(reps, grams, S_R, 2, frac(1, 16))
    F_2 = {}
    for g in G:
        tr1 = reps["ci"][g][0][0] + reps["cj"][g][0][0] + reps["ck"][g][0][0]
        tr2 = sum(reps["rho2x2"][g][i][i] for i in range(4)) // 2
        F_2[g] = tr1 + 4 * tr2
    M_2 = -min(F_2.values())
    S_star = {t: M_2 + F_2[prod_tuple(e, mul, t)] for t in product(G, repeat=2)}
    assert verify_mz_bias(G, e, mul, S_star, 2) * M_2 == frac(11, 8)
    verify_beta_rep_sq_exact(reps, grams, S_star, 2, frac(1, M_2 * M_2))
    phi_q8 = {'1': '1', 'i': 'j', 'j': 'k', 'k': 'i'}
    H_q8 = {(g1, g2): 1 for g1 in G for g2 in G if g2[1] == phi_q8[g1[1]]}
    assert len(H_q8) == 16 and verify_mz_bias(G, e, mul, H_q8, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, H_q8, 2, frac(1))
    H_z4 = [(1, '1'), (1, 'i'), (-1, '1'), (-1, 'i')]
    z4_pairs = [(0, 0), (2, 2), (1, 1), (3, 3), (0, 1), (2, 3), (1, 2), (3, 0)]
    S_H_q8 = [(H_z4[u], H_z4[v]) for (u, v) in z4_pairs]
    S_lift_q8 = lift_subgroup_subset(G, mul, inv, set(H_z4), S_H_q8)
    assert len(S_lift_q8) == 32 and verify_mz_bias(G, e, mul, S_lift_q8, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, S_lift_q8, 2, frac(1, 8))
    print("  Q_8 n=2: S_R (beta_MZ=1/8, beta_rep^2=1/16), S_2^* (ratio=11/8), H_q8 (beta_rep=1), 2A lift from Z_4 (beta_rep^2=1/8) [OK]")

    # --- A_4 ---
    G, e, mul, inv, reps, grams, dims = build_A4()
    check_r2_bound(G, mul)
    N, R = commutator_and_transversal(G, e, mul)
    R_set = set(R)
    S_R = {t: 1 for t in product(G, repeat=2) if prod_tuple(e, mul, t) in R_set}
    assert verify_mz_bias(G, e, mul, S_R, 2) == frac(1, 4)
    verify_beta_rep_sq_exact(reps, grams, S_R, 2, frac(1, 9))
    F_2 = {g: (reps["omega_pair"][g][0][0] + reps["omega_pair"][g][1][1]) + 9 * sum(reps["rho3"][g][i][i] for i in range(3)) for g in G}
    M_2 = -min(F_2.values())
    S_star = {t: M_2 + F_2[prod_tuple(e, mul, t)] for t in product(G, repeat=2)}
    assert verify_mz_bias(G, e, mul, S_star, 2) * M_2 == frac(29, 12)
    verify_beta_rep_sq_exact(reps, grams, S_star, 2, frac(1, M_2 * M_2))
    H_a4 = {(g1, g2): 1 for g1 in G for g2 in G if mul(inv(g1), g2) in N}
    assert len(H_a4) == 48 and verify_mz_bias(G, e, mul, H_a4, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, H_a4, 2, frac(1))
    print("  A_4 n=2: S_R (beta_MZ=1/4, beta_rep^2=1/9), S_2^* (ratio=29/12), H_a4 (beta_rep=1) [OK]")


def test_suite_4_A5_simple():
    print("[Suite 4] Nonabelian simple group A_5 (n=2): ALL 24 nontrivial irreps verified exactly!")
    G, e, mul, inv, reps, grams, dims, D5_set, C5 = build_A5()
    check_r2_bound(G, mul)

    # Dir 1: S_1 = {(g, g^-1)} (perfect group => R = {e}, |S_1| = 60)
    S_1 = {(g, inv(g)): 1 for g in G}
    assert verify_mz_bias(G, e, mul, S_1, 2) == frac(59, 60)
    verify_beta_rep_sq_exact(reps, grams, S_1, 2, frac(1, 9))
    print("  A_5 n=2 Dir 1 subset S_1 (|S|=60): beta_MZ = 59/60, beta_rep^2 = 1/9 [OK]")

    # Dir 1: Exact-ratio extremizer S_2^* on A_5
    F_2 = {}
    for g in G:
        tr6 = sum(reps["rho6"][g][i][i] for i in range(6))
        tr4 = sum(reps["rho4"][g][i][i] for i in range(4))
        tr5 = sum(reps["rho5"][g][i][i] for i in range(5))
        F_2[g] = 9 * tr6 + 16 * tr4 + 25 * tr5
    M_2 = -min(F_2.values())
    S_star = {t: M_2 + F_2[prod_tuple(e, mul, t)] for t in product(G, repeat=2)}
    bmz_s = verify_mz_bias(G, e, mul, S_star, 2)
    verify_beta_rep_sq_exact(reps, grams, S_star, 2, frac(1, M_2 * M_2))
    assert bmz_s * M_2 == frac(81, 20)
    print(f"  A_5 n=2 Dir 1 S_2^* (M_2={M_2}): beta_MZ = {bmz_s}, beta_rep = 1/{M_2}, ratio = 81/20 [OK]")

    # Dir 2A: Genuine 720-element subset lifted from D_5 -> A_5
    t2 = (0, 4, 3, 2, 1)
    S_D5 = []
    for x1 in (0, 1):
        for x2 in (0, 1):
            for y1 in range(5):
                y2 = y1 if x1 == 0 else (-y1) % 5
                g1 = mul(C5[y1], t2 if x1 else e)
                g2 = mul(C5[y2], t2 if x2 else e)
                S_D5.append((g1, g2))
    S_a5_d2 = lift_subgroup_subset(G, mul, inv, D5_set, S_D5)
    assert len(S_a5_d2) == 720
    assert verify_mz_bias(G, e, mul, S_a5_d2, 2) == 0
    verify_beta_rep_sq_exact(reps, grams, S_a5_d2, 2, frac(1, 16))
    print("  A_5 n=2 Dir 2 subset (D_5 -> A_5, |S|=720): beta_MZ = 0, beta_rep^2 = 1/16 [OK]")

    # Dir 2A (minimal subgroup C_5 ~= Z_5 -> A_5, |S|=720, density 1/5)
    S_C5 = [(h, h) for h in C5]
    S_a5_c5 = lift_subgroup_subset(G, mul, inv, set(C5), S_C5)
    assert len(S_a5_c5) == 720
    assert verify_mz_bias(G, e, mul, S_a5_c5, 2) == 0
    lb_c5_sq = frac(4, 59 * 59)
    tot_c5 = 720
    beat_lb = False
    for rnames in product(reps.keys(), repeat=2):
        if rnames == ("1", "1"):
            continue
        M_int = expect_tensor_int(S_a5_c5, (reps[rnames[0]], reps[rnames[1]]))
        P_int = mat_kron_int(grams[rnames[0]], grams[rnames[1]])
        ok, _ = op_norm_sq_le(M_int, tot_c5, P_int, lb_c5_sq)
        if not ok:
            beat_lb = True
            break
    assert beat_lb
    print("  A_5 n=2 Dir 2A minimal subgroup lift (C_5 -> A_5, |S|=720): beta_MZ = 0, beta_rep > 2/59 [OK]")

    # Dir 2B: Any-order spectral construction on A_5 using rho4 and rho5
    chi4 = {g: sum(reps["rho4"][g][i][i] for i in range(4)) for g in G}
    chi5 = {g: sum(reps["rho5"][g][i][i] for i in range(5)) for g in G}
    mu_a5_2b = {(g1, g2): 20 + chi4[g1] * chi5[g2] for g1 in G for g2 in G}
    assert verify_mz_bias(G, e, mul, mu_a5_2b, 2, any_order=True) == 0
    verify_beta_rep_sq_exact(reps, grams, mu_a5_2b, 2, frac(1, 160000))
    print("  A_5 n=2 Dir 2B any-order spectral: any-order beta_MZ = 0, beta_rep^2 = 1/160000 [OK]")

    # Dir 2C: Reduced square-diagonal partial-transversal multiset w_D on A_5:
    # w_D(g1, g2) = 3 - 1_A(g1) - 1_A(g2) - 1_B(g1 g2) + |G| * 1_D(g1, g2)
    sq_map = {}
    for g in G:
        s = mul(g, g)
        if s not in sq_map:
            sq_map[s] = g
    assert len(sq_map) == 45
    D_set = set((g, g) for g in sq_map.values())
    A_set = set(sq_map.values())
    B_set = set(sq_map.keys())
    w_2c = {}
    for g1 in G:
        a1 = 1 if g1 in A_set else 0
        for g2 in G:
            a2 = 1 if g2 in A_set else 0
            b12 = 1 if mul(g1, g2) in B_set else 0
            d12 = 1 if (g1, g2) in D_set else 0
            w_2c[(g1, g2)] = 3 - a1 - a2 - b12 + 60 * d12
    assert verify_mz_bias(G, e, mul, w_2c, 2) == 0
    tot_2c = sum(w_2c.values())
    assert tot_2c == 5400
    diag_excess = frac(sum(w_2c[(g, g)] for g in G), tot_2c) - frac(1, 60)
    assert diag_excess == frac(22, 45)
    lb_sq = frac(88 * 88, 177 * 177)
    beat_2c = False
    for rn in ("rho6", "rho4", "rho5"):
        M_int = expect_tensor_int(w_2c, (reps[rn], reps[rn]))
        P_int = mat_kron_int(grams[rn], grams[rn])
        ok, _ = op_norm_sq_le(M_int, tot_2c, P_int, lb_sq)
        if not ok:
            beat_2c = True
            break
    assert beat_2c
    print("  A_5 n=2 Dir 2C square-diagonal w_D (|w_D|=5400): beta_MZ = 0, Pr[g1=g2]-1/60 = 22/45, beta_rep > 88/177 [OK]")


def main():
    test_suite_1_base_groups()
    test_suite_2_S3()
    test_suite_3_D4_Q8_A4()
    test_suite_4_A5_simple()
    print("\nALL 4 EXACT VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
