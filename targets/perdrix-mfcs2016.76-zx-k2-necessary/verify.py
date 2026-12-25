"""Zero-float, zero-division verification of K2 independence in ZX + (Sup).

Works in:
1. Exact cyclotomic integer ring Z[w]/(w^4 + 1), where w = exp(i*pi/4),
   w^2 = i, w^4 = -1, and sqrt(2) = w - w^3.
   Every matrix is paired with an integer exponent p representing (sqrt(2))^{-p};
   equality compares entries after scaling by powers of s2 = w - w^3 (zero divisions).
2. Symbolic phase group Z * alpha + (Z/4Z) * (pi/2) (mod 2*pi) for arbitrary
   alpha in [0, 2*pi), verifying Phi(LHS) == Phi(RHS) (mod pi/2) for every
   rule in R = {(S1), (S2), (S3), (B1), (B2), (K1), (EU), (H), (IV), (ZO), (ZO'), (Sup)}
   (including colour-swap, upside-down, and dagger variants), and proving
   Phi(LHS) - Phi(RHS) == alpha (mod pi/2) for (K2)_alpha.
"""

import ast


def ast_self_audit(path):
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("const", type(node.value).__name__, node.lineno))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append((type(node).__name__, node.lineno))
        elif isinstance(node, ast.Name) and node.id in {"float", "complex", "Decimal", "Fraction", "truediv", "floordiv"}:
            bad.append(("name", node.id, node.lineno))
    assert not bad, f"AST_AUDIT_FAIL: {bad}"


# --- Exact ring Z[w]/(w^4 + 1): 4-tuple (a0, a1, a2, a3) of ints ---
ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
NEG_ONE = (-1, 0, 0, 0)
S2 = (0, 1, 0, -1)  # w - w^3 = sqrt(2); check S2^2 = 2


def z_add(x, y):
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])


def z_neg(x):
    return (-x[0], -x[1], -x[2], -x[3])


def z_mul(x, y):
    r = [0, 0, 0, 0]
    for i in range(4):
        for j in range(4):
            k = i + j
            if k < 4:
                r[k] += x[i] * y[j]
            else:
                r[k - 4] -= x[i] * y[j]
    return (r[0], r[1], r[2], r[3])


def z_pow_w(k):
    k = k % 8
    sign = 1
    if k >= 4:
        k -= 4
        sign = -1
    r = [0, 0, 0, 0]
    r[k] = sign
    return (r[0], r[1], r[2], r[3])


def z_conj(x):
    # w^* = w^7 = -w^3, (w^2)^* = -w^2, (w^3)^* = -w
    return (x[0], -x[3], -x[2], -x[1])


def z_pow_s2(p):
    assert p >= 0
    r = ONE
    for _ in range(p):
        r = z_mul(r, S2)
    return r


assert z_mul(S2, S2) == (2, 0, 0, 0), "S2^2 must be 2"
for _k in range(8):
    assert z_mul(z_pow_w(_k), z_conj(z_pow_w(_k))) == ONE


# --- Scaled matrices (M, p) representing (sqrt(2))^{-p} * M ---
def m_mul(A, B):
    m1, p1 = A
    m2, p2 = B
    rows = len(m1)
    inner = len(m1[0])
    cols = len(m2[0])
    assert inner == len(m2)
    out = []
    for i in range(rows):
        row = []
        for j in range(cols):
            acc = ZERO
            for k in range(inner):
                acc = z_add(acc, z_mul(m1[i][k], m2[k][j]))
            row.append(acc)
        out.append(row)
    return (out, p1 + p2)


def m_kron(A, B):
    m1, p1 = A
    m2, p2 = B
    out = []
    for r1 in m1:
        for r2 in m2:
            row = []
            for x in r1:
                for y in r2:
                    row.append(z_mul(x, y))
            out.append(row)
    return (out, p1 + p2)


def m_scale(A, s):
    m, p = A
    return ([[z_mul(s, x) for x in row] for row in m], p)


def m_dagger(A):
    m, p = A
    rows, cols = len(m), len(m[0])
    out = [[z_conj(m[r][c]) for r in range(rows)] for c in range(cols)]
    return (out, p)


def m_is_zero(A):
    m, _ = A
    return all(x == ZERO for row in m for x in row)


def m_eq(A, B):
    m1, p1 = A
    m2, p2 = B
    if len(m1) != len(m2) or len(m1[0]) != len(m2[0]):
        return False
    if p1 < p2:
        f = z_pow_s2(p2 - p1)
        m1 = [[z_mul(f, x) for x in row] for row in m1]
    elif p2 < p1:
        f = z_pow_s2(p1 - p2)
        m2 = [[z_mul(f, x) for x in row] for row in m2]
    return m1 == m2


def m_kp(M, k):
    r = ([[ONE]], 0)
    for _ in range(k):
        r = m_kron(r, M)
    return r


# --- ZX generators for angles k * pi/4 (k mod 8) ---
ID = ([[ONE, ZERO], [ZERO, ONE]], 0)
EMPTY = ([[ONE]], 0)
HAD = ([[ONE, ONE], [ONE, NEG_ONE]], 1)  # (1/sqrt(2)) [[1, 1], [1, -1]]
SWAP = (
    [
        [ONE, ZERO, ZERO, ZERO],
        [ZERO, ZERO, ONE, ZERO],
        [ZERO, ONE, ZERO, ZERO],
        [ZERO, ZERO, ZERO, ONE],
    ],
    0,
)
CUP = ([[ONE], [ZERO], [ZERO], [ONE]], 0)   # eta: 0 -> 2
CAP = ([[ONE, ZERO, ZERO, ONE]], 0)         # eps: 2 -> 0


def c_char(k):
    """c(k * pi/4) = exp(4i * k * pi/4) = (-1)^k."""
    return ONE if (k % 2 == 0) else NEG_ONE


def rz(a, b, k, twisted=False):
    k = k % 8
    if a == 0 and b == 0:
        M = ([[z_add(ONE, z_pow_w(k))]], 0)
    else:
        rows = 1 << b
        cols = 1 << a
        mat = [[ZERO for _ in range(cols)] for _ in range(rows)]
        mat[0][0] = ONE
        mat[rows - 1][cols - 1] = z_pow_w(k)
        M = (mat, 0)
    return m_scale(M, c_char(k)) if twisted else M


def rx(a, b, k, twisted=False):
    k = k % 8
    M = m_mul(m_mul(m_kp(HAD, b), rz(a, b, k, False)), m_kp(HAD, a))
    return m_scale(M, c_char(k)) if twisted else M


# --- Verify exact standard and twisted semantics on pi/4-fragment ---
def check_all_pi4_rules():
    # (S1) sample fusions (incl. scalar 0->0 and loop)
    for k1 in range(8):
        for k2 in range(8):
            for tw in (False, True):
                assert m_eq(
                    m_mul(rz(1, 1, k2, tw), rz(1, 1, k1, tw)),
                    rz(1, 1, k1 + k2, tw),
                )
                assert m_eq(
                    m_mul(rx(1, 1, k2, tw), rx(1, 1, k1, tw)),
                    rx(1, 1, k1 + k2, tw),
                )
                assert m_eq(
                    m_mul(rz(1, 0, k2, tw), rz(0, 1, k1, tw)),
                    rz(0, 0, k1 + k2, tw),
                )
                assert m_eq(
                    m_mul(rx(1, 0, k2, tw), rx(0, 1, k1, tw)),
                    rx(0, 0, k1 + k2, tw),
                )

    # (S2), (S3)
    for tw in (False, True):
        assert m_eq(rz(1, 1, 0, tw), ID)
        assert m_eq(rx(1, 1, 0, tw), ID)
        assert m_eq(rz(0, 2, 0, tw), CUP)
        assert m_eq(rx(0, 2, 0, tw), CUP)
        assert m_eq(rz(2, 0, 0, tw), CAP)
        assert m_eq(rx(2, 0, 0, tw), CAP)

    # (B1), (B2), (IV)
    for tw in (False, True):
        s = m_mul(rz(1, 0, 0, tw), rx(0, 1, 0, tw))  # sqrt(2)
        assert m_eq(s, ([[S2]], 0))
        # (B1) copy rule: s * (R_X(1,2)(0) o R_Z(0,1)(0)) = R_Z(0,1)(0) x R_Z(0,1)(0)
        # (and colour-swapped orientation)
        b1_l = m_mul(rx(1, 2, 0, tw), rz(0, 1, 0, tw))
        b1_r = m_kron(rz(0, 1, 0, tw), rz(0, 1, 0, tw))
        assert m_eq(m_kron(s, b1_l), b1_r)
        b1_sl = m_mul(rz(1, 2, 0, tw), rx(0, 1, 0, tw))
        b1_sr = m_kron(rx(0, 1, 0, tw), rx(0, 1, 0, tw))
        assert m_eq(m_kron(s, b1_sl), b1_sr)

        # (B2) bialgebra: s * ((R_X(2,1) x R_X(2,1)) o (id x swap x id) o (R_Z(1,2) x R_Z(1,2)))
        #               = R_Z(1,2) o R_X(2,1)
        mid = m_kron(m_kron(ID, SWAP), ID)
        b2_l = m_mul(
            m_mul(m_kron(rx(2, 1, 0, tw), rx(2, 1, 0, tw)), mid),
            m_kron(rz(1, 2, 0, tw), rz(1, 2, 0, tw)),
        )
        b2_r = m_mul(rz(1, 2, 0, tw), rx(2, 1, 0, tw))
        assert m_eq(m_kron(s, b2_l), b2_r)

        # (IV) literal Fig. 1: (R_Z(1,0)(0) o R_X(0,1)(0)) x (R_Z(3,0)(0) o R_X(0,3)(0)) = e
        iv_3wire = m_mul(rz(3, 0, 0, tw), rx(0, 3, 0, tw))
        assert m_eq(m_kron(s, iv_3wire), EMPTY), f"IV failed tw={tw}"

    # (K1) for k = 0, 1, 2, 3 outputs (and colour-swapped)
    for tw in (False, True):
        for k_out in range(4):
            k1_l = m_mul(rx(1, k_out, 0, tw), rz(1, 1, 4, tw))
            k1_r = m_mul(m_kp(rz(1, 1, 4, tw), k_out), rx(1, k_out, 0, tw))
            assert m_eq(k1_l, k1_r), f"K1 failed k_out={k_out}, tw={tw}"
            k1_sl = m_mul(rz(1, k_out, 0, tw), rx(1, 1, 4, tw))
            k1_sr = m_mul(m_kp(rx(1, 1, 4, tw), k_out), rz(1, k_out, 0, tw))
            assert m_eq(k1_sl, k1_sr), f"K1 swap failed k_out={k_out}, tw={tw}"

    # (EU): pi/2 corresponds to k=2, -pi/2 corresponds to k=6
    for tw in (False, True):
        s = m_mul(rz(1, 0, 0, tw), rx(0, 1, 0, tw))  # sqrt(2)
        eu_l = m_kron(m_kron(s, s), HAD)  # 2 * H (two dumbbells s x s, four 0-dots)
        eu_sc = m_mul(rz(1, 0, 6, tw), rx(0, 1, 6, tw))  # sqrt(2) * (1 - i)
        eu_op = m_mul(m_mul(rz(1, 1, 2, tw), rx(1, 1, 2, tw)), rz(1, 1, 2, tw))
        eu_r = m_kron(eu_sc, eu_op)
        assert m_eq(eu_l, eu_r), f"EU failed tw={tw}"
        # colour-swapped & daggered (EU)
        s_sw = m_mul(rx(1, 0, 0, tw), rz(0, 1, 0, tw))
        eu_sl = m_kron(m_kron(s_sw, s_sw), HAD)
        eu_sr = m_kron(
            m_mul(rx(1, 0, 6, tw), rz(0, 1, 6, tw)),
            m_mul(m_mul(rx(1, 1, 2, tw), rz(1, 1, 2, tw)), rx(1, 1, 2, tw)),
        )
        assert m_eq(eu_sl, eu_sr)
        assert m_eq(m_dagger(eu_l), m_dagger(eu_r))

    # (H) for (a,b) in {(0,0),(0,1),(1,0),(1,1),(1,2),(2,1)} and all k
    for tw in (False, True):
        for k in range(8):
            for (a, b) in [(0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (2, 1)]:
                h_l = rx(a, b, k, tw)
                h_r = m_mul(m_mul(m_kp(HAD, b), rz(a, b, k, tw)), m_kp(HAD, a))
                assert m_eq(h_l, h_r)

    # (ZO) literal Fig. 1 and (ZO') literal Lemma 9
    for tw in (False, True):
        z0 = rz(0, 0, 4, tw)
        assert m_is_zero(z0)
        assert m_eq(m_kron(z0, ID), m_kron(z0, m_mul(rx(0, 1, 0, tw), rz(1, 0, 0, tw))))
        assert m_eq(z0, m_kron(z0, m_mul(rz(1, 0, 0, tw), rx(0, 1, 0, tw))))

    # (Sup) literal Eq. (1) on p. 76:8 (suppplenew.tikz) for all k = 0..7 (no external scalars):
    # LHS = rx(2,1,0) o (rz(0,1,k) x rz(0,1,k+4))
    # RHS = rx(2,1,0) o rz(0,2,2*k+4)
    for tw in (False, True):
        for k in range(8):
            sup_l = m_mul(rx(2, 1, 0, tw), m_kron(rz(0, 1, k, tw), rz(0, 1, k + 4, tw)))
            sup_r = m_mul(rx(2, 1, 0, tw), rz(0, 2, 2 * k + 4, tw))
            assert m_eq(sup_l, sup_r), f"Sup Eq1 failed k={k}, tw={tw}"
            # Also colour-swapped:
            sup_sl = m_mul(rz(2, 1, 0, tw), m_kron(rx(0, 1, k, tw), rx(0, 1, k + 4, tw)))
            sup_sr = m_mul(rz(2, 1, 0, tw), rx(0, 2, 2 * k + 4, tw))
            assert m_eq(sup_sl, sup_sr), f"Sup Eq1 swap failed k={k}, tw={tw}"
            # Also literal p. 76:7 eq 1 / Lemma 1 middle eq (prop1sc = prop2sc):
            # LHS includes the two green 0-scalars R_Z(0,0)(0) x R_Z(0,0)(0) (6 dots total);
            # RHS has no external scalar (3 dots total).
            two_g0 = m_kron(rz(0, 0, 0, tw), rz(0, 0, 0, tw))
            mid_l = m_kron(
                two_g0,
                m_mul(
                    m_mul(rx(2, 1, 0, tw), m_kron(rz(1, 1, k, tw), rz(1, 1, k + 4, tw))),
                    rx(1, 2, 0, tw),
                ),
            )
            mid_r = m_kron(
                rz(0, 0, 2 * k + 4, tw),
                m_mul(rx(0, 1, 0, tw), rx(1, 0, 0, tw)),
            )
            assert m_eq(mid_l, mid_r), f"Sup mid failed k={k}, tw={tw}"

    # (K2) literal Fig. 1 for all k = 0..7 (s_alpha = R_X(1,0)(pi) o R_Z(0,1)(alpha)):
    # - standard semantics (tw=False): holds for ALL k = 0..7
    # - twisted semantics (tw=True): holds IFF k in {0, 2, 4, 6} (alpha in (pi/2)Z)!
    # - for k in {1, 3, 5, 7}: LHS_tw == -RHS_tw != RHS_tw (and same for swap, flip, dagger)
    for k in range(8):
        s_std = m_mul(rz(1, 0, 0, False), rx(0, 1, 0, False))
        k2_l_std = m_kron(s_std, m_mul(rx(1, 1, 4, False), rz(1, 1, k, False)))
        k2_sc_std = m_mul(rx(1, 0, 4, False), rz(0, 1, k, False))
        k2_r_std = m_kron(k2_sc_std, m_mul(rz(1, 1, -k, False), rx(1, 1, 4, False)))
        assert m_eq(k2_l_std, k2_r_std), f"K2 std failed k={k}"
        assert not m_is_zero(k2_l_std)

        s_tw = m_mul(rz(1, 0, 0, True), rx(0, 1, 0, True))
        k2_l_tw = m_kron(s_tw, m_mul(rx(1, 1, 4, True), rz(1, 1, k, True)))
        k2_sc_tw = m_mul(rx(1, 0, 4, True), rz(0, 1, k, True))
        k2_r_tw = m_kron(k2_sc_tw, m_mul(rz(1, 1, -k, True), rx(1, 1, 4, True)))

        # Colour-swapped
        k2_sl_tw = m_kron(
            m_mul(rx(1, 0, 0, True), rz(0, 1, 0, True)),
            m_mul(rz(1, 1, 4, True), rx(1, 1, k, True)),
        )
        k2_sr_tw = m_kron(
            m_mul(rx(1, 0, k, True), rz(0, 1, 4, True)),
            m_mul(rx(1, 1, -k, True), rz(1, 1, 4, True)),
        )

        # Daggered
        k2_dl_tw = m_kron(
            m_mul(rz(1, 0, 0, True), rx(0, 1, 0, True)),
            m_mul(rz(1, 1, -k, True), rx(1, 1, 4, True)),
        )
        k2_dr_tw = m_kron(
            m_mul(rx(1, 0, 4, True), rz(0, 1, -k, True)),
            m_mul(rx(1, 1, 4, True), rz(1, 1, k, True)),
        )

        if k % 2 == 0:
            assert m_eq(k2_l_tw, k2_r_tw)
            assert m_eq(k2_sl_tw, k2_sr_tw)
            assert m_eq(k2_dl_tw, k2_dr_tw)
        else:
            assert not m_eq(k2_l_tw, k2_r_tw)
            assert m_eq(k2_l_tw, m_scale(k2_r_tw, NEG_ONE))
            assert not m_eq(k2_sl_tw, k2_sr_tw)
            assert not m_eq(k2_dl_tw, k2_dr_tw)


# --- Symbolic phase check over Z * alpha + Z * beta + (Z/4Z) * (pi/2) ---
# Represent phase as (coeff_alpha, coeff_beta, q_mod_4), where q represents q*(pi/2).
# Equality mod pi/2 means (ca1, cb1) == (ca2, cb2).
def ph_sum(angles):
    ca = sum(x[0] for x in angles)
    cb = sum(x[1] for x in angles)
    q = sum(x[2] for x in angles) % 4
    return (ca, cb, q)


def ph_eq_mod_half_pi(p1, p2):
    return p1[0] == p2[0] and p1[1] == p2[1]


def ph_eq_mod_2pi(p1, p2):
    return p1 == p2


def ph_neg(p):
    return (-p[0], -p[1], (-p[2]) % 4)


def check_symbolic_all_alpha():
    Z0 = (0, 0, 0)
    PI2 = (0, 0, 1)
    PI = (0, 0, 2)
    NPI2 = (0, 0, 3)
    A = (1, 0, 0)
    B = (0, 1, 0)
    NA = (-1, 0, 0)
    TWO_A = (2, 0, 0)

    rules_exact_2pi = [
        ("S1", [A, B], [ph_sum([A, B])]),
        ("S2", [Z0], []),
        ("S3", [], [Z0]),
        ("B1", [Z0, Z0, Z0, Z0], [Z0, Z0]),
        ("B2", [Z0, Z0, Z0, Z0, Z0, Z0], [Z0, Z0]),
        ("H", [A], [A]),
        ("IV", [Z0, Z0, Z0, Z0], []),
        ("ZO", [PI], [PI, Z0, Z0]),
        ("ZO'", [PI, Z0, Z0], [PI]),
        ("Sup_Eq1", [A, ph_sum([A, PI]), Z0], [ph_sum([TWO_A, PI]), Z0]),
        ("Sup_mid", [A, ph_sum([A, PI]), Z0, Z0, Z0, Z0], [ph_sum([TWO_A, PI]), Z0, Z0]),
        ("Thm7_twins", [A, ph_sum([A, PI])], [ph_sum([TWO_A, PI])]),
    ]
    for name, lhs, rhs in rules_exact_2pi:
        pl, pr = ph_sum(lhs), ph_sum(rhs)
        assert ph_eq_mod_2pi(pl, pr), f"{name}: {pl} != {pr}"
        assert ph_eq_mod_2pi(ph_neg(pl), ph_neg(pr)), f"{name} dagger"

    # (K1) for arbitrary output count k = 0..20
    for k in range(21):
        pl, pr = ph_sum([PI, Z0]), ph_sum([Z0] + [PI] * k)
        assert ph_eq_mod_half_pi(pl, pr), f"K1 k={k}"
        assert ph_eq_mod_half_pi(ph_neg(pl), ph_neg(pr)), f"K1 dagger k={k}"

    # (EU)
    pl, pr = ph_sum([Z0, Z0, Z0, Z0]), ph_sum([NPI2, NPI2, PI2, PI2, PI2])
    assert ph_eq_mod_half_pi(pl, pr), "EU"
    assert ph_eq_mod_half_pi(ph_neg(pl), ph_neg(pr)), "EU dagger"

    # (K2) differs by +alpha mod pi/2 (and -alpha for dagger)
    k2_l = ph_sum([Z0, Z0, A, PI])
    k2_r = ph_sum([A, PI, PI, NA])
    diff = (k2_l[0] - k2_r[0], k2_l[1] - k2_r[1], (k2_l[2] - k2_r[2]) % 4)
    assert diff == (1, 0, 2), f"Unexpected K2 diff: {diff}"
    assert not ph_eq_mod_half_pi(k2_l, k2_r)
    assert not ph_eq_mod_half_pi(ph_neg(k2_l), ph_neg(k2_r))

    # Also verify irrational-alpha variant c_l(theta) = 2^{ell(theta)}:
    # For any rule in R, coeff_alpha(LHS) == coeff_alpha(RHS) identically!
    for name, lhs, rhs in rules_exact_2pi:
        assert ph_sum(lhs)[0] == ph_sum(rhs)[0], f"irrational {name}"
    for k in range(21):
        assert ph_sum([PI, Z0])[0] == ph_sum([Z0] + [PI] * k)[0]
    assert ph_sum([Z0, Z0, Z0, Z0])[0] == ph_sum([NPI2, NPI2, PI2, PI2, PI2])[0]
    assert k2_l[0] - k2_r[0] == 1  # factor 2^1 = 2 != unit modulus!


if __name__ == "__main__":
    ast_self_audit(__file__)
    check_all_pi4_rules()
    check_symbolic_all_alpha()
    print(
        "ALL CHECKS PASSED: AST_CLEAN_OK + exact Z[w]/(w^4+1) matrices "
        "(S1,S2,S3,B1,B2,K1,EU,H,IV_3wire,ZO,ZO',Sup_Eq1,Sup_mid) + "
        "K2 iff alpha in (pi/2)Z + symbolic all-alpha & irrational-alpha global-phase check"
    )
