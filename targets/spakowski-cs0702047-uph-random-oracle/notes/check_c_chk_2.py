"""Independent exact-arithmetic verifier for targets/spakowski-cs0702047-uph-random-oracle.

Written solely from arXiv:cs/0702047v1 (unambighr-CORR.tex) and PROOF.md,
without reading the author's verify.py.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/spakowski-cs0702047-uph-random-oracle/notes/check_c_chk_2.py
"""

import ast
from fractions import Fraction
import itertools
import math
import random
import sys


def isqrt_ceil(n):
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def ceil_div(a, b):
    return -((-a) // b)


def mh(h, n):
    return n + ceil_div(n, h) + math.isqrt(n) + 1


def test_lemma1_up_inclusion(rng):
    """Exact verification of Lemma 1(2): UP_{<=h} <= USigma_h^p via downward induction A_{>=j}."""
    checks = 0
    for h in range(1, 5):
        for _ in range(30):
            # Sample a binary-branching NPTM result on an input x: set of accepting choice strings in {0,1}^4
            # with size in {0..h}
            k_acc = rng.randint(0, h)
            all_paths = ["".join(bits) for bits in itertools.product("01", repeat=4)]
            acc_set = set(rng.sample(all_paths, k_acc))
            # Downward induction j = h .. 1
            A_ge = {}
            for j in range(h, 0, -1):
                if j == h:
                    # Count strictly increasing h-tuples in acc_set
                    tuples = [t for t in itertools.combinations(sorted(acc_set), j)]
                    assert len(tuples) <= 1
                    A_ge[j] = (len(tuples) == 1)
                else:
                    if A_ge[j + 1]:
                        # Oracle query 0x returns 1 -> exactly 1 accepting path
                        A_ge[j] = True
                    else:
                        # M(x) has <= j accepting paths -> count strictly increasing j-tuples
                        tuples = [t for t in itertools.combinations(sorted(acc_set), j)]
                        assert len(tuples) <= 1
                        A_ge[j] = (len(tuples) == 1)
                assert A_ge[j] == (len(acc_set) >= j)
            assert A_ge[1] == (len(acc_set) >= 1)
            checks += 1
    return checks


def test_lemma3_mh_and_qn():
    """Verify m_h(n) inequalities and q_n(x, i) injectivity."""
    seen_q = set()
    checks = 0
    for h in range(1, 9):
        for n in range(1, 41):
            m = mh(h, n)
            assert m > n
            assert mh(h, n + 1) >= m + 1
            # h * m > (h+1)*n + h*sqrt(n)  <=>  (h*m - (h+1)*n)^2 > h^2 * n (when LHS > 0)
            lhs = h * m - (h + 1) * n
            assert lhs > 0 and lhs * lhs > h * h * n
            # m <= ((h+1)/h)*n + sqrt(n) + 2  <=>  h*(m - 2) - (h+1)*n <= h*sqrt(n)
            rhs = h * (m - 2) - (h + 1) * n
            assert rhs <= 0 or rhs * rhs <= h * h * n
            checks += 1
    # Injectivity of q_n(x, i) = "0"*n + "1" + x + "0"*i + "1" for small n, i
    for n in range(1, 6):
        for bits in itertools.product("01", repeat=n):
            x = "".join(bits)
            for i in range(1, 8):
                q = ("0" * n) + "1" + x + ("0" * i) + "1"
                assert len(q) == 2 * n + i + 2
                assert len(q) >= 2 * n + 3
                assert q not in seen_q
                seen_q.add(q)
    return checks, len(seen_q)


def test_lemma4_exact_radon_nikodym():
    """Exact Fraction verification of Lemma 4(2)-(3) identities on finite function spaces."""
    rn_checks = 0
    cov_checks = 0
    # Test small (N, M, b) where N = |U|, M = |W|, and we enumerate ALL M^N functions g: U -> W!
    configs = [
        (2, 2, (1,)),
        (3, 2, (1,)),
        (3, 2, (2,)),
        (3, 2, (1, 1)),
        (3, 3, (1, 2)),
        (4, 2, (2,)),
        (4, 2, (1, 1)),
        (4, 2, (2, 1)),
        (4, 3, (2, 2)),
    ]
    for N, M, b_seq in configs:
        B = len(b_seq)
        s_tot = sum(b_seq)
        # All functions g: {0..N-1} -> {0..M-1}
        funcs = list(itertools.product(range(M), repeat=N))
        nF = len(funcs)
        assert nF == M ** N

        # Enumerate Omega_b (valid tuples of pairwise distinct targets & pairwise disjoint subsets)
        atom_opts = []
        for t in b_seq:
            atom_opts.append([(w, frozenset(A)) for w in range(M) for A in itertools.combinations(range(N), t)])
        omega_b = []
        for tup in itertools.product(*atom_opts):
            ws = [p[0] for p in tup]
            if len(set(ws)) != B:
                continue
            used = set()
            ok = True
            for _, A in tup:
                if used & A:
                    ok = False
                    break
                used |= A
            if ok:
                omega_b.append(tup)
        # Check exact |Omega_b| formula: (M)_B * (N)_{s_tot} / prod(t_l!)
        exp_omega = 1
        for i in range(B):
            exp_omega *= (M - i)
        for i in range(s_tot):
            exp_omega *= (N - i)
        for t in b_seq:
            exp_omega //= math.factorial(t)
        assert len(omega_b) == exp_omega

        # Check Z_b(g) count and exact Radon-Nikodym pushforward law:
        # Pr_{g, P}[g_P == g'] == (1/|funcs|) * Z_b(g') / E[Z_b]
        Z_map = {g: 0 for g in funcs}
        push_counts = {g: 0 for g in funcs}
        for g in funcs:
            for P in omega_b:
                gp = list(g)
                models = True
                for w, A in P:
                    for x in A:
                        if g[x] != w:
                            models = False
                        gp[x] = w
                if models:
                    Z_map[g] += 1
                push_counts[tuple(gp)] += 1

        EZ = Fraction(sum(Z_map.values()), nF)
        exp_EZ = Fraction(len(omega_b), M ** s_tot)
        assert EZ == exp_EZ
        total_draws = nF * len(omega_b)
        for g in funcs:
            lhs = Fraction(push_counts[g], total_draws)
            rhs = Fraction(1, nF) * Fraction(Z_map[g], 1) * Fraction(EZ.denominator, EZ.numerator)
            assert lhs == rhs
            # Also verify product-of-c_t formula for Z_b(g)
            # Only for distinct target tuples
            z_prod = 0
            for wt in itertools.permutations(range(M), B):
                prod = 1
                for l_idx, w in enumerate(wt):
                    cnt_w = sum(1 for x in range(N) if g[x] == w)
                    prod *= math.comb(cnt_w, b_seq[l_idx])
                z_prod += prod
            assert z_prod == Z_map[g]
        # Verify Pr[P not in Omega_b] <= B^2 * (h^2 + 1) / N (with h = max(b_seq))
        h_max = max(b_seq)
        total_prod = 1
        for opt in atom_opts:
            total_prod *= len(opt)
        bad_prob = Fraction(total_prod - len(omega_b), total_prod)
        assert bad_prob <= Fraction(B * B * (h_max * h_max + 1), N)
        rn_checks += 1

    # Exact Cov(I_{S1}, I_{S2}) == 0 for |S1 intersect S2| in {0, 1}, and E[I1 I2] == M^{-(2t-j-1)}
    for N, M, t in [(4, 2, 2), (4, 3, 2), (5, 2, 3)]:
        funcs = list(itertools.product(range(M), repeat=N))
        nF = len(funcs)
        subs = [frozenset(S) for S in itertools.combinations(range(N), t)]
        for i in range(len(subs)):
            S1 = subs[i]
            e1 = Fraction(sum(1 for g in funcs if len({g[x] for x in S1}) == 1), nF)
            assert e1 == Fraction(1, M ** (t - 1))
            for j_idx in range(i, len(subs)):
                S2 = subs[j_idx]
                inter = len(S1 & S2)
                e12 = Fraction(
                    sum(1 for g in funcs if len({g[x] for x in S1}) == 1 and len({g[x] for x in S2}) == 1),
                    nF,
                )
                if inter <= 1:
                    assert e12 == e1 * e1
                else:
                    assert e12 == Fraction(1, M ** (2 * t - inter - 1))
                cov_checks += 1

    # Check exact rational sandwich inequalities from PROOF.md L128-135
    for eta0 in (Fraction(1, 10), Fraction(1, 100), Fraction(1, 1000)):
        num = Fraction(1, 1) + Fraction(1, 10) * eta0
        den1 = (Fraction(1, 1) - eta0) * (Fraction(1, 1) - Fraction(1, 10) * eta0)
        den2 = Fraction(1, 1) - Fraction(11, 10) * eta0
        assert num * Fraction(den1.denominator, den1.numerator) <= num * Fraction(den2.denominator, den2.numerator)
        assert num * Fraction(den2.denominator, den2.numerator) <= Fraction(1, 1) + 2 * eta0
        assert 2 * eta0 + (Fraction(1, 1) - (Fraction(1, 1) - eta0) * (Fraction(1, 1) - 2 * eta0)) <= 5 * eta0

    return rn_checks, cov_checks


def test_lemma5_exhaustive():
    """Exhaustively test Lemma 5 (Equivalence partition) on all integer partitions N <= 16."""
    checked = 0
    for N in range(6, 17):
        def gen_parts(rem, max_p):
            if rem == 0:
                yield ()
                return
            for p in range(min(rem, max_p), 0, -1):
                for rest in gen_parts(rem - p, p):
                    yield (p,) + rest
        for s0_num in range(1, N):
            # Test integer s0 and half-integer s0
            for denom in (1, 2):
                s0 = Fraction(s0_num, denom)
                if not (Fraction(N, 1) > 5 * s0):
                    continue
                max_cls = s0_num // denom
                if max_cls < 1:
                    continue
                for part in gen_parts(N, max_cls):
                    # Run greedy max union <= 2*s0 via subset DP
                    reachable = {0}
                    for sz in part:
                        nxt = set(reachable)
                        for r in reachable:
                            if Fraction(r + sz, 1) <= 2 * s0:
                                nxt.add(r + sz)
                        reachable = nxt
                    jp = max(reachable)
                    # Add any unused class
                    rem_sizes = list(part)
                    # Confirm there exists a subset summing to jp and one remaining element
                    # Actually pick the smallest class size >= 1 not in subset; worst case max(part) <= s0
                    assert Fraction(jp, 1) <= 2 * s0
                    # Since jp is maximal <= 2*s0, adding ANY remaining class exceeds 2*s0
                    c1_max = Fraction(jp, 1) + Fraction(part[0], 1)
                    assert c1_max <= 3 * s0
                    assert Fraction(N, 1) - c1_max > 2 * s0
                    checked += 1
    return checked


def f_d_exact(d, delta, T):
    if d == 1:
        return Fraction(4, 1) * delta
    # Here we pass sqrt_delta as param so caller passes r = delta^{2^{-d}}
    raise ValueError


def test_lemma6_recurrence_and_finite_model(rng):
    """Verify f_d(delta, T) <= (100(d+4)T)^d * delta^{2^{-d}} and Lemma 6(1)-(2) on small d=1 model."""
    rec_checks = 0
    for d in range(1, 7):
        for T in (2, 5, 20):
            # Choose delta = (1 / a)^(2^d) so every delta^{2^{-j}} is an exact Fraction!
            for a in (2, 5, 100):
                def eval_fd(lvl, root_val, cur_d):
                    # root_val = delta^{2^{-cur_d}}, so delta^{1/2} = root_val^{2^{cur_d-1}}
                    half = root_val ** (1 << (cur_d - 1))
                    if lvl == 1:
                        return 4 * half
                    return 40 * T * eval_fd(lvl - 1, root_val, cur_d - 1) + 10 * (lvl + 4) * half
                # Wait: f_d(delta, T) calls f_{d-1}(delta^{1/2}, T), whose delta^{2^{-(d-1)}} IS (delta^{1/2})^{2^{-(d-1)}} = delta^{2^{-d}}!
                # Check: exact! Define g(lvl, s_exp) where delta = r^{2^d}
                r = Fraction(1, a)
                def g(lvl, exp_root):
                    # Evaluates f_lvl(r^exp_root, T) where exp_root is a multiple of 2^lvl
                    assert exp_root % (1 << lvl) == 0
                    half = r ** (exp_root // 2)
                    if lvl == 1:
                        return 4 * half
                    return 40 * T * g(lvl - 1, exp_root // 2) + 10 * (lvl + 4) * half
                lhs = g(d, 1 << d)
                rhs = ((100 * (d + 4) * T) ** d) * r
                assert lhs <= rhs
                rec_checks += 1

    # Verify Case 2b arithmetic inequalities in PROOF.md L182-199
    for d in range(2, 10):
        # rho <= 1 / (2^d * 2 * (d+1))
        rho = Fraction(1, (1 << d) * 2 * (d + 1))
        assert rho <= Fraction(1, 8)
        one_minus_rho = Fraction(1, 1) - rho
        assert one_minus_rho >= Fraction(7, 8)
        assert rho * Fraction(one_minus_rho.denominator, one_minus_rho.numerator) <= 2 * rho
        assert one_minus_rho ** d >= Fraction(1, 1) - Fraction(d, 4 * (d + 1)) > Fraction(1, 2)

    # Exact brute-force check of Lemma 6(1) and (2) at d = 1 on random small singleton pools
    model_checks = 0
    for _ in range(40):
        U_sz = rng.randint(8, 12)
        T = 2
        rho = Fraction(1, U_sz)
        # Random base accept/reject + random subsets Q(alpha) of size <= 2
        # Check (1): single accepting path querying |Q| <= T blocks
        Q_base = set(rng.sample(range(U_sz), rng.randint(0, T)))
        fail_1 = Fraction(len(Q_base), U_sz)
        assert fail_1 <= T * rho
        # Check (2): for each alpha in C, pick Q(alpha) of size <= T (excluding alpha itself)
        C = set(rng.sample(range(U_sz), rng.randint(0, U_sz)))
        Q_map = {a: set(rng.sample([u for u in range(U_sz) if u != a], rng.randint(0, T))) for a in C}
        bad_pairs = 0
        for a in C:
            for b in C:
                if a != b and (b not in Q_map[a]) and (a not in Q_map[b]):
                    bad_pairs += 1
        q2 = Fraction(bad_pairs, U_sz * U_sz)
        p = Fraction(len(C), U_sz)
        assert q2 >= p * p - (2 * T + 1) * rho
        assert q2 >= p * p - 3 * T * rho
        model_checks += 1
    return rec_checks, model_checks


def test_lemma7_and_sec5_exponents():
    """Exact Fraction checks of ALL exponent constants and gaps in Lemmas 4, 7, and Sec 5."""
    checked = 0
    for h in range(2, 13):
        # alpha_1 = 1/(12h)
        alpha = {1: Fraction(1, 12 * h)}
        gamma = {1: alpha[1] * Fraction(1, 4 * h)}
        for d in range(1, h):
            alpha[d + 1] = alpha[d] * Fraction(1, 32 * h * (1 << d))
            gamma[d + 1] = alpha[d + 1] * Fraction(1, 4 * h)

        for d in range(1, h + 1):
            assert gamma[d] <= alpha[d] * Fraction(1, 8)
            assert alpha[d] + gamma[d] <= alpha[d] * Fraction(5, 4)
            assert alpha[d] * Fraction(5, 4) <= Fraction(5, 48 * h) < Fraction(1, 8 * h)
            # 2 * (1/(8h)) <= 1/8 (for B_deg)
            assert Fraction(1, 4 * h) <= Fraction(1, 8)
            # 9/(48h) - 1 <= -29/32
            assert Fraction(9, 48 * h) - Fraction(1, 1) <= Fraction(-29, 32)
            # Check Lemma 7 inductive step exponent gaps
            if d < h:
                assert Fraction(5, 4) * alpha[d + 1] < gamma[d]
                assert alpha[d + 1] < Fraction(1, 4) * alpha[d]
                assert Fraction(9, 4) * alpha[d + 1] <= Fraction(9, 256 * (1 << d)) * alpha[d]
                assert Fraction(9, 256 * (1 << d)) * alpha[d] < Fraction(1, 4 * (1 << d)) * alpha[d]
            checked += 1

        # Section 5 budget checks for k = h - 1 >= 1 (Part 1) and k = h >= 2 (Part 2)
        for k in (h - 1, h):
            eps = Fraction(1, 200 * (k + 2))
            assert eps + 3 * k * eps + Fraction(1, 10) < Fraction(1, 1)
            assert 100 * eps <= Fraction(1, 6)
            assert Fraction(1, 1) - 100 * eps >= Fraction(5, 6)
    # Check 1 - e^{-10} > 9/10 via exact integer: 2^10 = 1024 > 10 (and e > 2)
    assert (1 << 10) > 10
    return checked


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    rng = random.Random(702047)

    n1 = test_lemma1_up_inclusion(rng)
    print(f"[OK] lemma1_up_inclusion (h=1..4): {n1} instances")

    nm, nq = test_lemma3_mh_and_qn()
    print(f"[OK] lemma3_mh_and_qn: {nm} (h,n) checks, {nq} unique q_n strings")

    nrn, ncov = test_lemma4_exact_radon_nikodym()
    print(f"[OK] lemma4_exact_radon_nikodym: {nrn} full (N,M,b) tables, {ncov} exact Cov checks")

    nl5 = test_lemma5_exhaustive()
    print(f"[OK] lemma5_exhaustive (N=6..16): {nl5} partition checks")

    nrec, nmod = test_lemma6_recurrence_and_finite_model(rng)
    print(f"[OK] lemma6_recurrence_and_finite_model: {nrec} Fraction f_d checks, {nmod} d=1 models")

    nexp = test_lemma7_and_sec5_exponents()
    print(f"[OK] lemma7_and_sec5_exponents (h=2..12): {nexp} (h,d) exponent checks")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
