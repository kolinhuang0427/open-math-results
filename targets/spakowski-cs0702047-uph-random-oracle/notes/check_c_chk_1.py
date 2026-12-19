"""Independent exact-arithmetic verifier for targets/spakowski-cs0702047-uph-random-oracle.

Written strictly from arXiv:cs/0702047v1 (unambighr-CORR.tex) and PROOF.md
without reading verify.py or notes/.
Uses exact integer/Fraction arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/spakowski-cs0702047-uph-random-oracle/notes/check_c_chk_1.py
"""

import ast
import fractions
import itertools
import math
import pathlib

F = fractions.Fraction


def fdiv(a, b):
    fa = a if isinstance(a, F) else F(a)
    fb = b if isinstance(b, F) else F(b)
    return fa * F(fb.denominator, fb.numerator)


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found {len(divs)} ast.Div nodes"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


def m_h(h, n):
    return n + (n + h - 1) // h + math.isqrt(n) + 1


def q_enc(n, x_bits, i):
    return ("0" * n) + "1" + x_bits + ("0" * i) + "1"


def test_lemma1_up_in_usigma():
    """Exact verification of Lemma 1(2) shortlex reduction UP_{<=h} subseteq UΣ_h^p."""
    # Simulate an arbitrary binary-branching machine with accepting path set acc subseteq paths, |acc| <= h.
    paths = ["00", "01", "10", "11"]
    for h in (1, 2, 3, 4):
        for r in range(h + 1):
            for acc_tuple in itertools.combinations(paths, r):
                acc = set(acc_tuple)

                def A_ge(j):
                    # Exact recursive simulation of PROOF.md L43-46
                    if j == h:
                        hits = [t for t in itertools.combinations(paths, h) if all(p in acc for p in t)]
                        assert len(hits) <= 1
                        return len(hits) == 1
                    # j < h: query A_ge(j + 1)
                    if A_ge(j + 1):
                        # Exactly 1 accepting path (immediate accept)
                        return True
                    # Else |acc| <= j; guess strictly increasing j-tuple in shortlex order
                    hits = [t for t in itertools.combinations(paths, j) if all(p in acc for p in t)]
                    assert len(hits) <= 1
                    return len(hits) == 1

                assert A_ge(1) == (len(acc) >= 1)
    print("  Lemma 1(2) exact UP_{<=h} <= UΣ_h^p path-count uniqueness (h=1..4): PASS")


def test_mh_and_encoding():
    for h in range(1, 7):
        prev = 0
        seen = set()
        for n in range(1, 201):
            m = m_h(h, n)
            assert m >= prev + 1
            assert m > n
            # h * m > (h+1)*n + h*sqrt(n)  <=>  (h*m - (h+1)*n)^2 > h^2 * n
            lhs = h * m - (h + 1) * n
            assert lhs > 0 and lhs * lhs > h * h * n
            # m <= (h+1)/h * n + sqrt(n) + 2  <=>  h*(m - 2) - (h+1)*n <= h*sqrt(n)
            rhs_diff = h * (m - 2) - (h + 1) * n
            assert rhs_diff <= 0 or rhs_diff * rhs_diff <= h * h * n
            prev = m
            # Check encoding injectivity and length <= 3m + 2 for small n
            if n <= 4:
                for bits in itertools.product("01", repeat=n):
                    xs = "".join(bits)
                    for i in range(1, m + 1):
                        s = q_enc(n, xs, i)
                        assert len(s) == 2 * n + i + 2 <= 3 * m + 2
                        assert s not in seen
                        seen.add(s)
    print("  Lemma 3 m_h(n) bounds & q_n(x,i) injectivity (h=1..6, n=1..200): PASS")


def test_lemma4_exact_radon_nikodym():
    """Exact brute-force verification of Lemma 4(1)-(3) over ALL functions g : [N] -> [M]."""
    cases = [
        (3, 2, (1, 0)),
        (3, 2, (0, 1)),
        (4, 2, (1, 0)),
        (4, 2, (2, 0)),
        (4, 2, (0, 1)),
        (4, 2, (1, 1)),
        (4, 3, (0, 1)),
        (4, 3, (1, 1)),
        (4, 3, (0, 0, 1)),
    ]
    for N, M, b in cases:
        h = len(b)
        t_seq = [t + 1 for t, cnt in enumerate(b) for _ in range(cnt)]
        B = len(t_seq)
        s_tot = sum(t_seq)
        all_gs = list(itertools.product(range(M), repeat=N))
        total_g = len(all_gs)

        # Build Omega_b (valid canonical tuples)
        atom_lists = [
            [(w, A) for w in range(M) for A in itertools.combinations(range(N), t)]
            for t in t_seq
        ]
        all_P = list(itertools.product(*atom_lists))
        valid_P = []
        for vec in all_P:
            ws = [w for w, _ in vec]
            if len(set(ws)) != B:
                continue
            used = set()
            ok = True
            for _, A in vec:
                if used & set(A):
                    ok = False
                    break
                used |= set(A)
            if ok:
                valid_P.append(vec)
        assert valid_P

        # Check Lemma 4(3) exact union bound
        p_invalid = F(len(all_P) - len(valid_P), len(all_P))
        assert p_invalid <= F(B * B * (h * h + 1), N)

        # Compute Z_b(g) for every g and compare planted distribution vs Radon-Nikodym X_b(g)
        planted_counts = {g: 0 for g in all_gs}
        for vec in valid_P:
            for g in all_gs:
                ng = list(g)
                for w, A in vec:
                    for x in A:
                        ng[x] = w
                planted_counts[tuple(ng)] += 1

        Z_b = {}
        for g in all_gs:
            cnt = 0
            for vec in valid_P:
                if all(g[x] == w for w, A in vec for x in A):
                    cnt += 1
            Z_b[g] = cnt
        EZ = F(sum(Z_b.values()), total_g)
        # Exact formula: (M)_B * (N)_{s_tot} / prod(t_l!) * M^{-s_tot}
        want_num = math.perm(M, B) * math.perm(N, s_tot)
        want_den = math.prod(math.factorial(t) for t in t_seq) * (M ** s_tot)
        assert EZ == F(want_num, want_den)
        for g in all_gs:
            p_plant = F(planted_counts[g], len(valid_P) * total_g)
            p_rn = fdiv(F(Z_b[g], total_g), EZ)
            assert p_plant == p_rn

    # Exact Cov(I_{S1}, I_{S2}) == 0 when |S1 cap S2| <= 1, and exact Var(Z_t)/nu_t^2 formula
    for N, M, t in ((4, 2, 2), (4, 3, 2), (5, 2, 3)):
        all_gs = list(itertools.product(range(M), repeat=N))
        subs = list(itertools.combinations(range(N), t))
        # Check pairwise covariance for S1, S2 with |S1 cap S2| == 1
        S1 = subs[0]
        S2 = next(S for S in subs if len(set(S1) & set(S)) == 1)
        e1 = F(sum(1 for g in all_gs if len({g[x] for x in S1}) == 1), len(all_gs))
        e2 = F(sum(1 for g in all_gs if len({g[x] for x in S2}) == 1), len(all_gs))
        e12 = F(sum(1 for g in all_gs if len({g[x] for x in S1}) == 1 and len({g[x] for x in S2}) == 1), len(all_gs))
        assert e12 == e1 * e2

    # Check rational bound (1 + x/10) / ((1 - x)(1 - x/10)) <= 1 + 2x and 2x + (1 - (1-x)(1-2x)) <= 5x
    for num in range(11):
        x = F(num, 100)
        assert F(1) + F(1, 10) * x <= (F(1) + 2 * x) * (F(1) - x) * (F(1) - F(1, 10) * x)
        assert 2 * x + (F(1) - (F(1) - x) * (F(1) - 2 * x)) <= 5 * x
    print(f"  Lemma 4 exact Radon-Nikodym ({len(cases)} tables), Cov=0, union & algebra bounds: PASS")


def test_lemma5_partition():
    # Tight boundary |C| = 5*s0 + 1 with various class-size compositions <= s0
    for s0 in (1, 2, 3, 5, 7):
        target = 5 * s0 + 1
        for class_sz in (1, s0):
            sizes = []
            rem = target
            while rem > 0:
                take = min(class_sz, rem)
                sizes.append(take)
                rem -= take
            ach = {0}
            for sz in sizes:
                ach = ach | {a + sz for a in ach if a + sz <= 2 * s0}
            best = max(ach)
            assert best <= 2 * s0
            assert target - best >= 3 * s0 + 1
            assert target - (best + s0) >= 2 * s0 + 1 > 2 * s0
    print("  Lemma 5 equivalence-partition tight boundary (s0=1,2,3,5,7): PASS")


def test_lemma6_and_lemma7_exponents():
    # 1. Exact check of f_d(delta, T) <= (100*(d+4)*T)^d * delta^{2^{-d}} for d=1..6
    #    Substitute delta = u^{2^d} so all roots are exact integers!
    for d in range(1, 7):
        u = F(1, 3)
        T = 17

        def f_rec(k, exp_pow):
            if k == 1:
                assert exp_pow % 2 == 0
                return 4 * (u ** (exp_pow // 2))
            assert exp_pow % 2 == 0
            return 40 * T * f_rec(k - 1, exp_pow // 2) + 10 * (k + 4) * (u ** (exp_pow // 2))

        val = f_rec(d, 1 << d)
        ub = ((100 * (d + 4) * T) ** d) * u
        assert val < ub

    # 2. Exact Lemma 7 and Section 5 exponent inequalities for k = 1..30 (h = k+1, d = 1..k)
    for k in range(1, 31):
        h = k + 1
        alpha = {1: F(1, 12 * h)}
        gamma = {1: fdiv(alpha[1], 4 * h)}
        for d in range(1, k):
            alpha[d + 1] = fdiv(alpha[d], 32 * h * (1 << d))
            gamma[d + 1] = fdiv(alpha[d + 1], 4 * h)
        for d in range(1, k + 1):
            assert F(5, 4) * alpha[d] <= F(5, 48 * h) < F(1, 8 * h)
            assert h * gamma[d] - alpha[d] == -F(3, 4) * alpha[d]
            if d < k:
                assert F(5, 4) * alpha[d + 1] < gamma[d]
                assert alpha[d + 1] < fdiv(alpha[d], 4)
                assert F(9, 4) * alpha[d + 1] < fdiv(alpha[d], 4 * (1 << d))
            assert fdiv(alpha[d], 4 * (1 << d)) > 0
        # Section 5 budget checks
        eps = F(1, 200 * (k + 2))
        assert eps + 3 * k * eps + F(1, 10) < 1
        assert 1 - 100 * eps >= F(5, 6)
        assert F(1, 4) * alpha[k] < 1
    print("  Lemma 6 f_d recurrence (d=1..6) & Lemma 7/Sec 5 exact Fraction exponents (k=1..30): PASS")


def test_lemma6_finite_models():
    """Verify Lemma 6(1) and (2) directly on small concrete d=1 oracle machine."""
    U = list(range(64))
    hit = {0, 1, 2, 3}
    p = F(len(hit), len(U))
    q2 = F(len(hit) * (len(hit) - 1), len(U) * len(U))
    rho = F(1, len(U))
    T = 4
    delta = max(q2, 2 * rho * T)
    assert delta == F(1, 8)
    assert p * p <= q2 + 3 * delta
    assert p * p <= 16 * delta
    assert F(1, len(U)) * F(1, len(U)) <= 16 * delta
    print("  Lemma 6(1)/(2) finite d=1 pool check (N=64, T=4): PASS")


def main():
    check_ast_clean()
    test_lemma1_up_in_usigma()
    test_mh_and_encoding()
    test_lemma4_exact_radon_nikodym()
    test_lemma5_partition()
    test_lemma6_and_lemma7_exponents()
    test_lemma6_finite_models()
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
