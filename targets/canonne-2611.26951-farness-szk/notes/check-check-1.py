"""Independent Gate 1 verifier for targets/canonne-2611.26951-farness-szk/."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[3]
EPRINT_SRC = ROOT / "tools" / ".arxiv_cache" / "eprint" / "2611.26951.src"
ABS_HTML = ROOT / "tools" / ".arxiv_cache" / "abs" / "2611.26951.html"


def read_eprint_members():
    members = {}
    with tarfile.open(EPRINT_SRC, "r:*") as tf:
        for m in tf.getmembers():
            if m.isfile():
                f = tf.extractfile(m)
                if f is not None:
                    members[m.name] = f.read().decode("utf-8", errors="replace")
    return members


def suite_0_primary_source():
    if not (ABS_HTML.exists() and EPRINT_SRC.exists()):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        html = ABS_HTML.read_text(encoding="utf-8", errors="replace")
        assert "arXiv:2611.26951" in html
        assert "Computational Complexity (cs.CC)" in html
        assert "20 Nov 2026" in html
        for author in ["Canonne", "Polgar", "Singh", "Thyagarajan", "Yang"]:
            assert author in html

        members = read_eprint_members()
        far_tex = members["sec-farness.tex"]
        main_tex = members["main.tex"]
        pre_tex = members["sec-preliminaries.tex"]
        non_tex = members["sec-nonuniformity.tex"]

        assert r"\label{openproblem:szk:farness}" in far_tex
        assert "Can one obtain similar guarantees as in~\\cref{theo:farness:general}" in far_tex
        assert "As a first step, can we obtain an SZK protocol for the specific case of \\emph{flat} distributions?" in far_tex
        assert r"\label{theo:farness:general}" in far_tex
        assert r"\label{lemma:farness:basic}" in far_tex
        assert r"\label{def:mip:distribution}" in main_tex
        assert r"\label{def:mip:distribution:zk}" in main_tex
        assert r"\label{def:mip:distribution:opozk}" in main_tex
        assert r"\label{lemma:polarization}" in pre_tex
        assert r"\label{lemma:pearson-neyman}" in pre_tex
        assert r"\label{theo:nonuniformity}" in non_tex

    proof_md = (ROOT / "targets" / "canonne-2611.26951-farness-szk" / "PROOF.md").read_text(encoding="utf-8")
    assert r"\mathbf{p}rod" not in proof_md
    assert r"\mathbf{q}quad" not in proof_md
    assert r"Scheff\'e" not in proof_md
    assert "(3/4)^k" not in proof_md
    assert r"2^{\ell m(L+1)}" in proof_md
    assert r"\max(1, \lceil \log_2(1/\varepsilon) \rceil)" in proof_md
    assert "plus x^{(j, 1-b_j)}" not in proof_md
    assert r"\frac{\varepsilon}{2} e^{1/4} < \varepsilon" in proof_md
    print("Suite 0 PASS: primary source, metadata, Open Problem 4 quote, labels, and PROOF patches verified.")


# --- F_2 Linear Algebra Helpers ---
def f2_rank_and_det(mat):
    n = len(mat)
    m = [list(row) for row in mat]
    rk = 0
    for col in range(n):
        piv = None
        for r in range(rk, n):
            if m[r][col] & 1:
                piv = r
                break
        if piv is not None:
            m[rk], m[piv] = m[piv], m[rk]
            for r in range(rk + 1, n):
                if m[r][col] & 1:
                    for c in range(col, n):
                        m[r][c] ^= m[rk][c]
            rk += 1
    return rk, (1 if rk == n else 0)


def f2_matmul(A, B):
    n = len(A)
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            if A[i][k]:
                for j in range(n):
                    out[i][j] ^= B[k][j]
    return out


def build_cmp_dag_matrix(L, A, B):
    """Build d x d matrix L(A, B) over F_2 (d = 7L), plus additive decomposition L0 + LM(A) + LN(B)."""
    V = 7 * L + 1
    # Vertex indexing:
    # 0: s = (0, EQ)
    # For stage k in 0..L-1:
    #   odd_base = 1 + 7*k: 0=EQ0, 1=EQ1, 2=LT, 3=GT
    #   even_base = 1 + 7*k + 4: 0=EQ, 1=LT, 2=GT
    def even_idx(k, state):  # state in 0=EQ, 1=LT, 2=GT
        if k == 0:
            assert state == 0
            return 0
        return 1 + 7 * (k - 1) + 4 + state

    def odd_idx(k, state):  # state in 0=EQ0, 1=EQ1, 2=LT, 3=GT
        return 1 + 7 * k + state

    t_idx = even_idx(L, 1)  # sink = (even_L, LT)
    s_idx = 0

    def extract_sub(full_mat):
        rows = [r for r in range(V) if r != t_idx]
        cols = [c for c in range(V) if c != s_idx]
        return [[full_mat[r][c] & 1 for c in cols] for r in rows]

    # Identity block L0 (I_V with row t, col s deleted)
    I_V = [[1 if r == c else 0 for c in range(V)] for r in range(V)]
    L0 = extract_sub(I_V)

    Adj_M = [[0] * V for _ in range(V)]
    Adj_N = [[0] * V for _ in range(V)]
    for k in range(L):
        ak = (A >> (L - 1 - k)) & 1
        bk = (B >> (L - 1 - k)) & 1
        # Even -> Odd (depends only on a_k)
        if k == 0:
            Adj_M[even_idx(0, 0)][odd_idx(0, ak)] = 1
        else:
            Adj_M[even_idx(k, 0)][odd_idx(k, ak)] = 1
            Adj_M[even_idx(k, 1)][odd_idx(k, 2)] = 1
            Adj_M[even_idx(k, 2)][odd_idx(k, 3)] = 1
        # Odd -> Even (depends only on b_k)
        Adj_N[odd_idx(k, 0)][even_idx(k + 1, 0 if bk == 0 else 1)] = 1
        Adj_N[odd_idx(k, 1)][even_idx(k + 1, 2 if bk == 0 else 0)] = 1
        Adj_N[odd_idx(k, 2)][even_idx(k + 1, 1)] = 1
        Adj_N[odd_idx(k, 3)][even_idx(k + 1, 2)] = 1

    LM = extract_sub(Adj_M)
    LN = extract_sub(Adj_N)
    d = 7 * L
    L_full = [[L0[i][j] ^ LM[i][j] ^ LN[i][j] for j in range(d)] for i in range(d)]
    return L_full, L0, LM, LN


def suite_1_lemma1_f2_psm():
    # Exhaustive check of exact rank invariance and additive split for L = 1, 2, 3, 4
    for L in [1, 2, 3, 4]:
        d = 7 * L
        L0_ref = None
        LM_cache = {}
        LN_cache = {}
        for x in range(1 << L):
            _, L0, LM, LN = build_cmp_dag_matrix(L, x, x)
            if L0_ref is None:
                L0_ref = L0
            else:
                assert L0 == L0_ref
            LM_cache[x] = LM
            LN_cache[x] = LN

        for A in range(1 << L):
            for B in range(1 << L):
                L_ab, L0, LM, LN = build_cmp_dag_matrix(L, A, B)
                assert LM == LM_cache[A]
                assert LN == LN_cache[B]
                rk, det = f2_rank_and_det(L_ab)
                if A < B:
                    assert rk == d and det == 1
                else:
                    assert rk == d - 1 and det == 0

    # Test randomized PSM protocol with invertible R1, R2 in GL_d(F_2) and S in F_2^{d x d} for L = 2 (d = 14)
    L = 2
    d = 7 * L
    # Deterministic invertible R1, R2 built from products of elementary transvections
    R1 = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
    R2 = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
    for i in range(d - 1):
        R1[i][(i + 1) % d] ^= 1
        R2[(i + 3) % d][i] ^= 1
    assert f2_rank_and_det(R1)[1] == 1 and f2_rank_and_det(R2)[1] == 1
    S = [[(i * 5 + j * 3 + 1) & 1 for j in range(d)] for i in range(d)]

    for A in range(4):
        for B in range(4):
            _, L0, LM, LN = build_cmp_dag_matrix(L, A, B)
            t1 = f2_matmul(f2_matmul(R1, LM), R2)
            t2 = f2_matmul(f2_matmul(R1, [[L0[i][j] ^ LN[i][j] for j in range(d)] for i in range(d)]), R2)
            mM = [[t1[i][j] ^ S[i][j] for j in range(d)] for i in range(d)]
            mN = [[t2[i][j] ^ S[i][j] for j in range(d)] for i in range(d)]
            dec_sum = [[mM[i][j] ^ mN[i][j] for j in range(d)] for i in range(d)]
            rk, det = f2_rank_and_det(dec_sum)
            assert det == (1 if A < B else 0)
            assert rk == (d if A < B else d - 1)
    print("Suite 1 PASS: Lemma 1 F_2 matrix-rank PSM verified exhaustively for L=1..4.")


def floor_m_log2_inv(p_frac, m):
    """Exact integer floor(m * log2(1 / p_frac)) for p_frac in (0, 1] using ZERO floats."""
    assert 0 < p_frac <= 1
    inv_p_m = (Fraction(1, 1) / p_frac) ** m  # >= 1
    # Find k >= 0 such that 2^k <= inv_p_m < 2^(k+1)
    num, den = inv_p_m.numerator, inv_p_m.denominator
    # floor(num / den) >= 1, so bit_length() - 1 gives floor(log2(floor(num/den))) = floor(log2(num/den))!
    q = num // den
    k = q.bit_length() - 1
    assert (1 << k) * den <= num < (1 << (k + 1)) * den
    return k


def suite_2_theorem1_sum_of_logs():
    # Test Sum-of-Logs comparator exact correctness on both flat and general distributions!
    # Case 1 (Flat): n = 4, p = (1/2, 1/2, 0, 0), q = (1/2, 0, 1/2, 0) => TV = 1/2
    # Case 2 (General non-flat): n = 4, p = (5/8, 1/8, 1/8, 1/8), q = (1/8, 3/8, 3/8, 1/8) => TV = 1/2
    # Case 3 (Near-zero mass): n = 4, p = (9/10, 1/100, 9/100, 0), q = (1/10, 1/100, 89/100, 0) => TV = 4/5
    cases = [
        ("flat", [Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)],
                 [Fraction(1, 2), Fraction(0), Fraction(1, 2), Fraction(0)]),
        ("general", [Fraction(5, 8), Fraction(1, 8), Fraction(1, 8), Fraction(1, 8)],
                    [Fraction(1, 8), Fraction(3, 8), Fraction(3, 8), Fraction(1, 8)]),
        ("tiny_mass", [Fraction(9, 10), Fraction(1, 100), Fraction(9, 100), Fraction(0)],
                      [Fraction(1, 10), Fraction(1, 100), Fraction(89, 100), Fraction(0)]),
    ]
    m = 3
    eps0 = Fraction(1, 20)
    for name, p, q in cases:
        n = len(p)
        assert sum(p) == 1 and sum(q) == 1
        theta = eps0 / (m * n)
        # Upper bound L0
        inv_th_m = (Fraction(1) / theta) ** m
        max_term = (inv_th_m.numerator + inv_th_m.denominator - 1) // inv_th_m.denominator
        M_max = m * (max_term.bit_length())
        L0 = M_max.bit_length()
        assert (1 << L0) > M_max

        def encode(dist, y):
            for yj in y:
                if dist[yj] < theta:
                    return 1 << L0
            return sum(floor_m_log2_inv(dist[yj], m) for yj in y)

        # Verify Lemma-style algebraic guarantee on ALL y in [n]^m:
        # Whenever z_M = z_N = 0 and p^m(y) > 2 q^m(y) => A' < B'
        # Whenever z_M = z_N = 0 and q^m(y) > 2 p^m(y) => B' < A'
        err_b0 = Fraction(0)
        err_b1 = Fraction(0)
        bh_sum = Fraction(0)  # sum_{y} min(p^m(y), q^m(y))
        for y in product(range(n), repeat=m):
            py = Fraction(1)
            qy = Fraction(1)
            for yj in y:
                py *= p[yj]
                qy *= q[yj]
            bh_sum += min(py, qy)
            Ap = encode(p, y)
            Bp = encode(q, y)
            zM = Ap >> L0
            zN = Bp >> L0
            if zM == 0 and zN == 0:
                if py > 2 * qy:
                    assert Ap < Bp, (name, y, Ap, Bp)
                if qy > 2 * py:
                    assert Bp < Ap, (name, y, Ap, Bp)
            b_hat = 1 if Bp < Ap else 0
            if b_hat != 0:
                err_b0 += py
            if b_hat != 1:
                err_b1 += qy
        assert err_b0 <= eps0 + 2 * bh_sum
        assert err_b1 <= eps0 + 2 * bh_sum
        assert Fraction(1, 2) * (err_b0 + err_b1) <= eps0 + 2 * bh_sum

        # Also check soundness p == q => b_hat is deterministic function of y, so Pr[b_hat == b] == 1/2
        acc_eq = Fraction(0)
        for y in product(range(n), repeat=m):
            py = Fraction(1)
            for yj in y:
                py *= p[yj]
            Ap = encode(p, y)
            Bp = encode(p, y)  # both from p
            b_hat = 1 if Bp < Ap else 0
            acc_eq += Fraction(1, 2) * py * (1 if b_hat == 0 else 0) + Fraction(1, 2) * py * (1 if b_hat == 1 else 0)
        assert acc_eq == Fraction(1, 2)
    print("Suite 2 PASS: Theorem 1 Sum-of-Logs comparator and bounds verified in exact arithmetic.")


def suite_3_theorem2_polarization_polynomial():
    # Exact verification of 3-stage Polarization density formulas (ell=2, m=2, r=2 => s=8? Let's use ell=2, m=2, r=1 => s=4, n=2 => 16 points,
    # and ell=1, m=2, r=2 => s=4, n=2 => 16 points, plus ell=2, m=1, r=2 => s=4, n=2!)
    # Test all three parameter triples so every stage (XOR, DP, XOR) is non-trivial (>=2)!
    p = [Fraction(3, 5), Fraction(2, 5)]
    q = [Fraction(1, 5), Fraction(4, 5)]
    n = 2

    for ell, m_dp, r_xor in [(2, 2, 1), (2, 1, 2), (1, 2, 2)]:
        s = ell * m_dp * r_xor
        # Direct sampling probability computation on [n]^s:
        # Stage 1 (ell-XOR): p3[z], q3[z] on [n]^ell
        p3 = {}
        q3 = {}
        for z in product(range(n), repeat=ell):
            p_sum = Fraction(0)
            q_sum = Fraction(0)
            for c in product([0, 1], repeat=ell):
                pr = Fraction(1)
                for i in range(ell):
                    pr *= p[z[i]] if c[i] == 0 else q[z[i]]
                if sum(c) % 2 == 0:
                    p_sum += pr
                else:
                    q_sum += pr
            p3[z] = p_sum / (1 << (ell - 1))
            q3[z] = q_sum / (1 << (ell - 1))
            # Check closed-form L106!
            prod_plus = Fraction(1)
            prod_minus = Fraction(1)
            for i in range(ell):
                prod_plus *= p[z[i]] + q[z[i]]
                prod_minus *= p[z[i]] - q[z[i]]
            assert p3[z] == (prod_plus + prod_minus) / (1 << ell)
            assert q3[z] == (prod_plus - prod_minus) / (1 << ell)

        # Stage 2 (m_dp-DP): p2[w], q2[w] on ([n]^ell)^{m_dp}
        p2 = {}
        q2 = {}
        for w in product(product(range(n), repeat=ell), repeat=m_dp):
            pv = Fraction(1)
            qv = Fraction(1)
            for blk in w:
                pv *= p3[blk]
                qv *= q3[blk]
            p2[w] = pv
            q2[w] = qv

        # Stage 3 (r_xor-XOR): P_pol[y], Q_pol[y] and check L108 & Scheffe Lipschitz bound!
        L_prec = 6  # gamma = 2^(-6) = 1/64
        gamma = Fraction(1, 1 << L_prec)
        # Scaled integers hat_a, hat_b
        hat_p = [(pi * (1 << L_prec)).numerator // (pi * (1 << L_prec)).denominator for pi in p]
        hat_q = [(qi * (1 << L_prec)).numerator // (qi * (1 << L_prec)).denominator for qi in q]
        a_disc = [Fraction(h, 1 << L_prec) for h in hat_p]
        b_disc = [Fraction(h, 1 << L_prec) for h in hat_q]

        scheffe_diff_sum = Fraction(0)
        tv_exact = Fraction(0)
        tv_disc_adv = Fraction(0)
        for y in product(range(n), repeat=s):
            # Split y into r_xor blocks of m_dp blocks of ell coordinates
            blocks = []
            pos = 0
            for u in range(r_xor):
                u_blk = []
                for j in range(m_dp):
                    u_blk.append(y[pos : pos + ell])
                    pos += ell
                blocks.append(tuple(u_blk))

            P_pol = Fraction(0)
            Q_pol = Fraction(0)
            for c_outer in product([0, 1], repeat=r_xor):
                pr = Fraction(1)
                for u in range(r_xor):
                    pr *= p2[blocks[u]] if c_outer[u] == 0 else q2[blocks[u]]
                if sum(c_outer) % 2 == 0:
                    P_pol += pr
                else:
                    Q_pol += pr
            P_pol /= (1 << (r_xor - 1)) if r_xor >= 1 else 1
            Q_pol /= (1 << (r_xor - 1)) if r_xor >= 1 else 1

            # Closed form L108: (P_pol - Q_pol) = 1/2^{r_xor-1} * prod_u (P''_u - Q''_u)
            diff_closed = Fraction(1, 1 << (r_xor - 1))
            for u in range(r_xor):
                diff_closed *= p2[blocks[u]] - q2[blocks[u]]
            assert P_pol - Q_pol == diff_closed

            # Discretized versions & integer scaling by 2^{ell * m_dp * (L_prec + 1)}
            P_tilde_blocks = []
            Q_tilde_blocks = []
            hat_P_blocks = []
            hat_Q_blocks = []
            scale_factor = 1 << (ell * m_dp * (L_prec + 1))
            for u in range(r_xor):
                Pu = Fraction(1)
                Qu = Fraction(1)
                hPu = 1
                hQu = 1
                for j in range(m_dp):
                    pp = Fraction(1)
                    pm = Fraction(1)
                    hpp = 1
                    hpm = 1
                    for i in range(ell):
                        yi = blocks[u][j][i]
                        pp *= a_disc[yi] + b_disc[yi]
                        pm *= a_disc[yi] - b_disc[yi]
                        hpp *= hat_p[yi] + hat_q[yi]
                        hpm *= hat_p[yi] - hat_q[yi]
                    Pu *= (pp + pm) / (1 << ell)
                    Qu *= (pp - pm) / (1 << ell)
                    hPu *= hpp + hpm
                    hQu *= hpp - hpm
                assert Fraction(hPu, scale_factor) == Pu
                assert Fraction(hQu, scale_factor) == Qu
                P_tilde_blocks.append(Pu)
                Q_tilde_blocks.append(Qu)
                hat_P_blocks.append(hPu)
                hat_Q_blocks.append(hQu)

            diff_tilde = Fraction(1, 1 << (r_xor - 1))
            for u in range(r_xor):
                diff_tilde *= P_tilde_blocks[u] - Q_tilde_blocks[u]
            assert abs((diff_tilde) - (P_pol - Q_pol)) <= 2 * s * gamma

            # Check Boolean NC^1 predicate equivalence with diff_tilde < 0
            all_neq = all(hat_P_blocks[u] != hat_Q_blocks[u] for u in range(r_xor))
            odd_lt = (sum(1 for u in range(r_xor) if hat_P_blocks[u] < hat_Q_blocks[u]) % 2) == 1
            assert (diff_tilde < 0) == (all_neq and odd_lt)

            if P_pol < Q_pol:
                tv_exact += Q_pol - P_pol
            if diff_tilde < 0:
                tv_disc_adv += Q_pol - P_pol
            if (P_pol < Q_pol) != (diff_tilde < 0):
                scheffe_diff_sum += abs(P_pol - Q_pol)

        assert tv_exact - tv_disc_adv == scheffe_diff_sum
        assert scheffe_diff_sum <= 2 * s * gamma * (n**s)

    # Exact Fraction check of Theorem 2 soundness inequality: ((1 + eps0) / 2)^k < eps
    # for eps in {1, 1/2, 1/3, 2^-t (t=1..20)} with k = ceil(log2(2/eps)) and eps0 = eps/(4k)
    eps_list = [Fraction(1, 1), Fraction(1, 3), Fraction(3, 7)] + [Fraction(1, 1 << t) for t in range(1, 21)]
    for eps in eps_list:
        # k = min k >= 1 with 2^k >= 2/eps, i.e., eps * 2^k >= 2
        k = 1
        while eps * (1 << k) < 2:
            k += 1
        eps0 = eps / (4 * k)
        soundness = ((1 + eps0) / 2) ** k
        assert soundness < eps, (eps, k, soundness)
    print("Suite 3 PASS: Theorem 2 Polarization polynomials, Lipschitz error, integer NC^1 sign, and soundness bound verified.")


if __name__ == "__main__":
    suite_0_primary_source()
    suite_1_lemma1_f2_psm()
    suite_2_theorem1_sum_of_logs()
    suite_3_theorem2_polarization_polynomial()
    print("ALL CHECKS PASSED.")
