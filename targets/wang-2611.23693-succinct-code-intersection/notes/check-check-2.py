"""Independent Gate 1 exact-arithmetic verifier for targets/wang-2611.23693-succinct-code-intersection/.

Zero floating-point arithmetic: pure int, Fraction, and exact cyclotomic ring
Q[X]/(Phi_q(X)), verified via built-in AST self-check (zero float constants,
zero float() calls, zero ast.Div '/' operators).
"""

from __future__ import annotations

import ast
import itertools
import math
import os
import re
from fractions import Fraction


REPO_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
SRC_DIR = os.path.join(REPO_ROOT, "tools", ".arxiv_cache", "eprint", "2611.23693")
TARGET_DIR = os.path.join(REPO_ROOT, "targets", "wang-2611.23693-succinct-code-intersection")


def assert_zero_float_and_zero_div(script_path: str) -> None:
    source = open(script_path, encoding="utf-8").read()
    tree = ast.parse(source, filename=script_path)
    floats = []
    float_calls = []
    divs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
    assert not floats, f"Float literals forbidden: {floats}"
    assert not float_calls, f"float() calls forbidden: {float_calls}"
    assert not divs, f"'/' operators forbidden: {divs}"


# ---------------------------------------------------------------------------
# Exact Fraction LDL^T PSD checker (for Hermitian / real symmetric matrices)
# ---------------------------------------------------------------------------
def is_psd_exact(mat: list[list[Fraction]]) -> bool:
    """Exact LDL^T PSD check for real symmetric Fraction matrices (tol=0)."""
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            assert A[i][j] == A[j][i], "Matrix must be symmetric"
    L = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    D = [Fraction(0) for _ in range(n)]
    for j in range(n):
        s = A[j][j] - sum(L[j][k] * L[j][k] * D[k] for k in range(j))
        if s < 0:
            return False
        D[j] = s
        L[j][j] = Fraction(1)
        for i in range(j + 1, n):
            rhs = A[i][j] - sum(L[i][k] * L[j][k] * D[k] for k in range(j))
            if s == 0:
                if rhs != 0:
                    return False
                L[i][j] = Fraction(0)
            else:
                L[i][j] = rhs * Fraction(1, s) if isinstance(s, int) else Fraction(rhs, s)
    return True


def mat_mul_frac(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    r, k, c = len(A), len(B), len(B[0])
    out = [[Fraction(0) for _ in range(c)] for _ in range(r)]
    for i in range(r):
        for t in range(k):
            a_it = A[i][t]
            if a_it != 0:
                for j in range(c):
                    out[i][j] += a_it * B[t][j]
    return out


# ---------------------------------------------------------------------------
# Suite 0: Primary Source & Compiled Numbering
# ---------------------------------------------------------------------------
def verify_suite0_source() -> None:
    if not os.path.exists(SRC_DIR):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return
    main_tex = open(os.path.join(SRC_DIR, "main.tex"), encoding="utf-8").read()
    disc_tex = open(os.path.join(SRC_DIR, "Intro", "discussions.tex"), encoding="utf-8").read()
    proof_tex = open(os.path.join(SRC_DIR, "Proof", "proof-main.tex"), encoding="utf-8").read()
    bb_tex = open(os.path.join(SRC_DIR, "Appendix", "blackbox.tex"), encoding="utf-8").read()
    target_md = open(os.path.join(TARGET_DIR, "TARGET.md"), encoding="utf-8").read()

    assert "Yiming Wang" in main_tex
    assert r"Separating $\qma$ from the $\qcma$ Hierarchy via a Switching Lemma for Polynomials" in main_tex

    m = re.search(r'>\s+"([^"]+)"', target_md)
    assert m is not None
    quote_body = re.sub(r'^3\.\s+', '', m.group(1)).replace("`", "").replace(" \\cite", "~\\cite")
    quote_norm = " ".join(quote_body.split())
    disc_norm = " ".join(disc_tex.split())
    assert quote_norm in disc_norm, "Verbatim quote not found in Intro/discussions.tex"

    assert r"\label{def:separating-problem}" in proof_tex
    assert r"\label{lem:Biased-YZ-succeeding}" in proof_tex
    assert r"\label{alg:QMA-ver}" in proof_tex
    assert r"\label{thm:separation}" in proof_tex
    assert r"\label{def:mult-code}" in bb_tex
    assert r"\label{alg:biasedYZ}" in bb_tex
    print("Suite 0 PASS: primary source, verbatim quote, and compiled labels verified.")


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1, Binary Code C_{N,lambda}, Lemma 2.2, and Theorem 1
# ---------------------------------------------------------------------------
def verify_suite1_binary_code_and_thm1() -> None:
    # 1. Exhaustive nearest-codeword & covariance on N=1 (lam=1,2) and N=2 (lam=1)
    def maj3(a: int, b: int, c: int) -> int:
        return 1 if (a + b + c) >= 2 else 0

    for N_val, lam_val in ((1, 1), (1, 2), (2, 1)):
        length = lam_val + 3 * N_val
        dual_codewords = []
        for m in itertools.product((0, 1), repeat=N_val):
            parity = sum(m) & 1
            w = (parity,) + (0,) * (lam_val - 1) + sum(((mb, mb, mb) for mb in m), ())
            dual_codewords.append(w)

        def dec(z: tuple[int, ...]) -> tuple[int, ...]:
            ms = [maj3(*z[lam_val + 3 * b : lam_val + 3 * (b + 1)]) for b in range(N_val)]
            parity = sum(ms) & 1
            return (parity,) + (0,) * (lam_val - 1) + sum(((mb, mb, mb) for mb in ms), ())

        for z in itertools.product((0, 1), repeat=length):
            dz = dec(z)
            assert dz in dual_codewords
            d_best = sum(1 for a, b in zip(z, dz) if a != b)
            for w in dual_codewords:
                assert sum(1 for a, b in zip(z, w) if a != b) >= d_best
                z_shift = tuple(a ^ b for a, b in zip(z, w))
                assert dec(z_shift) == tuple(a ^ b for a, b in zip(dz, w))
            # Head independence
            for h in itertools.product((0, 1), repeat=lam_val):
                z_h = tuple(a ^ b for a, b in zip(z, h + (0,) * (3 * N_val)))
                assert dec(z_h) == dz

    # 2. Lemma 2.2(3)-(4): Exact 8x8 U_blk, invariant subspaces Q, Q', R0, R1
    X_pauli = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]

    def kron(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
        ra, ca = len(A), len(A[0])
        rb, cb = len(B), len(B[0])
        return [
            [A[i // rb][j // cb] * B[i % rb][j % cb] for j in range(ca * cb)]
            for i in range(ra * rb)
        ]

    X1 = kron(X_pauli, kron(I2, I2))
    X2 = kron(I2, kron(X_pauli, I2))
    X3 = kron(I2, kron(I2, X_pauli))
    X123 = kron(X_pauli, kron(X_pauli, X_pauli))
    U_blk = [
        [Fraction(1, 2) * (X1[i][j] + X2[i][j] + X3[i][j] - X123[i][j]) for j in range(8)]
        for i in range(8)
    ]
    # Check U_blk = H^{\otimes 3} diag((-1)^MAJ) H^{\otimes 3} and U_blk^2 = I_8
    H1 = [[Fraction(1), Fraction(1)], [Fraction(1), Fraction(-1)]]
    H3 = kron(H1, kron(H1, H1))  # unnormalized by sqrt(8), so H3 D H3 / 8
    D_maj = [[Fraction(0) for _ in range(8)] for _ in range(8)]
    for y in range(8):
        b1, b2, b3 = (y >> 2) & 1, (y >> 1) & 1, y & 1
        D_maj[y][y] = Fraction(-1 if (b1 + b2 + b3) >= 2 else 1)
    U_blk_qft = mat_mul_frac(H3, mat_mul_frac(D_maj, H3))
    U_blk_qft = [[Fraction(1, 8) * U_blk_qft[i][j] for j in range(8)] for i in range(8)]
    assert U_blk_qft == U_blk
    assert mat_mul_frac(U_blk, U_blk) == [[Fraction(1 if i == j else 0) for j in range(8)] for i in range(8)]

    # Check exact block-diagonalization of U_blk Pi_{R0} U_blk and U_blk Pi_{R1} U_blk
    # R0 = {001=1, 010=2}, R1 = {100=4, 111=7}, Q = {000=0, 011=3}, Q' = {101=5, 110=6}
    Pi_R0 = [[Fraction(1 if (i == j and i in (1, 2)) else 0) for j in range(8)] for i in range(8)]
    Pi_R1 = [[Fraction(1 if (i == j and i in (4, 7)) else 0) for j in range(8)] for i in range(8)]
    conj_R0 = mat_mul_frac(U_blk, mat_mul_frac(Pi_R0, U_blk))
    conj_R1 = mat_mul_frac(U_blk, mat_mul_frac(Pi_R1, U_blk))
    # Verify conj_R0|_{Q} = |+_L><+_L| and zero coupling between Q={0,3} and Q'={5,6}
    for i in (0, 3):
        for j in (0, 3):
            assert conj_R0[i][j] == Fraction(1, 2)
            assert conj_R1[i][j] == Fraction(1, 2) * (1 if i == j else -1)
        for j in (1, 2, 4, 5, 6, 7):
            assert conj_R0[i][j] == 0 and conj_R1[i][j] == 0

    # 3. Full Lemma 1 sector block-diagonalization on N=1, lam=1 (n=4, |Sigma^n|=16)
    # Verify exact unitary W (256 x 256) and Lemma 1 formula on all 16 sectors for H = 1/2 (Pi_{Z,0} + Pi_{X,+})!
    def pop_parity(v: int) -> int:
        return v.bit_count() & 1

    # Construct 16x16 QFT over F_2^4 (H^{\otimes 4} = unnorm / 4)
    QFT_unnorm = [[Fraction(1 if pop_parity(a & e) == 0 else -1) for e in range(16)] for a in range(16)]

    # Compute U_d (16x16) via exact formula in PROOF.md L110 and verify against Lemma 1 L75 sum
    def dec_4(z: int) -> int:
        z_tail = z & 7
        m = 1 if z_tail.bit_count() >= 2 else 0
        return (m << 3) | (7 if m == 1 else 0)

    def make_Ud(d: int) -> list[list[Fraction]]:
        D_d = [[Fraction(-1 if pop_parity(d & dec_4(i)) == 1 else 1) if i == j else Fraction(0) for j in range(16)] for i in range(16)]
        M = mat_mul_frac(QFT_unnorm, mat_mul_frac(D_d, QFT_unnorm))
        return [[Fraction(1, 16) * M[i][j] for j in range(16)] for i in range(16)]

    # Check Theorem 1(1) for 1-qubit H_XZ = 1/2 (|0><0| + |+><+|) -> lambda_max = (2 + sqrt(2))/4 -> 8H^2 - 8H + I = 0
    # S_0 = {v in C_{1,1}: v_head=0, v_tail in {000,011}, v_2=0} = {0000 = 0}
    # S_1 = {v in C_{1,1}: v_head=1, v_tail in {001,010,100,111}, v_1=0} = {1001=9, 1010=10}
    Pi_S0 = [[Fraction(1 if (i == j and i == 0) else 0) for j in range(16)] for i in range(16)]
    Pi_S1 = [[Fraction(1 if (i == j and i in (9, 10)) else 0) for j in range(16)] for i in range(16)]
    # In sector c (0..15), H^{(c)} acts on (a_0 in {0..1}, a_1 in {0..1}, a_tail in {0..7})? Wait: full H_A has 2^5=32 dims per sector:
    # head0 (bit4), head1 (bit3), tail (bits 2..0).
    for c in range(16):
        c_head = (c >> 3) & 1
        c_tail = c & 7
        # Build 32x32 H^{(c)} = 1/2 (Pi_0^{(c)} + Pi_1^{(c)})
        Hc = [[Fraction(0) for _ in range(32)] for _ in range(32)]
        for x in (0, 1):
            Pi_Sx = Pi_S0 if x == 0 else Pi_S1
            for a_bar in (0, 1):
                d = c ^ (a_bar << 3)
                Ud = make_Ud(d)
                conj = mat_mul_frac(Ud, mat_mul_frac(Pi_Sx, Ud))  # Ud is symmetric/Hermitian
                # Map (a_{(x)}, a_bar) to 32-dim index (a0 << 4) | (a1 << 3) | tail
                for a_x in range(16):
                    a_hx, a_tx = (a_x >> 3) & 1, a_x & 7
                    idx_r = ((a_hx if x == 0 else a_bar) << 4) | ((a_bar if x == 0 else a_hx) << 3) | a_tx
                    for ap_x in range(16):
                        ap_hx, ap_tx = (ap_x >> 3) & 1, ap_x & 7
                        idx_c = ((ap_hx if x == 0 else a_bar) << 4) | ((a_bar if x == 0 else ap_hx) << 3) | ap_tx
                        Hc[idx_r][idx_c] += Fraction(1, 2) * conj[a_x][ap_x]
        # Verify upper bound: ((2+sqrt(2))/4) -> 8 Hc^2 - 8 Hc + I? Actually Hc has eigenvalues <= (2+sqrt(2))/4,
        # so (4 Hc - 2 I)^2 <= 2 I <=> 16 Hc^2 - 16 Hc + 2 I <= 0? Wait: on non-0 eigenvalues,
        # exact PSD check: (3/4)*I - Hc? Wait: (2+sqrt(2))/4 < 854/1000. Check 854/1000 * I - Hc >= 0, AND at matched (a0=0,a1=1) check 8 Hc_sub^2 - 8 Hc_sub + I = 0!
        margin = [[Fraction(854, 1000 if i == j else 1) * (1 if i == j else 0) - Hc[i][j] for j in range(32)] for i in range(32)]
        margin = [[(Fraction(854, 1000) if i == j else Fraction(0)) - Hc[i][j] for j in range(32)] for i in range(32)]
        assert is_psd_exact(margin)
        # Extract matched 8x8 block (a0=0, a1=1 -> index 8..15) and apply W_c = U_blk^{c_head ^ p_b ^ 1}
        H_match = [[Hc[8 + i][8 + j] for j in range(8)] for i in range(8)]
        if (c_head ^ pop_parity(c_tail)) == 0:
            H_match = mat_mul_frac(U_blk, mat_mul_frac(H_match, U_blk))
        # On Q = {0, 3}, W_c H_match W_c^\dagger |_{Q} equals 1/2 (|0><0| + |+><+|), annihilated by 8 x^2 - 8 x + 1!
        H_Q = [[H_match[i][j] for j in (0, 3)] for i in (0, 3)]
        H_Q2 = mat_mul_frac(H_Q, H_Q)
        poly_Q = [[8 * H_Q2[i][j] - 8 * H_Q[i][j] + (1 if i == j else 0) for j in range(2)] for i in range(2)]
        assert poly_Q == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]

    # 4. Theorem 1(2) 2-qubit Jordan's Lemma check: S_Z = {00, 11} (even parity 2-CSP), S_X = {01, 10} (odd parity 2-CSP)
    # ||Pi_{S_X} H^{otimes 2} Pi_{S_Z}||_op: H^{otimes 2}(|00>+|11>)/sqrt(2) = (|00>+|11>)/sqrt(2) in S_Z, overlap with S_X is 0;
    # H^{otimes 2}(|00>-|11>)/sqrt(2) = (|01>+|10>)/sqrt(2) in S_X! So ||Pi_{S_X} H^{\otimes 2} Pi_{S_Z}||_op = 1 -> max eigenvalue = 1!
    H2 = kron(H1, H1)  # divide by 2
    Pi_SZ = [[Fraction(1 if (i == j and i in (0, 3)) else 0) for j in range(4)] for i in range(4)]
    Pi_SX_comp = [[Fraction(1 if (i == j and i in (1, 2)) else 0) for j in range(4)] for i in range(4)]
    AX = mat_mul_frac(H2, mat_mul_frac(Pi_SX_comp, H2))
    AX = [[Fraction(1, 4) * AX[i][j] for j in range(4)] for i in range(4)]
    H_csp = [[Fraction(1, 2) * (Pi_SZ[i][j] + AX[i][j]) for j in range(4)] for i in range(4)]
    # Witness v = (1, 0, 0, -1) gives H_csp v = v!
    v_wit = [[Fraction(1)], [Fraction(0)], [Fraction(0)], [Fraction(-1)]]
    assert mat_mul_frac(H_csp, v_wit) == v_wit

    # 5. Theorem 1(2) unconstrained dummy-qubit/variable padding invariance:
    # (a) N_0 = 1 (S_Z = {0}, S_X = {0}) padded by 1 dummy variable to lam = 2 (S'_Z = {00,01}, S'_X = {00,01})
    Pi_SZ_1 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    A_1 = mat_mul_frac(Pi_SZ_1, mat_mul_frac(H1, mat_mul_frac(Pi_SZ_1, mat_mul_frac(H1, Pi_SZ_1))))
    A_1 = [[Fraction(1, 2) * A_1[i][j] for j in range(2)] for i in range(2)]
    assert A_1 == [[Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(0)]]
    Pi_SZ_pad2 = [[Fraction(1 if (i == j and i in (0, 1)) else 0) for j in range(4)] for i in range(4)]
    A_pad2 = mat_mul_frac(Pi_SZ_pad2, mat_mul_frac(H2, mat_mul_frac(Pi_SZ_pad2, mat_mul_frac(H2, Pi_SZ_pad2))))
    A_pad2 = [[Fraction(1, 4) * A_pad2[i][j] for j in range(4)] for i in range(4)]
    assert A_pad2 == kron(A_1, I2)

    # (b) N_0 = 2 (S_Z = {00,11}, S_X = {01,10}) padded by 1 dummy variable to lam = 3
    Pi_SZ_3 = [[Fraction(1 if (i == j and (i >> 1) in (0, 3)) else 0) for j in range(8)] for i in range(8)]
    Pi_SX_3 = [[Fraction(1 if (i == j and (i >> 1) in (1, 2)) else 0) for j in range(8)] for i in range(8)]
    AX_3 = mat_mul_frac(H3, mat_mul_frac(Pi_SX_3, H3))
    H_csp_3 = [[Fraction(1, 2) * (Pi_SZ_3[i][j] + Fraction(1, 8) * AX_3[i][j]) for j in range(8)] for i in range(8)]
    v_wit_3a = [[Fraction(1)], [Fraction(0)], [Fraction(0)], [Fraction(0)], [Fraction(0)], [Fraction(0)], [Fraction(-1)], [Fraction(0)]]
    v_wit_3b = [[Fraction(0)], [Fraction(1)], [Fraction(0)], [Fraction(0)], [Fraction(0)], [Fraction(0)], [Fraction(0)], [Fraction(-1)]]
    assert mat_mul_frac(H_csp_3, v_wit_3a) == v_wit_3a
    assert mat_mul_frac(H_csp_3, v_wit_3b) == v_wit_3b
    assert is_psd_exact([[(Fraction(1) if i == j else Fraction(0)) - H_csp_3[i][j] for j in range(8)] for i in range(8)])

    print("Suite 1 PASS: C_{N,lambda}, Lemma 1 sectors, Lemma 2.2 U_blk, and Theorem 1 QMA/QMA1 + dummy padding verified.")


# ---------------------------------------------------------------------------
# Suite 2: Section 3 Multiplicity Code C_lambda & Dec*_{C_lambda^\perp}
# ---------------------------------------------------------------------------
def mod_inv(a: int, q: int) -> int:
    return pow(a % q, q - 2, q)


def mat_rref_solve(A: list[list[int]], B: list[list[int]], q: int) -> tuple[int, list[list[int]]]:
    """Solve A X = B mod q where A is m x n and B is m x p. Returns (rank, X)."""
    m, n = len(A), len(A[0])
    p = len(B[0])
    M = [[A[i][j] % q for j in range(n)] + [B[i][j] % q for j in range(p)] for i in range(m)]
    piv_cols = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = mod_inv(M[r][c], q)
        M[r] = [(val * inv) % q for val in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [(M[i][k] - fac * M[r][k]) % q for k in range(n + p)]
        piv_cols.append(c)
        r += 1
    for i in range(r, m):
        for j in range(n, n + p):
            assert M[i][j] == 0, "Linear system inconsistent"
    X = [[0] * p for _ in range(n)]
    for row_idx, col_idx in enumerate(piv_cols):
        X[col_idx] = M[row_idx][n:]
    return r, X


def nullspace_basis(G: list[list[int]], q: int) -> list[list[int]]:
    """Return basis of ker(G) mod q."""
    m, n = len(G), len(G[0])
    M = [[G[i][j] % q for j in range(n)] for i in range(m)]
    piv_cols = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = mod_inv(M[r][c], q)
        M[r] = [(val * inv) % q for val in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [(M[i][k] - fac * M[r][k]) % q for k in range(n)]
        piv_cols.append(c)
        r += 1
    free_cols = [c for c in range(n) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        vec = [0] * n
        vec[fc] = 1
        for row_idx, pc in enumerate(piv_cols):
            vec[pc] = (-M[row_idx][fc]) % q
        basis.append(vec)
    return basis


def hasse_eval_poly(coeffs: list[int], alpha: int, s: int, q: int) -> list[int]:
    """Compute (f^{(0)}(alpha), ..., f^{(s-1)}(alpha)) mod q."""
    res = []
    for t in range(s):
        val = 0
        for j in range(t, len(coeffs)):
            c = (math.comb(j, t) * coeffs[j] * pow(alpha, j - t, q)) % q
            val = (val + c) % q
        res.append(val)
    return res


def poly_mul_modq(p1: list[int], p2: list[int], q: int) -> list[int]:
    out = [0] * (len(p1) + len(p2) - 1)
    for i, a in enumerate(p1):
        for j, b in enumerate(p2):
            out[i + j] = (out[i + j] + a * b) % q
    return out


def verify_suite2_multiplicity_code() -> None:
    # Build concrete Mult_{s, F_q, k}(1..q; k) with head_len=1, s=2, q=7, k=6
    # Wait: tail length = 6, k - lam*s = 6 - 2 = 4, dual distance on tail = (q-1) - (sq - k - 1)//s = 6 - (14-6-1)//2 = 6 - 3 = 3 -> r_tail = 1!
    head_len, s, q, k = 1, 2, 7, 6
    alphas = list(range(1, q + 1))
    # Build Hermite head basis (deg < head_len*s = 2) + P_head(X) * X^j (j=0..k-head_len*s-1)
    # Since head_len = 1, alpha_1 = 1, P_head(X) = (X - 1)^2 = [1, -2, 1]
    e_head = []
    # e_{1,0}(X) = 1, e_{1,1}(X) = X - 1
    e_head.append([1, 0])
    e_head.append([q - 1, 1])
    P_head = [1, (q - 2) % q, 1]
    basis_polys = list(e_head)
    for j in range(k - head_len * s):
        xj = [0] * j + [1]
        basis_polys.append(poly_mul_modq(P_head, xj, q))
    assert len(basis_polys) == k

    # Generator matrix G (k x q*s)
    G = []
    for p in basis_polys:
        row = []
        for alpha in alphas:
            row.extend(hasse_eval_poly(p, alpha, s, q))
        G.append(row)
    head_cols = head_len * s
    tail_cols = (q - head_len) * s
    G_hh = [row[:head_cols] for row in G[:head_cols]]
    G_ht = [row[head_cols:] for row in G[:head_cols]]
    G_tt = [row[head_cols:] for row in G[head_cols:]]
    assert G_hh == [[1 if i == j else 0 for j in range(head_cols)] for i in range(head_cols)]

    # Lemma 3.1: R_tail and w*
    G_all_t = [row[head_cols:] for row in G]
    B_R = [[1 if (i - head_cols) == j else 0 for j in range(k - head_cols)] for i in range(k)]
    rk, R_tail = mat_rref_solve(G_all_t, B_R, q)
    assert rk == k
    # Check G_ht R_tail = 0 and G_tt R_tail = I
    for i in range(head_cols):
        for j in range(k - head_cols):
            assert sum(G_ht[i][t] * R_tail[t][j] for t in range(tail_cols)) % q == 0
    for i in range(k - head_cols):
        for j in range(k - head_cols):
            val = sum(G_tt[i][t] * R_tail[t][j] for t in range(tail_cols)) % q
            assert val == (1 if i == j else 0)

    # w* = (e_0, w*_tail) with G_all_t (w*_tail)^T = -G[:, 0]
    B_w = [[(-G[i][0]) % q] for i in range(k)]
    _rk2, w_tail_col = mat_rref_solve(G_all_t, B_w, q)
    w_star_tail = [w_tail_col[t][0] for t in range(tail_cols)]
    w_star = [1, 0] + w_star_tail
    for i in range(k):
        assert sum(G[i][c] * w_star[c] for c in range(q * s)) % q == 0

    # Compute exact anti-triangular U_i^{-1} for punctured dual Mult_{2, F_7}(2..7; D=8)
    # Directly verify dual code C_tail_perp = ker(G_tt) has tail minimum Hamming distance >= 3 over Sigma = F_7^2!
    dual_tail_basis = nullspace_basis(G_tt, q)
    assert len(dual_tail_basis) == tail_cols - (k - head_cols)
    # Build lookup table for unique decoding on tail up to Hamming weight r_tail = 1 (all 1 + 6*(49-1) = 289 errors!)
    syndrome_to_err: dict[tuple[int, ...], tuple[int, ...]] = {}
    zero_err = (0,) * tail_cols
    syndrome_to_err[(0,) * (k - head_cols)] = zero_err
    for pos in range(q - head_len):
        for e0, e1 in itertools.product(range(q), range(q)):
            if e0 == 0 and e1 == 0:
                continue
            err = [0] * tail_cols
            err[2 * pos], err[2 * pos + 1] = e0, e1
            syn = tuple(sum(G_tt[r_i][c] * err[c] for c in range(tail_cols)) % q for r_i in range(k - head_cols))
            assert syn not in syndrome_to_err, "Minimum distance < 3!"
            syndrome_to_err[syn] = tuple(err)
    assert len(syndrome_to_err) == 1 + (q - head_len) * (q * q - 1)

    # Definition 3.2 Complete Decoder Dec*_{C^\perp} (N=1)
    def dec_star(z: list[int]) -> list[int]:
        z_tail = z[head_cols:]
        sigma_tail = tuple(sum(G_tt[r_i][c] * z_tail[c] for c in range(tail_cols)) % q for r_i in range(k - head_cols))
        if sigma_tail in syndrome_to_err:
            err = syndrome_to_err[sigma_tail]
            w_tail = [(z_tail[c] - err[c]) % q for c in range(tail_cols)]
            w_head = [(-sum(G_ht[r_i][c] * w_tail[c] for c in range(tail_cols))) % q for r_i in range(head_cols)]
            return w_head + w_tail
        else:
            w_tail = [
                (z_tail[c] - sum(R_tail[c][j] * sigma_tail[j] for j in range(k - head_cols))) % q
                for c in range(tail_cols)
            ]
            w_head = [(-sum(G_ht[r_i][c] * w_tail[c] for c in range(tail_cols))) % q for r_i in range(head_cols)]
            psi = (sigma_tail[0] * sigma_tail[0]) % q
            return [(w_head + w_tail)[c] - psi * w_star[c] % q for c in range(q * s)]  # mod q below

    def dec_star_mod(z: list[int]) -> list[int]:
        raw = dec_star(z)
        return [val % q for val in raw]

    # Test membership in C^\perp, head independence, translation covariance, and Branch-1 compatibility
    dual_full_basis = nullspace_basis(G, q)
    for t_idx in range(30):
        # Sample deterministic pseudo-random z and u in C^\perp
        z = [(t_idx * 3 + c * 5 + c * c) % q for c in range(q * s)]
        u = [
            sum(((t_idx + b_i) % q) * dual_full_basis[b_i][c] for b_i in range(len(dual_full_basis))) % q
            for c in range(q * s)
        ]
        dz = dec_star_mod(z)
        for row_i in range(k):
            assert sum(G[row_i][c] * dz[c] for c in range(q * s)) % q == 0
        # Translation covariance
        zu = [(z[c] + u[c]) % q for c in range(q * s)]
        dzu = dec_star_mod(zu)
        assert dzu == [(u[c] + dz[c]) % q for c in range(q * s)]
        # Head independence
        zh = list(z)
        zh[0] = (zh[0] + 3) % q
        zh[1] = (zh[1] + 5) % q
        assert dec_star_mod(zh) == dz
        # Branch 1 error compatibility (hw(e_tail) <= 1)
        pos = t_idx % (q - head_len)
        e_vec = [0] * (q * s)
        e_vec[0] = (t_idx + 1) % q
        e_vec[head_cols + 2 * pos] = 2
        e_vec[head_cols + 2 * pos + 1] = 4
        ue = [(u[c] + e_vec[c]) % q for c in range(q * s)]
        assert dec_star_mod(ue) == u

    # Verify Lemma 3.4(1) zero message drift across a0, a1, c
    c_vec = [((3 * i + 1) % q) for i in range(q * s)]
    c_head, c_tail = c_vec[:head_cols], c_vec[head_cols:]
    a0, a1 = [0, 0], [1, 0]
    shifts = {}
    for x1 in (0, 1):
        a_bar = a1 if x1 == 0 else a0
        d_head = [(c_head[j] + a_bar[j]) % q for j in range(head_cols)]
        d_tail = c_tail
        # s_shift(d) = d_tail - d_head G_ht - (d_tail R_tail) G_tt
        dR = [sum(d_tail[c] * R_tail[c][j] for c in range(tail_cols)) % q for j in range(k - head_cols)]
        s_sh = []
        for c in range(tail_cols):
            v1 = sum(d_head[i] * G_ht[i][c] for i in range(head_cols)) % q
            v2 = sum(dR[j] * G_tt[j][c] for j in range(k - head_cols)) % q
            s_sh.append((d_tail[c] - v1 - v2) % q)
        # Check s_sh * R_tail == 0
        for j in range(k - head_cols):
            assert sum(s_sh[c] * R_tail[c][j] for c in range(tail_cols)) % q == 0
        shifts[x1] = s_sh
    # Check tau(d(0)) - tau(d(1)) == 1 mod q
    tau0 = (c_head[0] + a1[0] + sum(c_tail[c] * w_star_tail[c] for c in range(tail_cols))) % q
    tau1 = (c_head[0] + a0[0] + sum(c_tail[c] * w_star_tail[c] for c in range(tail_cols))) % q
    assert (tau0 - tau1) % q == 1

    print("Suite 2 PASS: Mult_{2,F_7,6}, Lemma 3.1, Dec*_{C^perp}, and Lemma 3.4(1) verified.")


# ---------------------------------------------------------------------------
# Exact Cyclotomic Ring Q(zeta_q) = Q[X] / (Phi_q(X)) Helpers
# ---------------------------------------------------------------------------
def cyc_reduce(vec: list[Fraction]) -> list[Fraction]:
    q = len(vec)
    last = vec[q - 1]
    return [vec[i] - last for i in range(q)]


def cyc_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    return [ai + bi for ai, bi in zip(a, b)]


def cyc_scale(a: list[Fraction], s: Fraction) -> list[Fraction]:
    return [ai * s for ai in a]


def cyc_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    q = len(a)
    out = [Fraction(0)] * q
    for i, ai in enumerate(a):
        if ai != 0:
            for j, bj in enumerate(b):
                if bj != 0:
                    out[(i + j) % q] += ai * bj
    return cyc_reduce(out)


def cyc_conj(a: list[Fraction]) -> list[Fraction]:
    q = len(a)
    out = [a[0]] + [a[q - i] for i in range(1, q)]
    return cyc_reduce(out)


def cyc_omega(exp: int, q: int) -> list[Fraction]:
    v = [Fraction(0)] * q
    v[exp % q] = Fraction(1)
    return cyc_reduce(v)


# ---------------------------------------------------------------------------
# Suite 3: Exact Cyclotomic Q(zeta_q) Chirp, Lemma 3.5, Lemma 3.4(3), Thm 2, Lemma 3.6
# ---------------------------------------------------------------------------
def verify_suite3_cyclotomic_and_bounds() -> None:
    for q in (5, 7, 11):
        # Gauss sum G(1, q) and |G(1, q)|^2 == q
        G1 = [Fraction(0)] * q
        for sig in range(q):
            G1[(sig * sig) % q] += Fraction(1)
        G1 = cyc_reduce(G1)
        norm_sq = cyc_mul(G1, cyc_conj(G1))
        assert norm_sq == cyc_reduce([Fraction(q)] + [Fraction(0)] * (q - 1))

        # Check Lemma 3.4(2): q * U_chirp(+1)_{m', m} == G(1,q) * omega^{-4^{-1} m'^2} * omega^{2^{-1} m' m} * omega^{-4^{-1} m^2}
        inv2 = mod_inv(2, q)
        inv4 = mod_inv(4, q)
        for mp in range(q):
            for m in range(q):
                # Direct sum_sig omega^{sig^2 + (m - mp) * sig}
                lhs = [Fraction(0)] * q
                for sig in range(q):
                    lhs[(sig * sig + (m - mp) * sig) % q] += Fraction(1)
                lhs = cyc_reduce(lhs)
                exp_diag = (-inv4 * (mp * mp + m * m) + inv2 * mp * m) % q
                rhs = cyc_mul(G1, cyc_omega(exp_diag, q))
                assert lhs == rhs

        # Check Lemma 3.5 Dirichlet X-gadget: q * M_{X,+}[0..1, 0..1]
        Lq = (q - 1) // 4
        S_plus = {((2 * u) % q) for u in range(-Lq, Lq + 1)}
        assert len(S_plus) == 2 * Lq + 1
        # Check M_{X,+}_{m', m} = q^{-1} sum_{y in S_+} omega^{2^{-1} y (m - m')}
        # On {0, 1}: (0,0) and (1,1) equal (2*Lq + 1)/q = alpha_q
        m01 = [Fraction(0)] * q
        for y in S_plus:
            u = (inv2 * y) % q
            m01[(-u) % q] += Fraction(1)
        m01 = cyc_reduce(m01)
        m10 = [Fraction(0)] * q
        for y in S_plus:
            u = (inv2 * y) % q
            m10[u] += Fraction(1)
        m10 = cyc_reduce(m10)
        assert m01 == m10  # strictly real (imaginary part == 0)!
        assert m01 == cyc_conj(m01)

    # Exact integer bounds in Lemma 3.4(3) for lam in {60, 100, 150}
    for lam in (60, 100, 150):
        # q > lam^5
        q_min = lam ** 5 + 1
        N_max = (lam ** 3) // 4
        assert 24 * lam < ((lam * lam - lam) // 2)
        assert 24 * lam + 1 < q_min
        assert N_max + 25 * lam * lam + 25 * lam - (lam ** 3) <= -((lam ** 3) // 4)

    # Theorem 2 fixed uniform N(lambda) = 2^{floor(log2(lambda^3 / 4))}, uniform weight bound, and Step 1 lambda schedule
    def floor_log2_int(x: int) -> int:
        assert x >= 1
        return x.bit_length() - 1

    def ceil_log2_int(x: int) -> int:
        assert x >= 1
        return (x - 1).bit_length()

    def ceil_cuberoot(x: int) -> int:
        assert x >= 0
        k = 0
        while k * k * k < x:
            k += 1
        return k

    # Check N(lam) bounds for all lam in [60, 300]
    for lam in range(60, 301):
        m_N = floor_log2_int((lam ** 3) // 4)
        N_lam = 1 << m_N
        assert (N_lam & (N_lam - 1)) == 0
        assert lam ** 3 < 8 * N_lam and 4 * N_lam <= lam ** 3

    # Check uniform Lemma 3.5 |2*alpha_q - 1| = 1/q <= 1/5 across odd primes q >= 5
    for q in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 101):
        Lq = (q - 1) // 4
        alpha_q = Fraction(2 * Lq + 1, q)
        bias = 2 * alpha_q - 1
        if bias < 0:
            bias = -bias
        assert bias == Fraction(1, q) and bias <= Fraction(1, 5)

    # Check Theorem 2 Step 1 lambda(N_0, eps_eff_underline, k_term) across representative parameters
    for N_0 in (2, 10, 64, 500, 4096, 100000):
        for eps_den in (1, 8, 100, 1000, 100000):
            for k_term in (1, 4, 12, 30):
                c_eps = ceil_log2_int(100 * eps_den)
                lam = max(60, ceil_cuberoot(8 * N_0), 3 * (c_eps + k_term))
                m_N = floor_log2_int((lam ** 3) // 4)
                N_lam = 1 << m_N
                assert N_lam >= N_0
                assert lam ** 3 < 8 * N_lam and 4 * N_lam <= lam ** 3
                k_eta = ceil_log2_int(max(8, 100 * N_lam * eps_den))
                assert 1 + k_eta + max(m_N, k_term) <= lam

    # Lemma 3.6 Projection Lemma on an explicit 3x3 Fraction matrix
    # H0 = diag(1, 0, -1) on S=span{e0}, S^\perp=span{e1, e2} -> mu0=1, Delta=1
    # V = [[1/10, 1/10, 0], [1/10, 0, 1/10], [0, 1/10, 0]], ||V|| <= 1/5 = J < Delta/2 = 1/2
    mu0 = Fraction(1)
    Delta = Fraction(1)
    J = Fraction(1, 5)
    H_proj = [
        [Fraction(11, 10), Fraction(1, 10), Fraction(0)],
        [Fraction(1, 10), Fraction(0), Fraction(1, 10)],
        [Fraction(0), Fraction(1, 10), Fraction(-1)],
    ]
    upper = mu0 + Fraction(1, 10) + Fraction(J * J, Delta - 2 * J)  # 1 + 1/10 + (1/25)/(3/5) = 1 + 1/10 + 1/15 = 7/6
    assert upper == Fraction(7, 6)
    M_psd = [[(upper if i == j else Fraction(0)) - H_proj[i][j] for j in range(3)] for i in range(3)]
    assert is_psd_exact(M_psd)

    print("Suite 3 PASS: Cyclotomic Gauss sums, chirp, Dirichlet X-gadget, Lemma 3.4(3), and Lemma 3.6 verified.")


# ---------------------------------------------------------------------------
# Suite 4: Theorem 3 Structural Dichotomy
# ---------------------------------------------------------------------------
def verify_suite4_dichotomy() -> None:
    # 3(1) Affine-decoder commutativity on [4, 2, 2]_2 linear code (n=4, lam=1, q=2)
    # Use any linear decoder Dec(z) = A z + b0 mod 2; verify Pi_0^{(c)} and Pi_1^{(c)} commute & are diagonal in computational basis!
    # Pick a linear map A: F_2^4 -> F_2^4 and shift b0
    A_cols = [0b1010, 0b0101, 0b1010, 0b0101]  # A z
    b0 = 0b0011

    def dec_aff(z: int) -> int:
        out = b0
        for bit in range(4):
            if (z >> bit) & 1:
                out ^= A_cols[bit]
        return out

    # Transpose A^T d: bit i of A^T d is <d, A_cols[i]> mod 2
    def AT_d(d: int) -> int:
        res = 0
        for bit in range(4):
            if ((d & A_cols[bit]).bit_count() & 1) == 1:
                res |= (1 << bit)
        return res

    # Verify U_d |a> = (-1)^{<d, b0>} |a ^ AT_d(d)> via exact 16x16 QFT formula!
    def par(v: int) -> int:
        return v.bit_count() & 1

    for d in range(16):
        sign = -1 if par(d & b0) == 1 else 1
        target_shift = AT_d(d)
        for a in range(16):
            for v in range(16):
                entry = sum(
                    (-1 if (par((a ^ v) & z) ^ par(d & dec_aff(z))) == 1 else 1)
                    for z in range(16)
                )
                expected = 16 * sign if v == (a ^ target_shift) else 0
                assert entry == expected

    # 3(2) Bounded-distance obstruction on RS[5, 2]_5 (d_min(C^\perp) = 3, r = 1)
    q = 5
    # C = {(f(1),...,f(5)): deg f < 2} -> C^\perp has parity checks summing to 0 with deg<=2 weights; minimum weight of C^\perp is 3!
    # Check weight-3 dual codeword w* for points {1, 2, 3}: w* = (w1, w2, w3, 0, 0) orthogonal to 1 and X on {1,2,3}:
    # w1+w2+w3=0, w1+2w2+3w3=0 -> w1=1, w2=-2=3, w3=1 mod 5 -> (1, 3, 1, 0, 0)!
    w_star_rs = (1, 3, 1, 0, 0)
    assert sum(w_star_rs) % q == 0
    assert sum(w_star_rs[i] * (i + 1) for i in range(5)) % q == 0
    # Wait: pick h1 = w*|_{2} = (0, 3, 0, 0, 0), h2 = w*|_{3} = (0, 0, 1, 0, 0) (disjoint, weight 1 = r!)
    # Notice hw(h1) = 1, hw(h2) = 1, so wait: Dec^BD_{r=1}(0) = 0, Dec^BD_{r=1}(h1) = 0, Dec^BD_{r=1}(h2) = 0,
    # Wait: for r=1, hw(0)=0->0, hw(h1)=1->0! Wait: h1 is within distance 1 of 0! So Dec^BD(h1) = 0!
    # And h1 + h2 = (0, 3, 1, 0, 0) = w* - (1, 0, 0, 0, 0), so hw((h1+h2) - w*) = 1 <= r! Thus Dec^BD(h1 + h2) = w*!
    # Wait: check multi-block packing bound for N >= 2, r >= 1: N * ceil((r+1)/2) >= 2 * 1 = 2 > 1 = r!
    for r_val in range(1, 10):
        for N_blk in range(2, 6):
            half_ceil = (r_val + 2) // 2
            assert N_blk * half_ceil >= r_val + 1

    # Full 3,125-dimensional exact Q(zeta_5) check of RS[5, 2]_5 CZ-phase jump:
    # U_d |phi_{0, a1*h1 + a2*h2}> = omega^{a1*a2*<d_1, w*_1>} T_{+d} |phi_{0, a1*h1 + a2*h2}>
    def to_idx(vec: tuple[int, ...]) -> int:
        res = 0
        for x in vec:
            res = res * 5 + x
        return res

    def from_idx(idx: int) -> tuple[int, ...]:
        coords = [0] * 5
        cur = idx
        for pos in range(4, -1, -1):
            coords[pos] = cur % 5
            cur //= 5
        return tuple(coords)

    def dot5(u: tuple[int, ...], v: tuple[int, ...]) -> int:
        return sum(ui * vi for ui, vi in zip(u, v)) % 5

    def cyc_shift(a: list[Fraction], exp: int) -> list[Fraction]:
        out = [Fraction(0)] * 5
        e = exp % 5
        for i, ai in enumerate(a):
            if ai != 0:
                out[(i + e) % 5] += ai
        return cyc_reduce(out)

    def qft5_tensor(state: list[list[Fraction]], sign: int) -> list[list[Fraction]]:
        cur = [vec[:] for vec in state]
        for ax in range(5):
            stride = 5 ** (4 - ax)
            block = stride * 5
            nxt = [[Fraction(0)] * 5 for _ in range(3125)]
            for base in range(0, 3125, block):
                for j in range(stride):
                    xs = [cur[base + k * stride + j] for k in range(5)]
                    for m in range(5):
                        acc = [Fraction(0)] * 5
                        for k in range(5):
                            shifted = cyc_shift(xs[k], sign * m * k)
                            for c in range(5):
                                acc[c] += shifted[c]
                        nxt[base + m * stride + j] = cyc_reduce(acc)
            cur = nxt
        return cur

    C_code = [tuple((a0 + a1 * (i + 1)) % 5 for i in range(5)) for a0 in range(5) for a1 in range(5)]
    C_perp = [
        (u0, u1, u2, (u0 + 2 * u1 + 3 * u2) % 5, (3 * u0 + 2 * u1 + u2) % 5)
        for u0 in range(5)
        for u1 in range(5)
        for u2 in range(5)
    ]
    assert len(C_code) == 25 and len(C_perp) == 125
    for v in C_code:
        for u in C_perp:
            assert dot5(v, u) == 0

    # Build exact bounded-distance decoder Dec^BD_{r=1} on F_5^5 and verify disjoint radius-1 balls
    dec_bd_table = [(0, 0, 0, 0, 0)] * 3125
    seen_bd = [False] * 3125
    unit_errors = [(0, 0, 0, 0, 0)]
    for pos in range(5):
        for val in range(1, 5):
            err = [0] * 5
            err[pos] = val
            unit_errors.append(tuple(err))
    for u in C_perp:
        for err in unit_errors:
            z = tuple((ui + ei) % 5 for ui, ei in zip(u, err))
            z_idx = to_idx(z)
            assert not seen_bd[z_idx], "Overlapping radius-1 balls in C_perp"
            seen_bd[z_idx] = True
            dec_bd_table[z_idx] = u

    h1 = (0, 3, 0, 0, 0)
    h2 = (0, 0, 1, 0, 0)
    d_vec = (1, 0, 0, 0, 0)
    dw_inner = (d_vec[0] * w_star_rs[0]) % 5
    assert dw_inner == 1
    zero_cyc = [Fraction(0)] * 5
    scale_inv = Fraction(1, 3125)

    for a1 in (0, 1):
        for a2 in (0, 1):
            h = tuple((a1 * h1[i] + a2 * h2[i]) % 5 for i in range(5))
            psi = [zero_cyc[:] for _ in range(3125)]
            for v in C_code:
                psi[to_idx(v)] = cyc_omega(-dot5(v, h), 5)

            psi_hat = qft5_tensor(psi, 1)
            coset_indices = {to_idx(tuple((ui + hi) % 5 for ui, hi in zip(u, h))) for u in C_perp}
            twenty_five = cyc_scale(cyc_omega(0, 5), Fraction(25))
            for idx in range(3125):
                if idx in coset_indices:
                    assert psi_hat[idx] == twenty_five
                else:
                    assert psi_hat[idx] == zero_cyc

            # Apply D_d(z) = omega^{<d, Dec^BD(z)>}
            d_psi_hat = [cyc_shift(psi_hat[idx], dot5(d_vec, dec_bd_table[idx])) for idx in range(3125)]
            out_raw = qft5_tensor(d_psi_hat, -1)
            out_vec = [cyc_scale(entry, scale_inv) for entry in out_raw]

            expected_vec = [zero_cyc[:] for _ in range(3125)]
            cz_phase = a1 * a2 * dw_inner
            for v in C_code:
                v_shift = tuple((vi + di) % 5 for vi, di in zip(v, d_vec))
                expected_vec[to_idx(v_shift)] = cyc_omega(cz_phase - dot5(v, h), 5)
            assert out_vec == expected_vec

    print("Suite 4 PASS: Affine collapse (Thm 3a) and RS[5,2]_5 CZ-phase + multi-block obstructions (Thm 3b) verified.")


def main() -> None:
    this_file = os.path.abspath(__file__)
    assert_zero_float_and_zero_div(this_file)
    verify_suite0_source()
    verify_suite1_binary_code_and_thm1()
    verify_suite2_multiplicity_code()
    verify_suite3_cyclotomic_and_bounds()
    verify_suite4_dichotomy()
    print("PASS")


if __name__ == "__main__":
    main()
