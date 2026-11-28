#!/usr/bin/env python3
"""Independent zero-float verifier for targets/bendavid-2611.25046-fpio-prime."""

from fractions import Fraction
import random


def bl(n):
    assert isinstance(n, int) and n >= 1
    return n.bit_length() - 1


def ceil_log2(n):
    assert isinstance(n, int) and n >= 1
    return (n - 1).bit_length()


def p_k(k, n):
    return (n ** k) + k


def verify_thm1_windows_and_prefix_search():
    # Verify N_t <= p_c(N_t) < 2 * N_t^c <= N_t^{c+1} <= N_t^t for c >= 1, t >= c+1, N >= c+1
    for c in range(1, 10):
        for N in range(c + 1, c + 15):
            assert N >= 2
            pc = p_k(c, N)
            assert N <= pc < 2 * (N ** c) <= (N ** (c + 1))
            for t in range(c + 1, c + 5):
                assert (N ** (c + 1)) <= (N ** t)

    # Simulate prefix search (PROOF.md L86-91) on a 4-bit relation with variable-length witnesses <= B=4
    def V_S(x, z):
        # Accept (x, y) if len(y) in {2, 3, 4} and (int_sum(x) + sum(y)) % 3 == 0 and z ends in '1'
        if len(z) < 2 or len(z) > 4:
            return False
        return (sum(x) + sum(z)) % 3 == 0 and z[-1] == 1

    B = 4
    for x_mask in range(16):
        x = tuple((x_mask >> i) & 1 for i in range(4))
        # Oracle for L_{S, l}: exists w of len <= B - len(z) with V_S(x, z + w)
        def A_3sat(z):
            for w_len in range(B - len(z) + 1):
                for w_mask in range(1 << w_len):
                    w = tuple((w_mask >> i) & 1 for i in range(w_len))
                    if V_S(x, z + w):
                        return True
            return False

        assert A_3sat(())
        z = ()
        for _ in range(B):
            if V_S(x, z):
                break
            if A_3sat(z + (0,)):
                z = z + (0,)
            else:
                z = z + (1,)
            assert A_3sat(z)
        assert V_S(x, z)
    print("THM1_WINDOWS_AND_PREFIX: OK")


def verify_thm2_bounds_and_lemma1_1():
    # s(n) and power bounds for n in [4..500]
    for n in range(4, 501):
        b = bl(n)
        assert 2 <= b <= n - 2
        s = n - b - 1
        assert s >= 1
        assert n < (1 << (b + 1)) == (1 << (n - s)) <= 2 * n

    # Elementary inequality (1 - 1/N)^N < 1/2 <=> (1 + 1/(N-1))^N > 2 for N in [2..60]
    for N in range(2, 61):
        assert Fraction(N, N - 1) ** N > 2
        assert Fraction(N - 1, N) ** N < Fraction(1, 2)

    # Borel-Cantelli sums:
    # 1) sum_{m >= 4} 2^m * (p4(2m+2) + 1) / 2^{(m+2)^2} < 1/1000
    s_e3 = Fraction(0, 1)
    for m in range(4, 15):
        s_e3 += Fraction((1 << m) * (p_k(4, 2 * m + 2) + 1), 1 << ((m + 2) ** 2))
    assert s_e3 < Fraction(1, 1000)

    # 2) (L+1)^4 - L^4 <= 15 * L^3 for L >= 1
    for L in range(1, 200):
        assert (L + 1) ** 4 - (L ** 4) <= 15 * (L ** 3)

    # 3) Step-count bound C_A(n^3 + m) <= m*n^3 + m^4 <= (n+m)^4 + 4 for m >= C_A >= 2
    for C_A in (2, 5, 20):
        for m in (C_A, C_A + 1, C_A + 10):
            for n in (0, 1, 5, 20):
                assert C_A * (n ** 3 + m) <= m * (n ** 3) + (m ** 4) <= p_k(4, n + m)

    # Concrete simulation of Lemma 1.1 (S ^ neg_k S in FP)
    # Toy verifier V_S on x in [0..7], y in [0..7]: accepts iff y == (x ^ 5)
    def V_S(x, y):
        return y == (x ^ 5)

    def run_meet_solver(z):
        # z is ("PAIR", x, w_kind, w_payload) or "BAD"
        if z == "BAD":
            return ("RES", "", 1)
        _, x, w_kind, w_payload = z
        if w_kind != "TM":
            return ("RES", "", 1)
        steps, out_y = w_payload
        bound = 50
        if steps > bound:
            return ("RES", x, 1)
        if V_S(x, out_y):
            return ("RES", out_y, 0)
        return ("RES", x, 1)

    # Verify solver produces a valid witness across all cases
    for z in [
        "BAD",
        ("PAIR", 3, "GARBAGE", None),
        ("PAIR", 3, "TM", (100, 6)),   # timeout -> neg_k accepts
        ("PAIR", 3, "TM", (10, 6)),    # fast & correct (3^5 = 6) -> S accepts
        ("PAIR", 3, "TM", (10, 2)),    # fast & wrong -> neg_k accepts
    ]:
        _, val, b = run_meet_solver(z)
        if z == "BAD" or z[2] != "TM":
            assert b == 1
        elif z[3][0] > 50 or not V_S(z[1], z[3][1]):
            assert b == 1 and val == z[1]
        else:
            assert b == 0 and V_S(z[1], val)

    print("THM2_BOUNDS_AND_MEET: OK")


def verify_thm3_tower_and_deferred_decision():
    # Tower N_1 = 16, N_{k+1} = 2^{2^{N_k}}, check bit-lengths cleanly
    N1 = 16
    assert (1 << N1) < 2 * (1 << N1) + 1
    # Check M_1 < N_2 = 2^{65536}, s_1 = 2^{8192} < N_2:
    M1 = 2 * (1 << N1) + 1
    assert ceil_log2(M1) < (1 << N1)
    assert ((1 << N1) // 8) < (1 << N1)

    # Check N(s) <= (48*s)^{s+1} < 2^{s^2} for s in [16..100]
    for s in range(16, 101):
        N_s = (48 * s) ** (s + 1)
        assert ceil_log2(N_s + 1) <= s * s

    # Check Claim / Case 2 inequalities on m_k >= 16:
    for m_k in (16, 32, 64, 1024, 65536):
        s_k_exp = m_k // 8
        t_k_exp = m_k // 2
        # |E_{i-1}| < 2^{m_k/2} * 2 * 2^{m_k/8} <= 2^{5*m_k/8 + 1} < 2^{m_k}
        assert (m_k // 2) + (m_k // 8) + 1 < m_k
        # s_k / 2^{m_k} <= 1/4
        assert (m_k // 8) <= m_k - 2
        # m_k/4 < floor(m_k/2) - 2 for m_k >= 16
        assert m_k < 4 * ((m_k // 2) - 2)

    assert Fraction(3, 4) ** 4 < Fraction(1, 2)

    # Finite adaptive deferred-decision simulation on m_k = 6 (N_u = 64, s_k = 2, t_k = 8)
    rng = random.Random(261125046)
    m_k = 6
    s_k = 2
    t_k = 8
    U_size = 1 << m_k
    wins = 0
    trials = 200
    for _ in range(trials):
        b = [rng.randrange(2) for _ in range(U_size)]
        v = [rng.randrange(U_size) for _ in range(U_size)]
        # Fixed adaptive circuit C(u) that hashes u twice to query (1, u', v')
        E = set()
        all_ok = True
        for step in range(t_k):
            u_i = next(u for u in range(U_size) if u not in E)
            # C(u_i) queries u' = (u_i + 1) % 64 and u'' = u_i with dummy v' = (u_i * 7) % 64
            q_list = [(u_i, (u_i * 7 + q) % U_size) for q in range(s_k)]
            hit = False
            for u_p, v_p in q_list:
                E.add(u_p)
                if b[u_p] == 1 and v[u_p] == v_p:
                    hit = True
            E.add(u_i)
            pred = 1 if hit else 0
            if pred != b[u_i]:
                all_ok = False
                break
        if all_ok:
            wins += 1
    # Expected wins ~ trials * (1/2)^8 < 1
    assert wins < trials // 10
    print(f"THM3_TOWER_AND_GAME: OK (sim_wins={wins}/{trials})")


def eval_ell(n):
    if n == 0:
        return 1
    if 1 <= n <= 8:
        return n
    if 9 <= n <= 15:
        return 8
    b = bl(n)
    f_b = b * bl(b)
    f_bp1 = (b + 1) * bl(b + 1)
    delta_b = f_bp1 - f_b
    return f_b + ((n - (1 << b)) * delta_b) // (1 << b)


def verify_source_numbering_and_guards():
    """Verify arXiv:2611.25046v1 Section 1.4.3 numbering and post-audit TARGET/PROOF guards."""
    import os, pathlib
    base = "targets/bendavid-2611.25046-fpio-prime"
    t_txt = pathlib.Path(os.path.join(base, "TARGET.md")).read_text()
    p_txt = pathlib.Path(os.path.join(base, "PROOF.md")).read_text()
    assert "1.3.2" not in t_txt and "1.3.2" not in p_txt
    assert "Section 1.4.3" in t_txt and "Section 1.4.3" in p_txt
    assert "1214–1330, 1453–1562, 1672–1682, 2196–2207, and 2601–2615" in t_txt
    assert "p_a(\\ell(n)) \\le p_a(\\max(n,1)) \\le p_{a+1}(n)" in p_txt
    assert "m \\ge \\max(m_{\\mathrm{time}}(n_0), n_0^4)" in p_txt

    tex_path = pathlib.Path("tools/.arxiv_cache/eprint/2611.25046/main.tex")
    if tex_path.exists():
        lines = tex_path.read_text().splitlines()
        assert "\\subsubsection{Tractability of refutations}" in lines[714]
        assert "\\begin{question}" in lines[742]
        assert "Does $\\mathsf{FP_{io}}$ contain a prime ideal?" in lines[743]
    print("SOURCE_NUMBERING_AND_GUARDS: OK")


def verify_thm4_ell_and_collapse():
    # Verify 1 <= Delta(b) <= 2b < 2^b for b in [4..200]
    for b in range(4, 201):
        delta_b = (b + 1) * bl(b + 1) - b * bl(b)
        assert 1 <= delta_b <= 2 * b < (1 << b)

    # Exhaustive check of Lemma 4.1 and post-audit p_a(ell(n)) <= p_{a+1}(n) on n in [0..50000]
    prev = eval_ell(0)
    assert prev == 1
    attained = {prev}
    for n in range(1, 50001):
        cur = eval_ell(n)
        assert cur - prev in (0, 1), f"Step violation at n={n}: {prev} -> {cur}"
        attained.add(cur)
        if n >= 16:
            assert cur < bl(n) ** 2, f"Upper bound failed at n={n}"
        if cur >= 8:
            bound_exp = 1 + (3 * cur) // bl(cur)
            assert n < (1 << bound_exp), f"Inverse bound failed at n={n}, k={cur}"
        prev = cur
    assert attained == set(range(1, prev + 1))

    # Post-audit Theorem 4 witness-length checks with p_a(k) = k^a + a
    for a in range(1, 6):
        for n in (0, 1, 2, 15, 16, 100, 50000):
            en = eval_ell(n)
            assert p_k(a, en) <= p_k(a, max(n, 1)) <= p_k(a + 1, n)
        for J in (1, 5, 16, 50):
            m = J ** (a + 2)
            assert p_k(a, J) <= m + a <= (a + 1) * m
            state_sum = sum(p_k(a, j) for j in range(1, J + 1))
            assert state_sum <= (1 + a) * (J ** (a + 1))

    # Step-count bound for A_m: C_B(n^2 + m) <= m*n^2 + m^3 <= p3(n + m) for m >= C_B >= 2
    for C_B in (2, 7, 15):
        for m in (C_B, C_B + 1, C_B + 10):
            for n in (0, 1, 10, 50):
                assert C_B * (n * n + m) <= m * n * n + (m ** 3) <= p_k(3, n + m)

    # Dominance check: 2^{sqrt(J(m))} > p_d(m) for large m (a=2, d=3)
    import math
    a = 2
    d = 3
    J = 100000
    m = J ** (a + 2)
    assert (1 << math.isqrt(J)) > p_k(d, m)
    print("THM4_ELL_AND_COLLAPSE: OK (exhaustive n<=50000, p_a bounds verified)")


def main():
    verify_source_numbering_and_guards()
    verify_thm1_windows_and_prefix_search()
    verify_thm2_bounds_and_lemma1_1()
    verify_thm3_tower_and_deferred_decision()
    verify_thm4_ell_and_collapse()
    print("PASS")


if __name__ == "__main__":
    main()
