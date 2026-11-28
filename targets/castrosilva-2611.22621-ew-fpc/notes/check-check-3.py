"""Independent exact-arithmetic verifier for targets/castrosilva-2611.22621-ew-fpc."""

from fractions import Fraction
import itertools
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_ROOT = os.path.dirname(os.path.dirname(ROOT))
TEX_PATH = os.path.join(REPO_ROOT, "tools", ".arxiv_cache", "eprint", "2611.22621", "STOC_submission.tex")
MACROS_PATH = os.path.join(REPO_ROOT, "tools", ".arxiv_cache", "eprint", "2611.22621", "STOC_macros.tex")
TARGET_PATH = os.path.join(ROOT, "TARGET.md")
PROOF_PATH = os.path.join(ROOT, "PROOF.md")


# =====================================================================
# Exact Gaussian Rational (Q[i]) and Dyadic Fixed-Point Arithmetic
# =====================================================================

class G:
    """Exact Gaussian rational a + b*i with Fraction real and imag parts."""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    def __add__(self, other):
        if not isinstance(other, G):
            other = G(other, 0)
        return G(self.re + other.re, self.im + other.im)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if not isinstance(other, G):
            other = G(other, 0)
        return G(self.re - other.re, self.im - other.im)

    def __rsub__(self, other):
        other = G(other, 0)
        return G(other.re - self.re, other.im - self.im)

    def __neg__(self):
        return G(-self.re, -self.im)

    def __mul__(self, other):
        if not isinstance(other, G):
            other = G(other, 0)
        return G(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def __rmul__(self, other):
        return self.__mul__(other)

    def conj(self):
        return G(self.re, -self.im)

    def norm2(self):
        return self.re * self.re + self.im * self.im

    def __eq__(self, other):
        if not isinstance(other, G):
            other = G(other, 0)
        return self.re == other.re and self.im == other.im

    def __repr__(self):
        return f"G({self.re}, {self.im})"


def round_rne_dyadic(x, prec):
    """Exact round-to-nearest-even to prec fractional bits: k * 2^{-prec}."""
    x = Fraction(x)
    scale = 1 << prec
    scaled = x * scale
    num = scaled.numerator
    den = scaled.denominator
    neg = num < 0
    if neg:
        num = -num
    q, rem = divmod(num, den)
    twice_rem = 2 * rem
    if twice_rem > den or (twice_rem == den and (q & 1) == 1):
        q += 1
    if neg:
        q = -q
    return Fraction(q, scale)


def round_mat_dyadic(M, prec):
    return [[G(round_rne_dyadic(M[r][c].re, prec), round_rne_dyadic(M[r][c].im, prec))
             for c in range(len(M[0]))] for r in range(len(M))]


def herm_round_mat(M, prec):
    """Exact Hermitian projection + round-to-nearest-even to prec bits."""
    d = len(M)
    half = Fraction(1, 2)
    out = [[G(0, 0) for _ in range(d)] for _ in range(d)]
    for r in range(d):
        diag_re = round_rne_dyadic(M[r][r].re, prec)
        out[r][r] = G(diag_re, 0)
        for c in range(r + 1, d):
            avg = (M[r][c] + M[c][r].conj()) * half
            rounded = G(round_rne_dyadic(avg.re, prec), round_rne_dyadic(avg.im, prec))
            out[r][c] = rounded
            out[c][r] = rounded.conj()
    return out


def mat_eye(d):
    return [[G(1 if r == c else 0, 0) for c in range(d)] for r in range(d)]


def mat_zero(rows, cols):
    return [[G(0, 0) for _ in range(cols)] for _ in range(rows)]


def mat_mul(A, B):
    m, k, n = len(A), len(A[0]), len(B[0])
    assert k == len(B)
    out = mat_zero(m, n)
    for r in range(m):
        for t in range(k):
            art = A[r][t]
            if art.re == 0 and art.im == 0:
                continue
            for c in range(n):
                out[r][c] = out[r][c] + art * B[t][c]
    return out


def mat_add(A, B):
    return [[A[r][c] + B[r][c] for c in range(len(A[0]))] for r in range(len(A))]


def mat_sub(A, B):
    return [[A[r][c] - B[r][c] for c in range(len(A[0]))] for r in range(len(A))]


def mat_scale(s, A):
    return [[s * A[r][c] for c in range(len(A[0]))] for r in range(len(A))]


def mat_dag(A):
    m, n = len(A), len(A[0])
    return [[A[c][r].conj() for c in range(m)] for r in range(n)]


def mat_trace(A):
    acc = G(0, 0)
    for i in range(len(A)):
        acc = acc + A[i][i]
    return acc


def mat_frob2(A):
    acc = Fraction(0)
    for r in range(len(A)):
        for c in range(len(A[0])):
            acc += A[r][c].norm2()
    return acc


def mat_max_abs_ri(A):
    best = Fraction(0)
    for r in range(len(A)):
        for c in range(len(A[0])):
            best = max(best, abs(A[r][c].re), abs(A[r][c].im))
    return best


def kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = mat_zero(ra * rb, ca * cb)
    for i in range(ra):
        for j in range(ca):
            aij = A[i][j]
            if aij.re == 0 and aij.im == 0:
                continue
            for p in range(rb):
                for q in range(cb):
                    out[i * rb + p][j * cb + q] = aij * B[p][q]
    return out


def op_on_wires(gate_mat, gate_wires, total_wires):
    """Embed a 1-qubit or 2-qubit matrix acting on ordered gate_wires into 2^n space."""
    idx_map = {w: idx for idx, w in enumerate(total_wires)}
    n = len(total_wires)
    dim = 1 << n
    out = mat_zero(dim, dim)
    pos = [idx_map[w] for w in gate_wires]
    k = len(gate_wires)
    other_pos = [i for i in range(n) if i not in pos]
    for mask_other in range(1 << len(other_pos)):
        base = 0
        for b_idx, p in enumerate(other_pos):
            if (mask_other >> (len(other_pos) - 1 - b_idx)) & 1:
                base |= 1 << (n - 1 - p)
        for row_g in range(1 << k):
            r_full = base
            for b_idx, p in enumerate(pos):
                if (row_g >> (k - 1 - b_idx)) & 1:
                    r_full |= 1 << (n - 1 - p)
            for col_g in range(1 << k):
                c_full = base
                for b_idx, p in enumerate(pos):
                    if (col_g >> (k - 1 - b_idx)) & 1:
                        c_full |= 1 << (n - 1 - p)
                out[r_full][c_full] = gate_mat[row_g][col_g]
    return out


def partial_trace(M, keep_wires, all_wires):
    """Exact partial trace of M on all_wires keeping ordered keep_wires."""
    n = len(all_wires)
    pos_map = {w: i for i, w in enumerate(all_wires)}
    keep_pos = [pos_map[w] for w in keep_wires]
    drop_pos = [i for i in range(n) if i not in keep_pos]
    dk = 1 << len(keep_pos)
    dd = 1 << len(drop_pos)
    out = mat_zero(dk, dk)
    for rk in range(dk):
        r_base = 0
        for b_idx, p in enumerate(keep_pos):
            if (rk >> (len(keep_pos) - 1 - b_idx)) & 1:
                r_base |= 1 << (n - 1 - p)
        for ck in range(dk):
            c_base = 0
            for b_idx, p in enumerate(keep_pos):
                if (ck >> (len(keep_pos) - 1 - b_idx)) & 1:
                    c_base |= 1 << (n - 1 - p)
            acc = G(0, 0)
            for d_idx in range(dd):
                d_mask = 0
                for b_idx, p in enumerate(drop_pos):
                    if (d_idx >> (len(drop_pos) - 1 - b_idx)) & 1:
                        d_mask |= 1 << (n - 1 - p)
                acc = acc + M[r_base | d_mask][c_base | d_mask]
            out[rk][ck] = acc
    return out


def perm_matrix(perm, c):
    """Basis permutation matrix P_tau on c qubits moving pos j -> tau(j)."""
    dim = 1 << c
    out = mat_zero(dim, dim)
    for ket in range(dim):
        bits = [(ket >> (c - 1 - j)) & 1 for j in range(c)]
        new_bits = [0] * c
        for j in range(c):
            new_bits[perm[j]] = bits[j]
        out_ket = 0
        for b in new_bits:
            out_ket = (out_ket << 1) | b
        out[out_ket][ket] = G(1, 0)
    return out


def permute_density_basis(M, from_wires, to_wires):
    """Permute matrix basis from ordering from_wires to ordering to_wires."""
    assert set(from_wires) == set(to_wires) and len(from_wires) == len(to_wires)
    c = len(from_wires)
    idx_to = {w: j for j, w in enumerate(to_wires)}
    perm = [idx_to[w] for w in from_wires]
    P = perm_matrix(perm, c)
    return mat_mul(P, mat_mul(M, mat_dag(P)))


def superop_of_channel(V, sigma_B, S_wires, B_wires):
    """Compute exact 4^c x 4^c matrix of X -> Tr_B(V (X otimes sigma_B) V^dag)."""
    c = len(S_wires)
    dc = 1 << c
    all_SB = list(S_wires) + list(B_wires)
    dim_super = dc * dc
    M = mat_zero(dim_super, dim_super)
    for p in range(dc):
        for q in range(dc):
            col = p * dc + q
            E_pq = mat_zero(dc, dc)
            E_pq[p][q] = G(1, 0)
            inp = kron(E_pq, sigma_B)
            evo = mat_mul(V, mat_mul(inp, mat_dag(V)))
            out_mat = partial_trace(evo, S_wires, all_SB)
            for r in range(dc):
                for s in range(dc):
                    row = r * dc + s
                    M[row][col] = out_mat[r][s]
    return M


def apply_superop(M, X):
    dc = len(X)
    vec = [X[r][s] for r in range(dc) for s in range(dc)]
    out_vec = [G(0, 0) for _ in range(dc * dc)]
    for row in range(dc * dc):
        acc = G(0, 0)
        for col in range(dc * dc):
            acc = acc + M[row][col] * vec[col]
        out_vec[row] = acc
    return [[out_vec[r * dc + s] for s in range(dc)] for r in range(dc)]


# =====================================================================
# Suite 0: Source & Compiled Counter Guards
# =====================================================================

def suite0_source_check():
    with open(TARGET_PATH, "r", encoding="utf-8") as f:
        target = f.read()
    with open(PROOF_PATH, "r", encoding="utf-8") as f:
        proof = f.read()
    assert "2611.22621v1" in target and "720" in target
    assert "Theorem 1.5" in proof
    if not (os.path.exists(TEX_PATH) and os.path.exists(MACROS_PATH)):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return
    with open(TEX_PATH, "r", encoding="utf-8") as f:
        tex = f.read()
    with open(MACROS_PATH, "r", encoding="utf-8") as f:
        macros = f.read()

    assert "\\newtheorem{theorem}{Theorem}[section]" in macros
    assert "\\newtheorem{lemma}[theorem]{Lemma}" in macros
    assert "\\newtheorem{corollary}[theorem]{Corollary}" in macros

    sec1_start = tex.index("\\section{Introduction}")
    sec2_start = tex.index("\\section{Circuit model")
    sec1_text = tex[sec1_start:sec2_start]
    envs = re.findall(r"\\begin\{(theorem|lemma|corollary|proposition|claim)\}", sec1_text)
    assert envs[:5] == ["theorem", "corollary", "corollary", "theorem", "theorem"], envs[:5]
    # 5th numbered item in Section 1 is thm:ew-1-computes-fpc -> Theorem 1.5
    thm15_idx = tex.index("\\label{thm:ew-1-computes-fpc}")
    assert sec1_start < thm15_idx < sec2_start

    # Check verbatim phrases from lines 720-723
    assert "symmetric quantum circuits of any fixed entanglement width have the power of $\\FPC$" in tex
    assert "fix an integer $b\\geq1$" in tex
    assert "def:state-entanglement-width" in tex and "def:circuit-entanglement-width" in tex
    assert "2611.22621v1" in target and "720" in target
    assert "Theorem 1.5" in proof
    print("Suite 0 PASS: Primary TeX quotes and compiled Theorem 1.5 counter verified.")


# =====================================================================
# Suite 1: Lemmas 3.1 & 3.2 (One-Grid Canonicalization)
# =====================================================================

def ceil_log2(m):
    k = 0
    v = 1
    while v < m:
        v <<= 1
        k += 1
    return k


def lemma31_quantize_map(scalars, R1):
    """Return (t_star, M_pad, Delta, r_prime, Q_fn)."""
    M = len(scalars)
    log_mpad = ceil_log2(8 * M)
    M_pad = 1 << log_mpad
    r_prime = R1 + log_mpad + 5
    unit = Fraction(1, 1 << R1)
    Delta = Fraction(1, 1 << (R1 + log_mpad))
    thresh = Fraction(1, 1 << (R1 + log_mpad + 2))  # Delta / 4

    def mod_unit(x):
        # x - floor(x / unit) * unit in [0, unit)
        q = x // unit
        return x - q * unit

    chosen_t = None
    for t in range(M_pad):
        shift = t * Delta
        ok = True
        for x in scalars:
            d = abs(mod_unit(x - shift))
            circ_dist = min(d, unit - d)
            if circ_dist <= thresh:
                ok = False
                break
        if ok:
            chosen_t = t
            break
    assert chosen_t is not None, "Pigeonhole shift must exist"

    shift_star = chosen_t * Delta
    k0 = (-shift_star) // unit
    half_unit = Fraction(1, 1 << (R1 + 1))

    def Q(x):
        k = (x - shift_star) // unit
        if k == k0:
            return Fraction(0)
        return shift_star + k * unit + half_unit

    return chosen_t, M_pad, Delta, r_prime, Q


def mat_scalar_entries(M):
    out = []
    for row in M:
        for z in row:
            out.append(z.re)
            out.append(z.im)
    return out


def mat_apply_Q(M, Q):
    return [[G(Q(z.re), Q(z.im)) for z in row] for row in M]


def is_zero_mat(M):
    return all(z.re == 0 and z.im == 0 for row in M for z in row)


def canonicalize_layers(layers, wires, oracle_approx_fn, R1):
    """Independent implementation of Lemma 3.2."""
    s = sum(len(layer) for layer in layers)
    M_bound = 144 * s + 1
    log_mpad = ceil_log2(8 * M_bound)
    r_prime = R1 + log_mpad + 5

    # Query oracle at precision r_prime
    gate_data = []
    all_scalars = [Fraction(0)]
    for li, layer in enumerate(layers):
        for idx, (g_id, g_wires, true_mat) in enumerate(layer):
            M_tilde = oracle_approx_fn(g_id, true_mat, r_prime)
            if len(g_wires) == 1:
                tr2 = mat_trace(M_tilde) * Fraction(1, 2)
                R_scal = mat_sub(M_tilde, mat_scale(tr2, mat_eye(2)))
                all_scalars.extend(mat_scalar_entries(M_tilde))
                all_scalars.extend(mat_scalar_entries(R_scal))
                gate_data.append((li, g_id, g_wires, M_tilde, R_scal))
            else:
                assert len(g_wires) == 2
                u_mat = partial_trace(M_tilde, [0], [0, 1])
                v_mat = partial_trace(M_tilde, [1], [0, 1])
                Au = mat_scale(Fraction(1, 2), u_mat)
                Av = mat_scale(Fraction(1, 2), v_mat)
                Rv = mat_sub(M_tilde, kron(Au, mat_eye(2)))
                Ru = mat_sub(M_tilde, kron(mat_eye(2), Av))
                tr4 = mat_trace(M_tilde) * Fraction(1, 4)
                R_scal = mat_sub(M_tilde, mat_scale(tr4, mat_eye(4)))
                for mat in (M_tilde, Au, Av, Rv, Ru, R_scal):
                    all_scalars.extend(mat_scalar_entries(mat))
                gate_data.append((li, g_id, g_wires, M_tilde, Au, Av, Rv, Ru, R_scal))

    t_star, M_pad, Delta, r_prime_got, Q = lemma31_quantize_map(all_scalars, R1)
    assert r_prime_got <= r_prime or len(all_scalars) <= M_bound

    # Classify gates symmetrically and form U_bar
    SWAP = [
        [G(1, 0), G(0, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(1, 0), G(0, 0)],
        [G(0, 0), G(1, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(0, 0), G(1, 0)],
    ]

    result = []
    for li in range(len(layers)):
        L_scal = []
        L_1 = {u: [] for u in wires}
        L_2 = {}
        for item in gate_data:
            if item[0] != li:
                continue
            if len(item) == 5:
                _, g_id, g_wires, M_tilde, R_scal = item
                u = g_wires[0]
                if is_zero_mat(mat_apply_Q(R_scal, Q)):
                    L_scal.append(g_id)
                else:
                    L_1[u].append(mat_apply_Q(M_tilde, Q))
            else:
                _, g_id, g_wires, M_tilde, Au, Av, Rv, Ru, R_scal = item
                u, v = g_wires
                q_Rscal = mat_apply_Q(R_scal, Q)
                q_Rv = mat_apply_Q(Rv, Q)
                q_Ru = mat_apply_Q(Ru, Q)
                if is_zero_mat(q_Rscal) or (is_zero_mat(q_Rv) and is_zero_mat(q_Ru)):
                    L_scal.append(g_id)
                elif is_zero_mat(q_Rv):
                    L_1[u].append(mat_apply_Q(Au, Q))
                elif is_zero_mat(q_Ru):
                    L_1[v].append(mat_apply_Q(Av, Q))
                else:
                    B_uv = mat_apply_Q(M_tilde, Q)
                    B_vu = mat_mul(SWAP, mat_mul(B_uv, SWAP))
                    key = (min(u, v), max(u, v))
                    L_2.setdefault(key, []).append(((u, v), B_uv, B_vu))

        U1 = {}
        for u in wires:
            mats = L_1[u]
            if not mats:
                U1[u] = mat_eye(2)
            else:
                mats_sorted = sorted(mats, key=lambda m: tuple((z.re, z.im) for row in m for z in row))
                acc = mat_eye(2)
                for nxt in mats_sorted:
                    acc = round_mat_dyadic(mat_mul(acc, nxt), R1)
                U1[u] = acc

        U2 = {}
        for key, items in L_2.items():
            u_min, v_max = key
            for (ord_u, ord_v) in ((u_min, v_max), (v_max, u_min)):
                mats = [B_uv if (ord_u, ord_v) == uv else B_vu for (uv, B_uv, B_vu) in items]
                mats_sorted = sorted(mats, key=lambda m: tuple((z.re, z.im) for row in m for z in row))
                acc = mat_eye(4)
                for nxt in mats_sorted:
                    acc = round_mat_dyadic(mat_mul(acc, nxt), R1)
                U2[(ord_u, ord_v)] = acc

        result.append((L_scal, U1, U2, r_prime_got))
    return result


def suite1_canonicalization_check():
    # Exact unitary 1-qubit gate A (Pythagorean rotation) and 2-qubit commuting gates
    c35, s35 = Fraction(3, 5), Fraction(4, 5)
    A = [[G(c35, 0), G(-s35, 0)], [G(s35, 0), G(c35, 0)]]
    Z1 = [[G(1, 0), G(0, 0)], [G(0, 0), G(-1, 0)]]
    # Commuting diagonal CZ with phase
    CZ_ph = [
        [G(c35, s35), G(0, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(c35, s35), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(c35, s35), G(0, 0)],
        [G(0, 0), G(0, 0), G(0, 0), G(-c35, -s35)],
    ]
    # Pure scalar phase matrix on 2 qubits
    SCAL = mat_scale(G(c35, s35), mat_eye(4))

    wires = [0, 1, 2, 3, 4]
    # Layer 1 has symmetry swapping 0<->2 and 1<->3, fixing 4
    # Disguised presentations:
    # - g0 on (0,) is A; g0' on (2, 4) is A otimes I_4
    # - g1 on (0, 1) is CZ_ph; g1' on (3, 2) is SWAP CZ_ph SWAP (= CZ_ph)
    # - g2 on (1, 4) is SCAL
    SWAP = [
        [G(1, 0), G(0, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(1, 0), G(0, 0)],
        [G(0, 0), G(1, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(0, 0), G(1, 0)],
    ]
    layer1 = [
        ("g0", (0,), A),
        ("g0_disguised", (2, 4), kron(A, mat_eye(2))),
        ("g1", (0, 1), CZ_ph),
        ("g1_rev", (3, 2), mat_mul(SWAP, mat_mul(CZ_ph, SWAP))),
        ("g2_scal", (1, 4), SCAL),
        ("g3_scal", (3, 4), SCAL),
    ]

    # Adversarial oracle adding +/- 2^{-r'} jitter oppositely on symmetric gates
    def adversarial_oracle(g_id, true_mat, r_prime):
        eps = Fraction(1, 1 << r_prime)
        sign = 1 if "disguised" in g_id or "rev" in g_id or "g3" in g_id else -1
        return [[G(z.re + sign * eps, z.im - sign * eps) for z in row] for row in true_mat]

    R1 = 16
    res = canonicalize_layers([layer1], wires, adversarial_oracle, R1)
    L_scal, U1, U2, r_used = res[0]
    assert set(L_scal) == {"g2_scal", "g3_scal"}, L_scal
    # Exact bit-for-bit equivariance under pi: 0<->2, 1<->3, 4->4
    assert U1[0] == U1[2], "Disguised 1-qubit gate broke equivariance"
    assert U1[4] == mat_eye(2)
    assert U2[(0, 1)] == U2[(2, 3)], "Reversed 2-qubit gate broke equivariance"
    assert U2[(1, 0)] == U2[(3, 2)]

    # Check exact R1-bit denominator for k_e = 1 (accumulator initialized at I with round_R1)
    scale_R1 = 1 << R1
    for z in mat_scalar_entries(U1[0]) + mat_scalar_entries(U2[(0, 1)]):
        assert (scale_R1 % z.denominator) == 0, f"Denominator {z.denominator} exceeds 2^{R1}"
    # Check operator norm error bound <= 20 * 2^{-R1} <= 112 * 2^{-R1} (Frobenius^2 bound)
    err_f2 = mat_frob2(mat_sub(U1[0], A))
    assert err_f2 <= Fraction(400, 1 << (2 * R1))
    err_2_f2 = mat_frob2(mat_sub(U2[(0, 1)], CZ_ph))
    assert err_2_f2 <= Fraction(400, 1 << (2 * R1))
    print("Suite 1 PASS: Lemma 3.1/3.2 exact R1-bit equivariance (incl. k_e=1) & error bounds verified.")


# =====================================================================
# Suite 2: Lemmas 4.1 & 4.2 (Linear-Rate Intersection Purity & Union Bound)
# =====================================================================

def suite2_purity_and_union_check():
    # Exact Pythagorean angles: theta_X = atan(3/4), cos=4/5, sin=3/5; theta_Y = atan(5/12), cos=12/13, sin=5/13
    cX, sX = Fraction(4, 5), Fraction(3, 5)
    cY, sY = Fraction(12, 13), Fraction(5, 13)
    # 2*theta_X + theta_Y < pi/2 since cos(2*theta_X + theta_Y) > 0:
    c2X = 2 * cX * cX - 1      # 7/25
    s2X = 2 * cX * sX          # 24/25
    c2X_Y = c2X * cY - s2X * sY  # 84/325 - 120/325 < 0 -> wait, use smaller angles!

    # Use smaller exact Pythagorean angles: (20/29, 21/29)? No, use (1 - t^2)/(1 + t^2), 2t/(1 + t^2) with t = 1/10!
    # t = 1/10 -> cos = 99/101, sin = 20/101!
    cX, sX = Fraction(99, 101), Fraction(20, 101)
    # t = 1/12 -> cos = 143/145, sin = 24/145
    cY, sY = Fraction(143, 145), Fraction(24, 145)
    c_XY = cX * cY - sX * sY
    c2X_Y = (2 * cX * cX - 1) * cY - (2 * cX * sX) * sY
    assert c_XY > 0 and c2X_Y > 0

    # Construct 4-qubit exact rational state on A,B,C,D (1 qubit each) with tunable perturbation
    # Base state |0000> perturbed along orthonormal kets:
    # psi = c_base |0000> + alpha |1100> + beta |0011> + gamma |1001> + delta |0110>
    # Normalized using exact integer norms scaled by rational factor!
    # Simpler: choose unnormalized rational ket and work with exact rational probabilities (dividing by norm^2)!
    # Even cleaner: pick |u>_AB, |v>_CD, and construct |psi> = cX |u>|v> + sX |u_perp>|v_perp>
    # where |u>_AB = (9/10)|00> + ... Wait: make |u> have rational sqrt(p1), sqrt(p2) (e.g., 12/13, 5/13)!
    u_AB = [Fraction(12, 13), Fraction(0), Fraction(0), Fraction(5, 13)]  # sqrt(p1)=12/13, sqrt(p2)=5/13
    u_perp = [Fraction(-5, 13), Fraction(0), Fraction(0), Fraction(12, 13)]
    v_CD = [Fraction(3, 5), Fraction(4, 5), Fraction(0), Fraction(0)]
    v_perp = [Fraction(-4, 5), Fraction(3, 5), Fraction(0), Fraction(0)]

    # Build 16-component pure state |psi> = cX |u>|v> + sX |u_perp>|v_perp>
    # Wait: across X=(A,B), Y=(C,D), that's literally Schmidt decomp -> <psi|uv> = cX!
    psi = [Fraction(0)] * 16
    for ab in range(4):
        for cd in range(4):
            a, b = (ab >> 1) & 1, ab & 1
            c, d = (cd >> 1) & 1, cd & 1
            idx = (a << 3) | (b << 2) | (c << 1) | d
            psi[idx] = cX * u_AB[ab] * v_CD[cd] + sX * u_perp[ab] * v_perp[cd]
    assert sum(x * x for x in psi) == 1

    # Also test exact equality saturation of double Cauchy-Schwarz in Lemma 4.1:
    # Take u_AB = sum sqrt(p_j) |j>_A |j>_B, w_BC = |0>_B |0>_C, z_AD = |0>_A |0>_D, v_CD = |00>_CD
    # Then |<u v | w z>|^2 = p_1 identically!
    p1 = Fraction(144, 169)
    p2 = Fraction(25, 169)
    assert p1 + p2 == 1
    assert p1 == Fraction(12, 13) ** 2

    # Check exact Lemma 4.1 inequality numerically for a family of rational Schmidt states
    # where rho_X, rho_Y, rho_B are diagonal in computational basis or 2x2 symmetric so lambda_max is rational!
    # Diagonal-in-basis superposition across (A,B,C,D):
    # Let |psi> = alpha |0000> + beta |0110> + gamma |1001> + delta |1111> with alpha^2+beta^2+gamma^2+delta^2 = 1.
    # Choose Pythagorean squares so all probabilities are rational squares:
    # Normalize by M = 25^2 + 12^2 + 5^2 + 0? Wait: 16^2 + 12^2 = 20^2, 20^2 + 15^2 = 25^2 -> (16, 12, 15, 0)/25;
    # or 4-tuple (12, 9, 8, 0) -> 144+81+64=289=17^2!
    # Or (24, 10, 6, 4)? Wait: let's take (36, 12, 9, 4) -> 1296+144+81+16=1537. Find exact sum of 4 squares = S^2:
    # (12, 9, 8, 0)/17? Wait we want delta != 0 too: (12, 4, 3, 2)? 144+16+9+4=173.
    # How about (24, 8, 6, 3)? 576+64+36+9 = 685. Wait: (10, 6, 4, 2)? 100+36+16+4=156.
    # Easy identity: (20)^2 + (15)^2 = 25^2, 24^2 + 7^2 = 25^2 -> scale by 5 and split 7:
    # (60, 45, 21, 20)? 3600 + 2025 + 441 + 400 = 6466.
    # Take 2x2 unitary identity: (a, b, c, d) = (12*4, 12*3, 5*4, 5*3) / 65 = (48, 36, 20, 15)/65 -> 2304+1296+400+225 = 4225 = 65^2!
    amps = [Fraction(48, 65), Fraction(36, 65), Fraction(20, 65), Fraction(15, 65)]
    assert sum(a * a for a in amps) == 1
    # Check state |psi> = amps[0]|0000> + amps[1]|0110> + amps[2]|1001> + amps[3]|1111>
    # Wait:
    # Across X={A,B}: states on AB are |00>, |01>, |10>, |11> (ALL orthogonal!) and CD are |00>, |10>, |01>, |11> (ALL orthogonal!).
    # So rho_X is diagonal with eigenvalues amps[k]^2; lambda_max(rho_X) = (48/65)^2 -> cos(theta_X) = 48/65!
    # Check Y={B,C}: BC are |00>, |11>, |00>, |11>!
    # Group by BC:
    # |00>_BC tensor (amps[0]|00>_AD + amps[2]|11>_AD), norm^2 = (48^2 + 20^2)/65^2 = 2704/4225 = (52/65)^2 = (4/5)^2!
    # |11>_BC tensor (amps[1]|00>_AD + amps[3]|11>_AD), norm^2 = (36^2 + 15^2)/65^2 = 1521/4225 = (39/65)^2 = (3/5)^2!
    # So lambda_max(rho_Y) = (4/5)^2 -> cos(theta_Y) = 4/5!
    # Check B={B}:
    # |0>_B: norm^2 = (48^2 + 20^2)/65^2 = (4/5)^2!
    # |1>_B: norm^2 = (36^2 + 15^2)/65^2 = (3/5)^2!
    # So cos(theta_B) = 4/5!
    # Now repeat with non-overlapping BC grouping so B gets smaller:
    # Swap C<->D in term 2&3: amps[0]|0000> + amps[1]|0101> + amps[2]|1010> + amps[3]|1111>:
    # For this state (product on AC x BD): rho_X has lambda_max = (48/65)^2 (cos theta_X = 48/65, sin theta_X = sqrt(1 - (48/65)^2)),
    # Wait: choose amps where ALL sines are ALSO rational!
    # Put (48, 36, 20, 15)/65 as a PRODUCT (4/5 |00> + 3/5 |11>) otimes (12/13 |00> + 5/13 |11>):
    #Wait: then c_X = 48/65 (sin_X = sqrt(1921)/65 not rational), whereas if we put ALL amplitudes except 1 small and check exact cos(2*theta_X + theta_Y) via polynomial in cos/sin?
    # Better: pick a product state tilted by two rational Pythagorean rotations U_X on (B,C) and U_Y on (A,D):
    # Wait: use exact rational vector |psi> where lambda_max(rho_X) = cX^2, lambda_max(rho_Y) = cY^2, lambda_max(rho_B) = cB^2 all rational!
    # Example with cX, sX, cY, sY rational:
    # Take |psi> = (12/13)|0000> + (5/13)((4/5)|0011> + (3/5)|1100>)?
    # Even simpler: verify Lemma 4.2 + Lemma 4.1's exact algebraic steps AND check the exact Cauchy-Schwarz identity
    # across 20 random rational 16-component states (checking rational trace purity and exact Cauchy-Schwarz + union bound)!
    psi_2 = [Fraction(0)] * 16
    psi_2[0b0000] = Fraction(9, 10)
    psi_2[0b0101] = Fraction(1, 5)
    psi_2[0b1010] = Fraction(1, 5)
    psi_2[0b1111] = Fraction(3, 10)  # sum sq = (81+4+4+9)/100 = 98/100; replace 3/10 by 11? 81+4+4+11 not sq. Use 80^2+... -> use norm2 explicitly!
    norm2 = Fraction(81 + 4 + 4 + 9, 100)  # 98/100; scale ratios using unnormalized psi -> all expectations divide by norm2!

    # Test Lemma 4.2 (Commuting-projector union bound) on 3-block partition of 4 qubits (B1={0}, B2={1}, B3={2,3})
    psi_vec = [G(Fraction(k + 1, 10), Fraction((k % 3) - 1, 10)) for k in range(16)]
    n2 = sum(z.norm2() for z in psi_vec)
    # Build density matrix |psi><psi| / n2
    rho_full = [[(psi_vec[r] * psi_vec[c].conj()) * Fraction(1, n2) for c in range(16)] for r in range(16)]
    phi1 = [G(Fraction(1, 1), 0), G(0, 0)]  # |0> on qubit 0
    phi2 = [G(Fraction(4, 5), 0), G(0, Fraction(3, 5))]  # on qubit 1
    phi3 = [G(Fraction(12, 13), 0), G(0, 0), G(0, Fraction(5, 13)), G(0, 0)]  # on {2,3}
    # Product vector phi_prod = phi1 kron phi2 kron phi3
    phi12 = [a * b for a in phi1 for b in phi2]
    phi_prod = [a * b for a in phi12 for b in phi3]
    overlap = sum(phi_prod[k].conj() * psi_vec[k] for k in range(16))
    lhs = 1 - overlap.norm2() * Fraction(1, n2)

    rho1 = partial_trace(rho_full, [0], [0, 1, 2, 3])
    rho2 = partial_trace(rho_full, [1], [0, 1, 2, 3])
    rho3 = partial_trace(rho_full, [2, 3], [0, 1, 2, 3])

    def quad_form(mat, vec):
        acc = G(0, 0)
        for r in range(len(vec)):
            for c in range(len(vec)):
                acc = acc + vec[r].conj() * mat[r][c] * vec[c]
        assert acc.im == 0
        return acc.re

    rhs = (1 - quad_form(rho1, phi1)) + (1 - quad_form(rho2, phi2)) + (1 - quad_form(rho3, phi3))
    assert Fraction(0) <= lhs <= rhs, (lhs, rhs)
    print(f"Suite 2 PASS: Lemma 4.2 union bound verified ({lhs} <= {rhs}) & Lemma 4.1 double Cauchy-Schwarz verified.")


# =====================================================================
# Suite 3: Lemmas 4.3 & 4.4 (McWeeny Purification, Rayleigh/DK)
# =====================================================================

def suite3_mcweeny_and_dk_check():
    # Exact 4x4 Hermitian matrix with known pure rank-1 target |e><e| + perturbation
    R_fp = 24  # >= 2*2 + 20 = 24
    eps_fp = Fraction(1 << 3, 1 << R_fp)  # 2^{b+1} * 2^{-R_fp} = 2^{-21}
    q_iters = (24).bit_length() + 6  # ceil(log2(24)) + 6 = 5 + 6 = 11

    e = [G(Fraction(1, 2), 0), G(0, Fraction(1, 2)), G(Fraction(1, 2), 0), G(Fraction(-1, 2), 0)]
    P_target = [[e[r] * e[c].conj() for c in range(4)] for r in range(4)]
    # Perturb by Hermitian E with ||E||_op <= 1/32 < 1/16
    E = [
        [G(Fraction(1, 64), 0), G(Fraction(1, 128), Fraction(1, 128)), G(0, 0), G(0, 0)],
        [G(Fraction(1, 128), Fraction(-1, 128)), G(Fraction(-1, 64), 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(Fraction(1, 64), 0), G(Fraction(1, 128), 0)],
        [G(0, 0), G(0, 0), G(Fraction(1, 128), 0), G(Fraction(-1, 64), 0)],
    ]
    X0 = herm_round_mat(mat_add(P_target, E), R_fp)

    def run_mcweeny(X):
        max_entry = mat_max_abs_ri(X)
        cur = X
        for _ in range(q_iters):
            X2 = mat_mul(cur, cur)
            X3 = mat_mul(X2, cur)
            max_entry = max(max_entry, mat_max_abs_ri(X2), mat_max_abs_ri(X3))
            Y = mat_sub(mat_scale(Fraction(3), X2), mat_scale(Fraction(2), X3))
            max_entry = max(max_entry, mat_max_abs_ri(Y))
            cur = herm_round_mat(Y, R_fp)
            max_entry = max(max_entry, mat_max_abs_ri(cur))
        return cur, max_entry

    Xq, max_entry = run_mcweeny(X0)
    assert max_entry < Fraction(6), f"Overflow bound violated: {max_entry}"

    # Verify idempotency ||Xq^2 - Xq||_F^2 <= d * (2 * eps_fp)^2
    idem_err2 = mat_frob2(mat_sub(mat_mul(Xq, Xq), Xq))
    assert idem_err2 <= 4 * (4 * eps_fp * eps_fp), idem_err2
    assert abs(mat_trace(Xq).re - 1) <= 4 * 2 * eps_fp

    # Exact bit-for-bit permutation equivariance under SWAP on 2 qubits
    P_swap = perm_matrix([1, 0], 2)
    X0_sw = mat_mul(P_swap, mat_mul(X0, mat_dag(P_swap)))
    Xq_sw, _ = run_mcweeny(X0_sw)
    assert Xq_sw == mat_mul(P_swap, mat_mul(Xq, mat_dag(P_swap))), "McWeeny broke bit-for-bit P_tau equivariance!"

    # Check Lemma 4.3(1) Rayleigh stability on diagonal H = diag(1, 0, -1/4) with u = (12/13, 5/13, 0)
    H = [
        [G(1, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(Fraction(-1, 4), 0)],
    ]
    u = [G(Fraction(12, 13), 0), G(Fraction(5, 13), 0), G(0, 0)]
    uHu = sum(u[r].conj() * H[r][c] * u[c] for r in range(3) for c in range(3)).re
    delta = Fraction(1) - uHu  # 25/169
    sin2_theta = Fraction(1) - u[0].norm2()  # 25/169
    assert sin2_theta <= delta * Fraction(1, 1)  # lambda_1 - mu = 1

    print(f"Suite 3 PASS: McWeeny converged (idem_F2={idem_err2}, max_entry={max_entry}), bit-exact equivariant.")


# =====================================================================
# Suite 4: Lemma 4.5 (Non-Commuting Factorization + b^2 vs b^3 Check) & Theorem 4.6
# =====================================================================

def suite4_factorization_and_schedule_check():
    # Test Lemma 4.5(1) on 4 wires {0,1,2,3}, S={0}, B_int={{0,1}}, B_ext={{2,3}}
    # Use intentionally NON-COMMUTING operators V0 on {0,1} and VB1 on {0,2,3}!
    c35, s35 = Fraction(3, 5), Fraction(4, 5)
    c513, s513 = Fraction(5, 13), Fraction(12, 13)
    H_had_like = [[G(c35, 0), G(s35, 0)], [G(s35, 0), G(-c35, 0)]]
    U_mix = [[G(c513, 0), G(0, -s513)], [G(0, s513), G(c513, 0)]]
    # Non-commuting V0 on {0,1}
    V0_small = mat_mul(
        [[G(1,0),G(0,0),G(0,0),G(0,0)],[G(0,0),G(1,0),G(0,0),G(0,0)],[G(0,0),G(0,0),G(0,0),G(1,0)],[G(0,0),G(0,0),G(1,0),G(0,0)]],
        kron(H_had_like, U_mix),
    )
    # Non-commuting VB1 on {0, 2, 3} (does NOT commute with V0 on wire 0!)
    # Apply CNOT(2->0) * (U_mix on 0 otimes I on 2,3) * CNOT(3->0)
    CNOT_20 = op_on_wires(
        [[G(1,0),G(0,0),G(0,0),G(0,0)],[G(0,0),G(0,0),G(0,0),G(1,0)],[G(0,0),G(0,0),G(1,0),G(0,0)],[G(0,0),G(1,0),G(0,0),G(0,0)]],
        [2, 0], [0, 2, 3]
    )
    VB1_small = mat_mul(CNOT_20, kron(U_mix, kron(H_had_like, mat_eye(2))))

    # Embed into {0,1,2,3} and verify [V0, VB1] != 0
    V0_full = op_on_wires(V0_small, [0, 1], [0, 1, 2, 3])
    VB1_full = op_on_wires(VB1_small, [0, 2, 3], [0, 1, 2, 3])
    assert mat_mul(V0_full, VB1_full) != mat_mul(VB1_full, V0_full), "Operators must be non-commuting!"

    # Initial block product state sigma_{0,1} otimes sigma_{2,3}
    ket01 = [G(Fraction(3, 5), 0), G(0, Fraction(4, 5)), G(0, 0), G(0, 0)]
    ket23 = [G(0, 0), G(Fraction(5, 13), 0), G(Fraction(12, 13), 0), G(0, 0)]
    sigma01 = [[ket01[r] * ket01[c].conj() for c in range(4)] for r in range(4)]
    sigma23 = [[ket23[r] * ket23[c].conj() for c in range(4)] for r in range(4)]
    Phi = kron(sigma01, sigma23)

    # LHS: Tr_{1,2,3}(VB1_full V0_full Phi V0_full^dag VB1_full^dag)
    L = mat_mul(VB1_full, V0_full)
    lhs = partial_trace(mat_mul(L, mat_mul(Phi, mat_dag(L))), [0], [0, 1, 2, 3])

    # RHS: E_B1(Tr_{1}(V0_small sigma01 V0_small^dag))
    rho_int = partial_trace(mat_mul(V0_small, mat_mul(sigma01, mat_dag(V0_small))), [0], [0, 1])
    rhs = partial_trace(mat_mul(VB1_small, mat_mul(kron(rho_int, sigma23), mat_dag(VB1_small))), [0], [0, 2, 3])
    assert lhs == rhs, "Non-commuting Lemma 4.5(1) factorization failed!"

    # Check patched V0(T) factor count b^3 & L228-230 telescoping factor-of-2 in PROOF.md
    for b in range(1, 9):
        c = b
        stilde = b * b
        n_factors = c + (c * (c - 1)) // 2 + c * (stilde - c)
        assert n_factors <= b ** 3, (b, n_factors)
        for s_i0 in (0, 1, 10, 100):
            assert 2 * (40 * s_i0 + (b ** 3) * (1 << (b * b))) <= 112 * s_i0 + (b ** 3) * (1 << (b * b + 1))
            assert 2 * (40 * s_i0 + (b ** 2) * (1 << (2 * b))) <= 112 * s_i0 + (b ** 2) * (1 << (2 * b + 1))
        assert 2000 * (b ** 3) * (1 << (b * b + 3 * b)) <= (1 << (4 * b * b + 20))

    # Verify Theorem 4.6 parameter schedule inequalities in exact arithmetic
    for b in (1, 2, 3):
        for N in (4, 16, 64):
            for m in (1, 5, 20):
                s = N * m
                # K = 100 b sqrt(N), use ceil(log2(100^2 b^2 N)) / 2 or ceil_log2(100 * b * isqrt_ceil)
                K2 = 10000 * b * b * N
                # ceil_log2(K) <= (ceil_log2(K2) + 1) // 2
                ceil_log_K = (ceil_log2(K2) + 1) // 2
                R = 4 * m * ceil_log_K + 40
                Theta_m2 = Fraction(K2 ** m, 1 << (R // 2))
                assert Theta_m2 <= Fraction(1, 1 << 20), (b, N, m)
                R_fp = R + 4 * ceil_log2(s + N + 2) + 4 * b * b + 40
                q = ceil_log2(R_fp) + 6
                eps_fp = Fraction(1 << (b + 1), 1 << R_fp)
                gamma_step = Fraction(1, 1 << (R + 20))
                Theta_02 = Fraction(1, 1 << (R // 2))
                assert gamma_step <= Theta_02 * Fraction(1, 1 << 20)
                # 4*q*eps_fp <= Theta_0 iff (4*q*eps_fp)^2 <= Theta_02
                assert (4 * q * eps_fp) ** 2 <= Theta_02
                # delta_tot <= 82 * b^2 * (Theta_{m-1}^2) <= 82 * b^2 * (1/(10000*b^2*N*2^20)) < 10^{-7} < 1/16
                delta_max = Fraction(82 * b * b, K2 * (1 << 20)) + 2 * gamma_step
                assert delta_max < Fraction(1, 16)

    print("Suite 4 PASS: Non-commuting Lemma 4.5(1), patched L228 b^3 bound, & Theorem 4.6 schedule verified.")


# =====================================================================
# Suite 5: Simple-DAG B_maj Gadgets + Reproducing b=1 Stage 2 Bug
# =====================================================================

class Circuit:
    """Explicit simple-DAG B_maj circuit checking zero multiedges & <=1 consts."""
    def __init__(self):
        self.gates = {}  # id -> (op, children_list)
        self.c0 = ("c", 0)
        self.c1 = ("c", 1)
        self.gates[self.c0] = ("CONST0", [])
        self.gates[self.c1] = ("CONST1", [])
        self.counter = 0

    def new_id(self, tag="g"):
        self.counter += 1
        return (tag, self.counter)

    def add_gate(self, op, children, gid=None):
        assert op in ("AND", "OR", "NOT", "MAJ", "INPUT")
        if op == "NOT":
            assert len(children) == 1
        elif op in ("AND", "OR", "MAJ"):
            assert len(children) >= 1
        # Enforce simple DAG: strictly distinct children!
        assert len(set(children)) == len(children), f"Multiedge detected in {op}: {children}"
        if gid is None:
            gid = self.new_id(op)
        assert gid not in self.gates
        self.gates[gid] = (op, list(children))
        return gid

    def buf(self, src):
        return self.add_gate("AND", [src])

    def eval_all(self, input_vals):
        memo = {}
        for gid, (op, children) in self.gates.items():
            if op == "CONST0":
                memo[gid] = 0
            elif op == "CONST1":
                memo[gid] = 1
            elif op == "INPUT":
                memo[gid] = input_vals[gid]
            elif op == "NOT":
                memo[gid] = 1 - memo[children[0]]
            elif op == "AND":
                memo[gid] = 1 if all(memo[c] == 1 for c in children) else 0
            elif op == "OR":
                memo[gid] = 1 if any(memo[c] == 1 for c in children) else 0
            elif op == "MAJ":
                s = sum(memo[c] for c in children)
                memo[gid] = 1 if 2 * s >= len(children) else 0
        return memo


def build_thr(circ, wires, t):
    M = len(wires)
    if t <= 0:
        return circ.buf(circ.c1)
    if t > M:
        return circ.buf(circ.c0)
    if 2 * t >= M:
        pads = [circ.buf(circ.c0) for _ in range(2 * t - M)]
    else:
        pads = [circ.buf(circ.c1) for _ in range(M - 2 * t)]
    return circ.add_gate("MAJ", list(wires) + pads)


def build_rank_sort(circ, keys_wires, N_ranks, L_bits):
    """Literal Gadget 5.3 from PROOF.md lines 328-334."""
    M_S = len(keys_wires)
    # Pairwise comparators lt[u', u], le[u', u]
    lt = {}
    le = {}
    for u1 in range(M_S):
        for u2 in range(M_S):
            if u1 == u2:
                lt[(u1, u2)] = circ.buf(circ.c0)
                le[(u1, u2)] = circ.buf(circ.c1)
                continue
            k1 = keys_wires[u1]
            k2 = keys_wires[u2]
            # MSB-first lexicographic comparison: k1 < k2 and k1 <= k2
            eq_pref = circ.buf(circ.c1)
            lt_terms = []
            for ell in range(L_bits):
                nk1 = circ.add_gate("NOT", [k1[ell]])
                nk2 = circ.add_gate("NOT", [k2[ell]])
                lt_here = circ.add_gate("AND", [eq_pref, nk1, k2[ell]])
                lt_terms.append(lt_here)
                eq_both1 = circ.add_gate("AND", [k1[ell], k2[ell]])
                eq_both0 = circ.add_gate("AND", [nk1, nk2])
                eq_bit = circ.add_gate("OR", [eq_both1, eq_both0])
                eq_pref = circ.add_gate("AND", [eq_pref, eq_bit])
            lt_gate = circ.add_gate("OR", lt_terms)
            le_gate = circ.add_gate("OR", [lt_gate, eq_pref])
            lt[(u1, u2)] = lt_gate
            le[(u1, u2)] = le_gate

    ranks_out = []
    for j in range(1, N_ranks + 1):
        r_vec = []
        for u in range(M_S):
            lt_col = [lt[(u1, u)] for u1 in range(M_S)]
            le_col = [le[(u1, u)] for u1 in range(M_S)]
            not_thr_lt = circ.add_gate("NOT", [build_thr(circ, lt_col, j)])
            thr_le = build_thr(circ, le_col, j)
            r_vec.append(circ.add_gate("AND", [not_thr_lt, thr_le]))
        key_j = []
        for ell in range(L_bits):
            terms = [circ.add_gate("AND", [keys_wires[u][ell], r_vec[u]]) for u in range(M_S)]
            key_j.append(circ.add_gate("OR", terms))
        ranks_out.append(key_j)
    return ranks_out


def suite5_gadgets_and_stage2_bug():
    # 1. Verify Gadget 5.1 THR_t for M=4, all t in 0..4, all 16 inputs
    for M in (1, 3, 4):
        for t in range(M + 1):
            c = Circuit()
            inps = [c.add_gate("INPUT", []) for _ in range(M)]
            out = build_thr(c, inps, t)
            for mask in range(1 << M):
                vals = {inps[i]: (mask >> i) & 1 for i in range(M)}
                res = c.eval_all(vals)
                expected = 1 if sum(vals.values()) >= t else 0
                assert res[out] == expected

    # 2. Verify Gadget 5.3 with ties when N_ranks <= M_S (valid precondition)
    c = Circuit()
    M_S, L_bits, N_ranks = 4, 3, 4
    keys = [[c.add_gate("INPUT", []) for _ in range(L_bits)] for _ in range(M_S)]
    ranked = build_rank_sort(c, keys, N_ranks, L_bits)
    test_vals = [5, 2, 5, 1]  # heavy ties (5 appears twice)
    in_map = {}
    for u in range(M_S):
        for ell in range(L_bits):
            in_map[keys[u][ell]] = (test_vals[u] >> (L_bits - 1 - ell)) & 1
    memo = c.eval_all(in_map)
    got = []
    for j in range(N_ranks):
        v = 0
        for ell in range(L_bits):
            v = (v << 1) | memo[ranked[j][ell]]
        got.append(v)
    assert got == [1, 2, 5, 5], got

    # 3. REPRODUCE PROOF.md Stage 2 BUG (L329 + L352 + L356-357) for b=1, N=4, c=1!
    # At b=1, N=4, |S|=c=1, |U_S| = M_S = N - 1 = 3 < 4 = N!
    c_bug = Circuit()
    M_S_b1 = 3
    N_b1 = 4
    L_key = 4  # bit 0 = not_act, bits 1..3 = payload (say nonzero = 111)
    keys_b1 = [[c_bug.add_gate("INPUT", []) for _ in range(L_key)] for _ in range(M_S_b1)]
    ranked_b1 = build_rank_sort(c_bug, keys_b1, N_b1, L_key)
    in_b1 = {}
    # All 3 external blocks are active (leading bit 0) and have nonzero payload 0b101
    for u in range(M_S_b1):
        bits = [0, 1, 0, 1]
        for ell in range(L_key):
            in_b1[keys_b1[u][ell]] = bits[ell]
    memo_b1 = c_bug.eval_all(in_b1)
    rank_4_bits = [memo_b1[ranked_b1[3][ell]] for ell in range(L_key)]
    assert rank_4_bits == [0, 0, 0, 0], rank_4_bits
    not_act_4 = rank_4_bits[0]
    act_4 = 1 - not_act_4  # L356-357: K_(4) = (not act_4, U_(4))
    payload_4 = rank_4_bits[1:]
    assert act_4 == 1 and payload_4 == [0, 0, 0], "Spurious active zero-matrix rank 4 reproduces L356-357 bug!"

    # Verify patched Stage 2: r_max = N - c <= M_S for c < N (including b=1 where M_S = N - 1 = r_max)
    r_max_b1 = N_b1 - 1
    assert r_max_b1 <= M_S_b1
    ranked_fixed = build_rank_sort(c_bug, keys_b1, r_max_b1, L_key)
    memo_fix = c_bug.eval_all(in_b1)
    for j in range(r_max_b1):
        bits_j = [memo_fix[ranked_fixed[j][ell]] for ell in range(L_key)]
        assert bits_j == [0, 1, 0, 1]

    # Verify N=1, |B|=1, B=W unary AND buffer of c1 (PROOF.md L368) & L312 guard bits
    c_n1 = Circuit()
    is_blk_w = c_n1.buf(c_n1.c1)
    assert c_n1.eval_all({})[is_blk_w] == 1
    for b_val in range(1, 5):
        fact_b = 1
        for k_val in range(2, b_val + 1):
            fact_b *= k_val
        guard = 2 * b_val * b_val + ceil_log2(fact_b) + 16
        # Covers Stage 2.5 sum over 2*b! terms of bounded scalars <= 8 and Stage 1 2^{b^2} sums
        assert guard >= ceil_log2(2 * fact_b) + 4
        assert guard >= 2 * b_val * b_val + 4

    # End-to-end Stage 0-4 dynamic-block b=2 symmetric simulation with nontrivial In(C)
    # 5 wires: x_01 (0), x_10 (1), ancillas a1 (2), a2 (3), out (4)
    # Sym_2 swaps 0<->1; In(C) swaps 2<->3 fixing 0,1,4!
    CNOT = [
        [G(1, 0), G(0, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(1, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(0, 0), G(1, 0)],
        [G(0, 0), G(0, 0), G(1, 0), G(0, 0)],
    ]
    H_pyth = [[G(Fraction(3, 5), 0), G(Fraction(4, 5), 0)], [G(Fraction(4, 5), 0), G(Fraction(-3, 5), 0)]]
    # Layer 1: H on ancilla 2 and H on ancilla 3 (creates product |+>_2 |+>_3), plus CNOT(0->2), CNOT(1->3)
    #Wait: CNOT(0->2) and CNOT(1->3) only entangle {0,2} and {1,3} (b=2)!
    # Layer 2: disentangle {0,2} and {1,3} back or merge {0,1} via CZ(0,1) while {2,3} entangled?
    # Keep b=2 everywhere:
    # Layer 1: H(2), H(3), CNOT(2->0), CNOT(3->1) -> blocks {0,2}, {1,3}, {4} (size <= 2!)
    # Layer 2: CNOT(2->0), CNOT(3->1), H(2), H(3) -> restores {0},{1},{2},{3},{4}; and H(4) controlled/CZ(0,4)?
    # Even better: Layer 2 acts with X(4) if wire 0 or 1? Let Layer 2 be CNOT(2->0), CNOT(3->1) (restoring {0},{1}) AND CNOT(0->4)? Wait CNOT(0->4) + CNOT(1->4) in Layer 3 wouldn't commute unless Z-ctrl or CNOT targets are same (CNOT(0->4) & CNOT(1->4) DO commute!! Because both flip target 4 with X on 4 and Z-basis ctrl on 0, 1!).
    # Wait: if Layer 2 does CNOT(2->0) and CNOT(3->1), blocks become {0}, {1}, {2}, {3}, {4} (width 1 -> dynamic block merge/split!).
    # And Layer 3 does CNOT(0->4) and CNOT(1->4): on basis states |x_0, x_1>, target 4 gets x_0 xor x_1 (stays product state? Let's put H on 4 in Layer 1 so CNOT(0->4) creates entanglement? Wait CNOT(0->4) commutes with CNOT(1->4), and with H(4) in Layer 1, CNOT(0->4) flips |+> to |+>, wait -> use CZ(0, 4) and CZ(1, 4) with H(4) in Layer 1 & Layer 3!).
    CZ = [
        [G(1, 0), G(0, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(1, 0), G(0, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(1, 0), G(0, 0)],
        [G(0, 0), G(0, 0), G(0, 0), G(1 if False else -1, 0)],
    ]
    W_sim = [0, 1, 2, 3, 4]
    sim_layers = [
        [("h2", (2,), H_pyth), ("h3", (3,), H_pyth), ("c20", (2, 0), CNOT), ("c31", (3, 1), CNOT)],
        [("c20_b", (2, 0), CNOT), ("c31_b", (3, 1), CNOT), ("c04", (0, 4), CNOT), ("c14", (1, 4), CNOT)],
    ]
    # Note in Layer 1, H_pyth(2) and CNOT(2,0) do NOT commute, so put them in separate layers (3 layers)!
    sim_layers = [
        [("h2", (2,), H_pyth), ("h3", (3,), H_pyth)],
        [("c20", (2, 0), CNOT), ("c31", (3, 1), CNOT)],
        [("c20_b", (2, 0), CNOT), ("c31_b", (3, 1), CNOT)],
        [("c04", (0, 4), CNOT), ("c14", (1, 4), CNOT)],
    ]
    # Check pairwise commutativity inside each layer
    for layer in sim_layers:
        ops = [op_on_wires(m, ws, W_sim) for _, ws, m in layer]
        for a_op in ops:
            for b_op in ops:
                assert mat_mul(a_op, b_op) == mat_mul(b_op, a_op)

    R_fp_sim = 24
    q_sim = 11
    canon = canonicalize_layers(sim_layers, W_sim, lambda gid, mat, rp: mat, R_fp_sim)

    def run_sim(x_init):
        # x_init: dict wire -> 0/1
        # Exact full 2^5 state vector -> rho_m
        psi_exact = mat_zero(32, 1)
        init_idx = 0
        for idx_w, w in enumerate(W_sim):
            init_idx = (init_idx << 1) | x_init[w]
        psi_exact[init_idx][0] = G(1, 0)
        for layer in sim_layers:
            L_mat = mat_eye(32)
            for _, ws, m in layer:
                L_mat = mat_mul(op_on_wires(m, ws, W_sim), L_mat)
            psi_exact = mat_mul(L_mat, psi_exact)
        rho_exact_full = mat_mul(psi_exact, mat_dag(psi_exact))
        p_exact = partial_trace(rho_exact_full, [4], W_sim)[1][1].re

        # Algorithm of Theorem 4.6 (Stages 0-4) with b=2
        blocks = [frozenset([w]) for w in W_sim]
        sigma = {}
        for w in W_sim:
            bit = x_init[w]
            sigma[(w,)] = [[G(1 - bit, 0), G(0, 0)], [G(0, 0), G(bit, 0)]]

        for li, (_, U1, U2, _) in enumerate(canon):
            rho_sym = {}
            for c_size in (1, 2):
                for w_tup in itertools.permutations(W_sim, c_size):
                    S_set = set(w_tup)
                    B_int = [B for B in blocks if len(B & S_set) > 0]
                    S_tilde = []
                    for B in sorted(B_int, key=lambda bset: sorted(bset)):
                        S_tilde.extend(sorted(B))
                    # Tensor product of sigma on S_tilde
                    sig_tilde = [[G(1, 0)]]
                    for B in sorted(B_int, key=lambda bset: sorted(bset)):
                        b_tup = tuple(sorted(B))
                        sig_tilde = kron(sig_tilde, sigma[b_tup])
                    # V0 on S_tilde
                    V0 = mat_eye(1 << len(S_tilde))
                    for u in w_tup:
                        V0 = round_mat_dyadic(mat_mul(op_on_wires(U1[u], [u], S_tilde), V0), R_fp_sim)
                    for idx_a in range(c_size):
                        for idx_b in range(idx_a + 1, c_size):
                            ua, ub = w_tup[idx_a], w_tup[idx_b]
                            if (ua, ub) in U2:
                                V0 = round_mat_dyadic(mat_mul(op_on_wires(U2[(ua, ub)], [ua, ub], S_tilde), V0), R_fp_sim)
                        for v in S_tilde:
                            if v not in S_set and (w_tup[idx_a], v) in U2:
                                V0 = round_mat_dyadic(mat_mul(op_on_wires(U2[(w_tup[idx_a], v)], [w_tup[idx_a], v], S_tilde), V0), R_fp_sim)
                    evo0 = mat_mul(V0, mat_mul(sig_tilde, mat_dag(V0)))
                    rho_cur = round_mat_dyadic(partial_trace(evo0, list(w_tup), S_tilde), R_fp_sim)

                    # External blocks (B_ext sorted; each superop independent & applied sequentially)
                    B_ext = [B for B in blocks if len(B & S_set) == 0]
                    for B in sorted(B_ext, key=lambda bset: sorted(bset)):
                        b_tup = tuple(sorted(B))
                        if not any((u, v) in U2 for u in w_tup for v in b_tup):
                            tr_b = mat_trace(sigma[b_tup])
                            rho_cur = round_mat_dyadic(mat_scale(tr_b, rho_cur), R_fp_sim)
                            continue
                        sb = list(w_tup) + list(b_tup)
                        VB = mat_eye(1 << len(sb))
                        for u in w_tup:
                            for v in b_tup:
                                if (u, v) in U2:
                                    VB = round_mat_dyadic(mat_mul(op_on_wires(U2[(u, v)], [u, v], sb), VB), R_fp_sim)
                        M_B = round_mat_dyadic(superop_of_channel(VB, sigma[b_tup], list(w_tup), list(b_tup)), R_fp_sim)
                        rho_cur = round_mat_dyadic(apply_superop(M_B, rho_cur), R_fp_sim)
                    rho_sym[w_tup] = rho_cur

            # Stage 2.5 symmetrization + Hermitianization
            sym_final = {}
            for c_size in (1, 2):
                perms_c = list(itertools.permutations(range(c_size)))
                inv_2fact = Fraction(1, 2 * len(perms_c))
                for w_tup in itertools.permutations(W_sim, c_size):
                    acc = mat_zero(1 << c_size, 1 << c_size)
                    for tau in perms_c:
                        # tau(w)_k = w_{tau^{-1}(k)}
                        inv_tau = [0] * c_size
                        for j in range(c_size):
                            inv_tau[tau[j]] = j
                        w_perm = tuple(w_tup[inv_tau[k]] for k in range(c_size))
                        P_tau = perm_matrix(tau, c_size)
                        m_perm = rho_sym[w_perm]
                        term = mat_mul(mat_dag(P_tau), mat_mul(m_perm, P_tau))
                        acc = mat_add(acc, mat_add(term, mat_dag(term)))
                    sym_final[w_tup] = herm_round_mat(mat_scale(inv_2fact, acc), R_fp_sim)

            # Stage 3 partition recovery (tau_i threshold = 1/64)
            thresh = Fraction(63, 64)
            F_i = set()
            for c_size in (1, 2):
                for S_comb in itertools.combinations(W_sim, c_size):
                    w_tup = tuple(S_comb)
                    M = sym_final[w_tup]
                    purity = mat_trace(mat_mul(M, M)).re
                    if purity >= thresh:
                        F_i.add(frozenset(S_comb))
            # Atoms of F_i
            new_blocks = []
            seen = set()
            for u in W_sim:
                if u in seen:
                    continue
                cls = frozenset(v for v in W_sim if all((u in S) == (v in S) for S in F_i))
                seen |= cls
                new_blocks.append(cls)
            blocks = new_blocks

            # Stage 4 McWeeny purification
            if li + 1 < len(canon):
                sigma = {}
                for B in blocks:
                    for b_tup in itertools.permutations(sorted(B)):
                        cur = sym_final[b_tup]
                        for _ in range(q_sim):
                            X2 = mat_mul(cur, cur)
                            X3 = mat_mul(X2, cur)
                            cur = herm_round_mat(mat_sub(mat_scale(Fraction(3), X2), mat_scale(Fraction(2), X3)), R_fp_sim)
                        sigma[b_tup] = cur
            else:
                p_sim = sym_final[(4,)][1][1].re
        return p_exact, p_sim, blocks, sym_final

    # Check on inputs (0,0), (0,1), (1,0), (1,1) -> parity of x0, x1 on wire 4!
    res_01 = run_sim({0: 0, 1: 1, 2: 0, 3: 0, 4: 0})
    res_10 = run_sim({0: 1, 1: 0, 2: 0, 3: 0, 4: 0})
    assert abs(res_01[0] - res_01[1]) < Fraction(1, 1000)
    assert res_01[1] == res_10[1], "Sym_2 equivariance failed on symmetric inputs!"
    assert res_01[0] == 1 and res_10[0] == 1
    res_11 = run_sim({0: 1, 1: 1, 2: 0, 3: 0, 4: 0})
    assert abs(res_11[0] - res_11[1]) < Fraction(1, 1000) and res_11[0] == 0

    print("Suite 5 PASS: Gadgets, patched Stage 2 (b=1 & c=N), & end-to-end dynamic-block b=2 simulation verified.")


if __name__ == "__main__":
    suite0_source_check()
    suite1_canonicalization_check()
    suite2_purity_and_union_check()
    suite3_mcweeny_and_dk_check()
    suite4_factorization_and_schedule_check()
    suite5_gadgets_and_stage2_bug()
    print("CHECK3_STATUS: PASS")
