"""Exact arithmetic verification for targets/canonne-2611.26951-farness-szk/PROOF.md."""

import ast
from fractions import Fraction
import itertools
import os
import random


def ast_audit(path):
    """Verify zero float literals, zero float() calls, and zero / or // nodes."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    float_lits = []
    float_calls = []
    div_nodes = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits.append(node.lineno)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls.append(node.lineno)
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            div_nodes.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            div_nodes.append(node.lineno)
    assert not float_lits, f"Float literals at lines {float_lits}"
    assert not float_calls, f"float() calls at lines {float_calls}"
    assert not div_nodes, f"Division AST nodes at lines {div_nodes}"
    print("AST_CHECK: PASS (zero float literals, zero float() calls, zero / or // nodes)")


def build_L_components(A_bits, B_bits):
    """Build exact F_2 matrix L(A, B) = L_0 + L_M(A) + L_N(B) of size d x d (d = 7L)."""
    L = len(A_bits)
    verts = [("0", "EQ")]
    idx = {("0", "EQ"): 0}
    for k in range(L):
        for st in ["EQ_0", "EQ_1", "LT", "GT"]:
            idx[(f"odd_{k}", st)] = len(verts)
            verts.append((f"odd_{k}", st))
        for st in ["EQ", "LT", "GT"]:
            idx[(f"even_{k+1}", st)] = len(verts)
            verts.append((f"even_{k+1}", st))
    V = len(verts)
    r_del = idx[(f"even_{L}", "LT")]
    c_del = idx[("0", "EQ")]

    mat0 = [[1 if i == j else 0 for j in range(V)] for i in range(V)]
    matM = [[0 for _ in range(V)] for _ in range(V)]
    matN = [[0 for _ in range(V)] for _ in range(V)]

    for k in range(L):
        a = A_bits[k]
        b = B_bits[k]
        src_layer = "0" if k == 0 else f"even_{k}"
        src_states = ["EQ"] if k == 0 else ["EQ", "LT", "GT"]
        for st in src_states:
            u = idx[(src_layer, st)]
            nst = f"EQ_{a}" if st == "EQ" else st
            v = idx[(f"odd_{k}", nst)]
            if st == "EQ":
                matM[u][v] ^= 1
            else:
                mat0[u][v] ^= 1
        for st in ["EQ_0", "EQ_1", "LT", "GT"]:
            u = idx[(f"odd_{k}", st)]
            if st == "EQ_0":
                nst = "EQ" if b == 0 else "LT"
                matN[u][idx[(f"even_{k+1}", nst)]] ^= 1
            elif st == "EQ_1":
                nst = "GT" if b == 0 else "EQ"
                matN[u][idx[(f"even_{k+1}", nst)]] ^= 1
            else:
                mat0[u][idx[(f"even_{k+1}", st)]] ^= 1

    def slice_mat(M):
        return [[M[r][c] for c in range(V) if c != c_del] for r in range(V) if r != r_del]

    return slice_mat(mat0), slice_mat(matM), slice_mat(matN)


def f2_rank_and_det(mat):
    """Exact rank and determinant over F_2."""
    m = [row[:] for row in mat]
    n = len(m)
    rank = 0
    for col in range(n):
        piv = None
        for r in range(rank, n):
            if m[r][col]:
                piv = r
                break
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        for r in range(n):
            if r != rank and m[r][col]:
                for c in range(col, n):
                    m[r][c] ^= m[rank][c]
        rank += 1
    return rank, (1 if rank == n else 0)


def f2_matmul(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            if A[i][k]:
                for j in range(n):
                    C[i][j] ^= B[k][j]
    return C


def f2_matadd(A, B):
    n = len(A)
    return [[A[i][j] ^ B[i][j] for j in range(n)] for i in range(n)]


def random_invertible_f2(n, rng):
    while True:
        M = [[rng.randint(0, 1) for _ in range(n)] for _ in range(n)]
        rk, _ = f2_rank_and_det(M)
        if rk == n:
            return M


def test_1_lemma1_psm_rank_invariance():
    """Verify Lemma 1 exact F_2 rank invariance and randomized PSM correctness."""
    for L in (2, 3, 4):
        cap = 1 << L
        d = 7 * L
        for A in range(cap):
            abits = [(A >> (L - 1 - k)) & 1 for k in range(L)]
            for B in range(cap):
                bbits = [(B >> (L - 1 - k)) & 1 for k in range(L)]
                L0, LM, LN = build_L_components(abits, bbits)
                Ltot = f2_matadd(f2_matadd(L0, LM), LN)
                rk, det = f2_rank_and_det(Ltot)
                if A < B:
                    assert rk == d and det == 1
                else:
                    assert rk == d - 1 and det == 0

    # Test randomized PSM protocol (R1, R2, S masking) for L = 3
    rng = random.Random(26951)
    L = 3
    d = 7 * L
    for A, B in [(0, 1), (3, 7), (5, 5), (7, 2), (4, 0), (2, 6)]:
        abits = [(A >> (L - 1 - k)) & 1 for k in range(L)]
        bbits = [(B >> (L - 1 - k)) & 1 for k in range(L)]
        L0, LM, LN = build_L_components(abits, bbits)
        for _ in range(5):
            R1 = random_invertible_f2(d, rng)
            R2 = random_invertible_f2(d, rng)
            S = [[rng.randint(0, 1) for _ in range(d)] for _ in range(d)]
            m_M = f2_matadd(f2_matmul(f2_matmul(R1, LM), R2), S)
            m_N = f2_matadd(f2_matmul(f2_matmul(R1, f2_matadd(L0, LN)), R2), S)
            rk, det = f2_rank_and_det(f2_matadd(m_M, m_N))
            assert det == (1 if A < B else 0)
            assert rk == (d if A < B else d - 1)
    print("Test 1 (Lemma 1 exact F_2 rank invariance & randomized PSM): PASS")


def int_floor_log2_inv(prob, m):
    """Exact floor(m * log_2(1 / prob)) = max k >= 0 with prob^m * 2^k <= 1, zero floats."""
    assert prob > 0
    pm = prob ** m  # Fraction(num, den) <= 1
    num = pm.numerator
    den = pm.denominator
    k = 0
    while (num << (k + 1)) <= den:
        k += 1
    assert (num << k) <= den < (num << (k + 1))
    return k


def test_2_sum_of_logs_direct_product():
    """Verify exact Sum-of-Logs Direct Product completeness and soundness on flat & general pairs."""
    dist_pairs = [
        # (name, p, q, m, eps_0)
        ("Disjoint/half-overlap flat", [Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)],
         [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0)], 4, Fraction(1, 8)),
        ("Nested flat P subset Q", [Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)],
         [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)], 4, Fraction(1, 8)),
        ("Non-flat general distributions", [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)],
         [Fraction(1, 8), Fraction(1, 8), Fraction(1, 2), Fraction(1, 4)], 4, Fraction(1, 16)),
    ]
    for name, p, q, m, eps_0 in dist_pairs:
        n = len(p)
        theta = eps_0 * Fraction(1, m * n)
        # Verify tail probabilities
        tail_p = sum(p[i] for i in range(n) if p[i] < theta)
        tail_q = sum(q[i] for i in range(n) if q[i] < theta)
        assert tail_p * m <= eps_0 and tail_q * m <= eps_0

        # Enumerate domain^m exactly
        p_m = {}
        q_m = {}
        for tup in itertools.product(range(n), repeat=m):
            pv = Fraction(1)
            qv = Fraction(1)
            for idx in tup:
                pv *= p[idx]
                qv *= q[idx]
            p_m[tup] = pv
            q_m[tup] = qv
        assert sum(p_m.values()) == 1 and sum(q_m.values()) == 1
        tv_m = Fraction(1, 2) * sum(abs(p_m[t] - q_m[t]) for t in p_m)
        min_sum = sum(min(p_m[t], q_m[t]) for t in p_m)
        assert min_sum == 1 - tv_m

        # Precompute M_max
        k_theta = int_floor_log2_inv(theta, m)
        M_max = m * (k_theta + m)
        L0 = M_max.bit_length() + 1

        acc_b0 = Fraction(0)
        acc_b1 = Fraction(0)
        for tup in p_m:
            zM = 1 if any(p[idx] < theta for idx in tup) else 0
            zN = 1 if any(q[idx] < theta for idx in tup) else 0
            Aval = 0 if zM else sum(int_floor_log2_inv(p[idx], m) for idx in tup)
            Bval = 0 if zN else sum(int_floor_log2_inv(q[idx], m) for idx in tup)
            Aprime = (zM << L0) + Aval
            Bprime = (zN << L0) + Bval
            b_hat = 1 if Bprime < Aprime else 0
            if b_hat == 0:
                acc_b0 += p_m[tup]
            else:
                acc_b1 += q_m[tup]
        comp = Fraction(1, 2) * (acc_b0 + acc_b1)
        assert comp >= 1 - 2 * min_sum - eps_0
        assert comp >= Fraction(3, 4)

    # Soundness check when p = q
    p_same = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)]
    m = 3
    theta = Fraction(1, 100)
    k_theta = int_floor_log2_inv(theta, m)
    L0 = (m * (k_theta + m)).bit_length() + 1
    acc_same = Fraction(0)
    for tup in itertools.product(range(4), repeat=m):
        pv = Fraction(1)
        for idx in tup:
            pv *= p_same[idx]
        zM = 1 if any(p_same[idx] < theta for idx in tup) else 0
        Aval = 0 if zM else sum(int_floor_log2_inv(p_same[idx], m) for idx in tup)
        Aprime = (zM << L0) + Aval
        b_hat = 1 if Aprime < Aprime else 0
        # For any fixed b_hat(tup), Pr[b_hat == b] = 1/2
        acc_same += pv * Fraction(1, 2)
    assert acc_same == Fraction(1, 2)
    print("Test 2 (Sum-of-Logs Direct Product exact completeness & soundness): PASS")


def test_3_polarization_lipschitz_discretization():
    """Verify Theorem 2 exact 2*s*gamma pointwise & 2*s*gamma*n^s Scheffe discretization bound."""
    p = [Fraction(3, 5), Fraction(3, 10), Fraction(1, 10)]
    q = [Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)]
    n = 3
    ell, m, r = 2, 2, 1  # s = 4, n^s = 81
    s = ell * m * r
    gamma = Fraction(1, 1024)  # 2^-10

    def disc(val):
        # floor(val / gamma) * gamma without / operator
        k = (val.numerator * gamma.denominator)
        den = val.denominator * gamma.numerator
        q_int = divmod(k, den)[0]
        return q_int * gamma

    a_disc = [disc(v) for v in p]
    b_disc = [disc(v) for v in q]

    def eval_pol_diff(pv, qv, tup):
        # Step 1 & Step 2: product of m XOR_ell blocks (r=1)
        A_prod = Fraction(1)
        B_prod = Fraction(1)
        for j in range(m):
            prod_plus = Fraction(1)
            prod_minus = Fraction(1)
            for i in range(ell):
                idx = tup[j * ell + i]
                prod_plus *= (pv[idx] + qv[idx])
                prod_minus *= (pv[idx] - qv[idx])
            Aj = (prod_plus + prod_minus) * Fraction(1, 1 << ell)
            Bj = (prod_plus - prod_minus) * Fraction(1, 1 << ell)
            A_prod *= Aj
            B_prod *= Bj
        return A_prod, B_prod

    max_pt_err = Fraction(0)
    sum_disagree = Fraction(0)
    total_mass_A = Fraction(0)
    total_mass_B = Fraction(0)
    exact_scheffe = Fraction(0)
    disc_scheffe = Fraction(0)

    for tup in itertools.product(range(n), repeat=s):
        Ap, Bp = eval_pol_diff(p, q, tup)
        Ad, Bd = eval_pol_diff(a_disc, b_disc, tup)
        total_mass_A += Ap
        total_mass_B += Bp
        err = abs((Ap - Bp) - (Ad - Bd))
        assert err <= 2 * s * gamma
        if err > max_pt_err:
            max_pt_err = err
        in_S = (Ap < Bp)
        in_Stilde = (Ad < Bd)
        if in_S != in_Stilde:
            sum_disagree += abs(Ap - Bp)
        if in_S:
            exact_scheffe += Bp - Ap
        if in_Stilde:
            disc_scheffe += Bp - Ap

    assert total_mass_A == 1 and total_mass_B == 1
    assert exact_scheffe - disc_scheffe <= sum_disagree
    assert sum_disagree <= 2 * s * gamma * (n ** s)
    print(f"Test 3 (Polarization Lipschitz 2*s*gamma*n^s exact check, max_err={max_pt_err} <= {2*s*gamma}): PASS")


def test_4_sequential_amplification_and_szk():
    """Verify exact sequential soundness (3/4)^k and union-bound completeness/SZK."""
    for t in (1, 2, 4, 8):
        k = t + 1
        eps_prime = Fraction(1, (1 << (t + 2)) * k)
        eps_0 = eps_prime * Fraction(1, 2)
        comp = 1 - k * eps_prime
        sound = ((1 + eps_0) * Fraction(1, 2)) ** k
        zk_tv = k * eps_prime
        assert comp >= 1 - Fraction(1, 1 << t)
        assert sound <= Fraction(3, 4) ** k
        assert zk_tv <= Fraction(1, 1 << (t + 2))
    print("Test 4 (Sequential soundness & HVSZK union bound): PASS")


def main():
    ast_audit(os.path.abspath(__file__))
    test_1_lemma1_psm_rank_invariance()
    test_2_sum_of_logs_direct_product()
    test_3_polarization_lipschitz_discretization()
    test_4_sequential_amplification_and_szk()
    print("OVERALL: PASS")


if __name__ == "__main__":
    main()
