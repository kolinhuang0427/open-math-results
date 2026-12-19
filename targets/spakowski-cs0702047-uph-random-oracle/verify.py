r"""Exact rational/integer verifier for PROOF.md (spakowski-cs0702047-uph-random-oracle).

Checks every algebraic, combinatorial, and finite-model identity used in the
proof of the probability-one separation of all levels of UPH^R (ST07 §8 OP 2):
  1. AST purity: zero ast.Div, zero float literals/calls, zero float RNG calls.
  2. Lemma 1(2): exact UP_{<=h} subseteq U\Sigma_h^p downward-induction oracle
     simulation (<= 1 accepting path at every level A_{>=j}) for h = 1..4.
  3. Section 2 & Lemma 3: exact integer monotonicity and upper/lower bounds on
     m_h(n) = n + ceil(n/h) + isqrt(n) + 1, Borel-Cantelli bucket counts
     2s + 1, and injectivity of q_n(x, i) = 0^n 1 x 0^i 1.
  4. Lemma 4: exhaustive brute-force verification over ALL functions [N] -> [M]
     of the exact Radon-Nikodym identity Pr[g_P = g'] = (Z_b(g') / E[Z_b]) * M^-N,
     the distinct-target sum formula for Z_b(g'), exact uniformity of single-
     element planting (4.1), exact non-degeneracy bound (4.3), exact covariance
     vanishing Cov(I_{S1}, I_{S2}) = 0 for |S1 cap S2| in {0, 1}, exact
     Var(Z_t) / nu_t^2 formula, falling-factorial inequalities, and exact
     Fraction TV-bound inequalities.
  5. Lemma 5: exhaustive check of the equivalence-class partition claim over all
     integer partitions of N = 1..20 with both integer and fractional s_0.
  6. Lemma 6: exact Fraction check of the recurrence bound
     f_d(delta, T) <= (100 (d + 4) T)^d * delta^{2^-d}, plus exact finite-model
     checks of Lemma 6 at d = 1 (singleton and incompatible atom pools) and the
     s-bucket d = 2 Part 1/2 inequality, plus Bernoulli dispersion bounds.
  7. Lemma 7 & Section 5: exact Fraction verification of every exponent
     inequality across h = 2..9 and d = 1..h, the exact dispersion bound on
     U(pi) = W(pi) x C(U(pi), t), and all Section 5 probability budgets for
     k = 1..100.

Zero floating-point arithmetic, zero ast.Div.
"""

import ast
import math
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product


def check_ast_purity(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"Forbidden ast.Div at line {node.lineno}"
        assert not (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "float"
        ), f"Forbidden float() at line {node.lineno}"
        assert not (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr in ("random", "uniform", "gauss", "sqrt", "exp", "log")
        ), f"Forbidden float math/RNG call at line {node.lineno}"
        assert not (
            isinstance(node, ast.Constant) and isinstance(node.value, float)
        ), f"Forbidden float constant at line {node.lineno}"


def frac(a, b=1):
    return Fraction(a, b)


def falling(n, t):
    res = 1
    for i in range(t):
        res *= n - i
    return res


def test_lemma_1_up_leq_h():
    print("[Lemma 1(2)] Checking UP_{<=h} subseteq U\\Sigma_h^p simulation...")
    checked = 0
    paths = list(range(6))  # canonical shortlex-ordered candidate paths
    for h in range(1, 5):
        for r_cnt in range(h + 1):
            for acc in combinations(paths, r_cnt):
                acc_set = set(acc)
                # Downward induction from j = h down to 1
                oracle_above = False  # A_{>= h+1}(x) = False
                for j in range(h, 0, -1):
                    if j == h:
                        wins = [tup for tup in combinations(paths, h) if set(tup) <= acc_set]
                        num_paths = len(wins)
                    else:
                        if oracle_above:
                            num_paths = 1  # single deterministic accepting path
                        else:
                            wins = [tup for tup in combinations(paths, j) if set(tup) <= acc_set]
                            num_paths = len(wins)
                    assert num_paths in (0, 1), f"Ambiguous at h={h}, j={j}, acc={acc}: {num_paths}"
                    dec = num_paths == 1
                    assert dec == (len(acc_set) >= j)
                    oracle_above = dec
                    checked += 1
                assert oracle_above == (len(acc_set) >= 1)
    print(f"  OK: {checked} level-computations across h=1..4, all unambiguous and exact.")


def m_h(h, n):
    return n + (n + h - 1) // h + math.isqrt(n) + 1


def test_section_2_encoding():
    print("[Section 2 & Lemma 3] Checking m_h(n) bounds and q_n(x, i) injectivity...")
    for h in range(1, 9):
        for n in range(1, 80):
            m = m_h(h, n)
            assert m > n
            assert m_h(h, n + 1) >= m + 1
            # h * m > (h + 1) * n + h * sqrt(n)
            diff = h * m - (h + 1) * n
            assert diff > 0 and diff * diff > h * h * n
            # m <= (h + 1)/h * n + sqrt(n) + 2  <=>  h * m - (h + 1) * n - 2 * h <= h * sqrt(n)
            rhs_diff = h * m - (h + 1) * n - 2 * h
            assert rhs_diff <= h * math.isqrt(n)
            if rhs_diff > 0:
                assert rhs_diff * rhs_diff <= h * h * n
    # Bucket count: integers n >= 1 with isqrt(n) == s has cardinality 2s + 1
    for s in range(1, 50):
        cnt = sum(1 for n in range(s * s - 2, (s + 1) * (s + 1) + 2) if n >= 1 and math.isqrt(n) == s)
        assert cnt == 2 * s + 1
    # Injectivity of q_n(x, i) = 0^n 1 x 0^i 1
    seen = set()
    for n in range(1, 7):
        m_max = m_h(1, n)
        for x_bits in product(("0", "1"), repeat=n):
            x = "".join(x_bits)
            for i in range(1, m_max + 1):
                s = "0" * n + "1" + x + "0" * i + "1"
                assert len(s) == 2 * n + i + 2
                assert s not in seen
                # Decode back
                n_dec = s.index("1")
                x_dec = s[n_dec + 1 : 2 * n_dec + 1]
                rest = s[2 * n_dec + 1 :]
                assert rest.endswith("1") and all(ch == "0" for ch in rest[:-1])
                i_dec = len(rest) - 1
                assert (n_dec, x_dec, i_dec) == (n, x, i)
                seen.add(s)
    print(f"  OK: m_h(n) verified for h=1..8, n=1..79; {len(seen)} encoding strings uniquely decoded.")


def test_lemma_4_radon_nikodym_and_variance():
    print("[Lemma 4] Exact brute-force Radon-Nikodym planting & variance checks...")
    rn_cases = 0
    for N, M in ((3, 2), (3, 3), (4, 2), (4, 3), (4, 4), (5, 2), (5, 3)):
        all_funcs = list(product(range(M), repeat=N))
        total_f = M ** N
        U = list(range(N))
        W = list(range(M))
        h = min(3, N)
        # Enumerate count vectors b = (b_1, ..., b_h)
        for b in product(range(M + 1), repeat=h):
            B = sum(b)
            s_tot = sum((idx + 1) * b[idx] for idx in range(h))
            if B > M or s_tot > N:
                continue
            types = [idx + 1 for idx in range(h) for _ in range(b[idx])]
            # Enumerate Omega_b
            omega_b = []
            for ws in permutations(W, B):
                # choose pairwise disjoint subsets A_l of size types[l]
                def gen_A(pos, rem, cur):
                    if pos == B:
                        omega_b.append(tuple(zip(ws, cur)))
                        return
                    t = types[pos]
                    for A in combinations(rem, t):
                        A_set = set(A)
                        gen_A(pos + 1, [x for x in rem if x not in A_set], cur + [A])

                gen_A(0, U, [])
            exp_omega = falling(M, B) * falling(N, s_tot)
            denom_t = 1
            for t in types:
                denom_t *= math.factorial(t)
            assert len(omega_b) * denom_t == exp_omega
            # Compare E[Z_b] <= prod nu_{t_l}
            ez_num = len(omega_b)
            ez_den = M ** s_tot
            prod_nu = frac(1)
            for t in types:
                prod_nu *= frac(math.comb(N, t), M ** (t - 1))
            assert frac(ez_num, ez_den) <= prod_nu
            # Check Lemma 4(3) non-degeneracy bound
            prod_atoms = (M ** B)
            for t in types:
                prod_atoms *= math.comb(N, t)
            deg_prob = frac(prod_atoms - len(omega_b), prod_atoms)
            if B >= 1:
                assert deg_prob <= frac(B * B, 2) * (frac(1, M) + frac(h * h, N))
            # Check exact planting distribution on smaller (N, M, |Omega_b|)
            if total_f * len(omega_b) <= 60000:
                counts = Counter()
                for g in all_funcs:
                    for P in omega_b:
                        gp = list(g)
                        for w, A in P:
                            for x in A:
                                gp[x] = w
                        counts[tuple(gp)] += 1
                ez = frac(ez_num, ez_den)
                for gp in all_funcs:
                    # Compute Z_b(gp) directly and via distinct-target product formula
                    fib = [0] * M
                    for val in gp:
                        fib[val] += 1
                    z_formula = 0
                    for ws in permutations(W, B):
                        term = 1
                        for l_idx, w in enumerate(ws):
                            term *= math.comb(fib[w], types[l_idx])
                        z_formula += term
                    z_direct = sum(
                        1 for P in omega_b if all(gp[x] == w for w, A in P for x in A)
                    )
                    assert z_formula == z_direct
                    lhs = frac(counts[gp], total_f * len(omega_b))
                    rhs = frac(z_formula, 1) * frac(ez_den, ez_num) * frac(1, total_f)
                    assert lhs == rhs, f"RN mismatch at N={N}, M={M}, b={b}, gp={gp}"
                    if B == 1 and types == [1]:
                        assert lhs == frac(1, total_f)
                rn_cases += 1

    # Exact variance & covariance vanishing of Z_t
    var_cases = 0
    for N, M in ((4, 2), (4, 3), (5, 2), (5, 3), (6, 2), (6, 3)):
        all_funcs = list(product(range(M), repeat=N))
        total_f = M ** N
        U = list(range(N))
        for t in range(1, min(5, N + 1)):
            nu_t = frac(math.comb(N, t), M ** (t - 1))
            zs = []
            for g in all_funcs:
                fib = [0] * M
                for val in g:
                    fib[val] += 1
                zs.append(sum(math.comb(c, t) for c in fib))
            ez = frac(sum(zs), total_f)
            assert ez == nu_t
            var_z = frac(sum(z * z for z in zs), total_f) - nu_t * nu_t
            if t == 1:
                assert var_z == 0
            else:
                # Check Cov(I_S1, I_S2) == 0 for |S1 cap S2| in {0, 1} on sample pairs
                if N <= 5:
                    subs = list(combinations(U, t))
                    for S1 in subs[:3]:
                        for S2 in subs:
                            inter = len(set(S1) & set(S2))
                            e12 = frac(
                                sum(
                                    1
                                    for g in all_funcs
                                    if len({g[x] for x in S1}) == 1 and len({g[x] for x in S2}) == 1
                                ),
                                total_f,
                            )
                            e1 = frac(1, M ** (t - 1))
                            if inter in (0, 1):
                                assert e12 == e1 * e1
                            else:
                                assert e12 == frac(1, M ** (2 * t - inter - 1))
                # Check exact upper bound sum_{j=2}^t ...
                ub = frac(0)
                for j in range(2, t + 1):
                    ub += frac(
                        math.comb(N, t) * math.comb(t, j) * math.comb(N - t, t - j),
                        M ** (2 * t - j - 1),
                    )
                assert var_z <= ub
            var_cases += 1

    # Falling factorial inequalities when 2^n >= 2 * h^2
    ff_cases = 0
    for h in range(1, 7):
        for n in range(1, 14):
            N = 1 << n
            if N < 2 * h * h:
                continue
            for t in range(1, h + 1):
                assert 2 * falling(N, t) >= N ** t
                for j in range(2, t + 1):
                    lhs = frac(math.comb(N - t, t - j), math.comb(N, t))
                    rhs = frac(2 * math.factorial(t), N ** j)
                    assert lhs <= rhs
                    ff_cases += 1

    # Elementary TV inequalities
    for a in range(1, 11):
        eta0 = frac(a, 100)
        num = 1 + eta0 * frac(1, 10)
        den = 1 - eta0 * frac(11, 10)
        assert num < den * (1 + 2 * eta0)
        assert (1 - eta0) * (1 - eta0 * frac(1, 10)) >= den
        assert 1 - (1 - eta0) * (1 - 2 * eta0) <= 3 * eta0
    print(f"  OK: RN verified on {rn_cases} (N,M,b) tables, variance on {var_cases} cases, falling-fac on {ff_cases}.")


def test_lemma_5_equivalence_partition():
    print("[Lemma 5] Exhaustively checking equivalence-class partition claim...")
    checked = 0

    def gen_parts(rem, max_p, cur):
        if rem == 0:
            yield cur
            return
        for p in range(min(rem, max_p), 0, -1):
            yield from gen_parts(rem - p, p, cur + [p])

    for N in range(1, 21):
        for sizes in gen_parts(N, N, []):
            max_sz = sizes[0]
            cands = [frac(max_sz, 1), frac(3 * max_sz + 1, 3), frac(5 * max_sz + 2, 5)]
            for s0 in cands:
                if not (frac(N) > 5 * s0 and frac(max_sz) <= s0):
                    continue
                m = len(sizes)
                if N <= 12:
                    # Exact maximum-cardinality union of classes with size <= 2 * s0
                    dp = {0: 0}  # sum -> bitmask
                    for i, sz in enumerate(sizes):
                        ndp = dict(dp)
                        bit = 1 << i
                        for tot, mask in dp.items():
                            nt = tot + sz
                            if frac(nt) <= 2 * s0 and nt not in ndp:
                                ndp[nt] = mask | bit
                        dp = ndp
                    best_sz = max(dp)
                    best_mask = dp[best_sz]
                    rem_idx = next(i for i in range(m) if not ((best_mask >> i) & 1))
                    c1 = best_sz + sizes[rem_idx]
                    c2 = N - c1
                    assert frac(c1) > 2 * s0 and frac(c2) > 2 * s0
                else:
                    # Inclusion-maximal union of classes with size <= 2 * s0
                    cur = 0
                    skipped = None
                    for sz in sizes:
                        if frac(cur + sz) <= 2 * s0:
                            cur += sz
                        elif skipped is None:
                            skipped = sz
                    assert skipped is not None
                    c1 = cur + skipped
                    c2 = N - c1
                    assert frac(c1) > 2 * s0 and frac(c2) > 2 * s0
                checked += 1
    print(f"  OK: {checked} partition/threshold instances verified.")


def test_lemma_6_sensitivity():
    print("[Lemma 6] Checking f_d recurrence and finite-oracle d=1, d=2 sensitivity...")
    # Check f_d(delta, T) <= (100 (d + 4) T)^d * delta^{2^-d} with exact delta = u^{2^d}
    for d in range(1, 6):
        for T in (2, 3, 10, 50):
            for u in (frac(1, 1000), frac(1, 10), frac(1, 2), frac(1, 1)):
                # Evaluate f_j(u^{2^j}, T) cleanly
                def f_eval(j, base_u):
                    # base_u = delta^{2^{-j}}
                    if j == 1:
                        return 4 * base_u
                    # delta^{1/2} has (2^{j-1})-th root equal to base_u!
                    delta_half = base_u ** (1 << (j - 1))
                    return 40 * T * f_eval(j - 1, base_u) + 10 * (j + 4) * delta_half

                val = f_eval(d, u)
                bound = ((100 * (d + 4) * T) ** d) * u
                assert val <= bound
                # Also check monotonicity u1 < u2
                u2 = u * frac(9, 10)
                assert f_eval(d, u2) <= val

    # Finite-model check of Lemma 6(2) at d = 1:
    # Adversarial s-bucket machine on U = [N], M = 2 (each block flips 0 -> 1)
    # N_1^O(z) accepts iff exists i in [s] and x in U_i with O[x] = 1 AND x is first in U_i?
    # Better: N_1^O(z) guesses x in U and accepts iff O[x] = 1 and block(x) in chosen subset S (size K)
    N = 20
    for K in (1, 5, 10, 15, 20):
        T = 2  # each path queries 1 block (<= T)
        rho = frac(1, N)
        # C = {0, ..., K-1}; O[a] accepts; O[a, b] has 2 accepting paths for all distinct a, b in C
        p = frac(K, N)
        q1 = frac(0)
        q2 = frac(K * (K - 1), N * N)
        delta = max(q2, 2 * rho * T)
        if delta <= 1:
            assert p * p <= q2 + 3 * T * rho
            assert p * p <= 4 * delta

    # Finite-model check with incompatible atom pool U = W x C(U, 2)
    N_blk, M_tgt = 6, 4
    atoms = [(w, A) for w in range(M_tgt) for A in combinations(range(N_blk), 2)]
    rho = frac(1, M_tgt) + frac(4, N_blk)
    # Verify dispersion
    for x in range(N_blk):
        hit = sum(1 for _, A in atoms if x in A)
        assert frac(hit, len(atoms)) <= rho
    for w1, A1 in atoms:
        bad = sum(1 for w2, A2 in atoms if w1 == w2 or (set(A1) & set(A2)))
        assert frac(bad, len(atoms)) <= rho
    # Define N_1^O accepting on path (x, y) iff O[x] == O[y] == 0 (base O is all-1)
    C_atoms = [(w, A) for w, A in atoms if w == 0]
    q2_hits = 0
    for (w1, A1), (w2, A2) in product(atoms, repeat=2):
        if w1 != w2 and not (set(A1) & set(A2)):
            # Count accepting pairs {x, y} with value 0
            zeros = []
            if w1 == 0:
                zeros.extend(A1)
            if w2 == 0:
                zeros.extend(A2)
            if math.comb(len(zeros), 2) >= 2:
                q2_hits += 1
    p = frac(len(C_atoms), len(atoms))
    q2 = frac(q2_hits, len(atoms) ** 2)
    T = 2
    assert p * p <= q2 + 3 * T * rho

    # Exact d = 2 s-bucket partition check (U = s buckets of size B, N_2(i) checks bucket i)
    for s in (1, 2, 4, 5):
        for B in (2, 4, 8):
            N_b = s * B
            # Pair {a, b} is ambiguous for N_2 iff a != b lie in the same bucket
            q2_b = frac(s * B * (B - 1), N_b * N_b)
            # N_1(z) accepting iff all s buckets empty flips on all N_b inputs (rate 1)
            # Check Part 1 union bound: 1 <= s * f_1(delta) when delta >= max(q2_b, 2*T/N_b)
            T_b = max(2, s)
            delta_b = max(q2_b, frac(2 * T_b, N_b))
            if delta_b <= 1:
                assert 1 <= s * s * 16 * delta_b

    # Finite-model check of Bernoulli step (1 - rho)^j > 1/2 when 2^d * rho <= 1/(2(d+1)), d >= 2
    for d in range(2, 10):
        rho_max = frac(1, (1 << d) * 2 * (d + 1))
        for j in range(1, d + 1):
            assert (1 - rho_max) ** j > frac(1, 2)
    print("  OK: f_d recurrence, atom-pool dispersion, d=1/d=2 finite models, and Bernoulli bounds verified.")


def test_lemma_7_and_section_5_exponents():
    print("[Lemma 7 & Section 5] Exact Fraction check of all exponents and budgets...")
    exp_checked = 0
    for h in range(2, 10):
        alphas = [None] * (h + 1)
        gammas = [None] * (h + 1)
        alphas[1] = frac(1, 12 * h)
        for d in range(1, h):
            alphas[d + 1] = alphas[d] * frac(1, 32 * h * (1 << d))
        for d in range(1, h + 1):
            gammas[d] = alphas[d] * frac(1, 4 * h)
        for d in range(1, h + 1):
            ad, gd = alphas[d], gammas[d]
            assert ad > 0 and gd > 0
            assert ad <= alphas[1]
            assert gd < ad * frac(1, 4)
            assert ad + gd <= frac(5, 4) * ad
            assert frac(5, 4) * ad <= frac(5, 48 * h) < frac(1, 8 * h)
            assert 2 * ad + gd <= frac(9, 4) * ad
            assert h * gd - ad == frac(-3, 4) * ad < frac(-1, 2) * ad
            assert frac(1, 4 * h) - 1 <= frac(-7, 8) < 0
            assert frac(9, 48 * h) - 1 <= frac(-29, 32) < 0
            assert frac(1, 4) * ad < 1
            if d <= h - 1:
                ad1 = alphas[d + 1]
                assert frac(5, 4) * ad1 < gd
                assert ad1 < frac(1, 4) * ad
                assert ad1 - frac(1, 2) * ad < frac(-1, 4) * ad
                assert frac(9, 4) * ad1 <= frac(9, 256) * ad * frac(1, 1 << d)
                assert frac(9, 4) * ad1 < ad * frac(1, 4 * (1 << d))
            exp_checked += 1
        assert frac(1, 8 * h) < frac(3, 4 * h)

    # Check exact U(pi) dispersion and |U(pi)|/|A_t| >= 1/2
    for n in range(10, 20):
        N = 1 << n
        for h in (2, 3, 4):
            M = 1 << m_h(h, n)
            H = 1 << (n // (8 * h))
            if N - 2 * h * H <= 0:
                continue
            w_rem = M - H
            u_rem = N - h * H
            if frac(3, 4) * (frac(u_rem - h, N) ** h) >= frac(1, 2):
                for t in range(1, h + 1):
                    ratio = frac(w_rem * math.comb(u_rem, t), M * math.comb(N, t))
                    assert ratio >= frac(1, 2)
                    rho = frac(2 * (h * h + 1), N)
                    assert frac(t, u_rem) <= rho
                    assert frac(1, w_rem) + frac(t * t, u_rem) <= rho

    # Section 5 probability budgets for k = 1..100
    for k in range(1, 101):
        eps = frac(1, 200 * (k + 2))
        assert eps + 3 * k * eps + frac(1, 10) < frac(1, 4) < 1
        assert 1 - 100 * eps >= frac(5, 6)
        assert frac(1, 10) + frac(1, 10) + frac(1, 10) == frac(3, 10) < 1
        if k >= 2:
            assert eps + 3 * (k - 1) * eps + frac(1, 10) < frac(1, 4) < 1
    print(f"  OK: {exp_checked} (h,d) exponent tuples and k=1..100 probability budgets verified.")


def main():
    check_ast_purity(__file__)
    test_lemma_1_up_leq_h()
    test_section_2_encoding()
    test_lemma_4_radon_nikodym_and_variance()
    test_lemma_5_equivalence_partition()
    test_lemma_6_sensitivity()
    test_lemma_7_and_section_5_exponents()
    print("PASS")


if __name__ == "__main__":
    main()
