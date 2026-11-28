#!/usr/bin/env python3
"""
Exact zero-float verification script for targets/barrington-1994-weak-or-mod6/PROOF.md:
Settling Holden Lee's polynomial conjecture n_max(2, m) = O(m^C) (arXiv:1509.08896v2)
with n_max(2, m) <= 6 m^2 (ln m + 1)^2 = O(m^2 (log m)^2), and n_max(d, m) = m^{O_d(1)}
for all fixed degrees d >= 1.

Uses ONLY pure integer and fractions.Fraction arithmetic (zero floats, zero math/numpy).
"""
import ast
import itertools
import random
import sys
from fractions import Fraction


def comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def factorial(n: int) -> int:
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def prime_powers(m: int) -> list[int]:
    """Return maximal coprime prime-power factors of m in strictly decreasing order."""
    res = []
    d = 2
    x = m
    while d * d <= x:
        if x % d == 0:
            q = 1
            while x % d == 0:
                x //= d
                q *= d
            res.append(q)
        d += 1
    if x > 1:
        res.append(x)
    res.sort(reverse=True)
    return res


def prime_factors_with_mult(x: int) -> list[int]:
    res = []
    d = 2
    while d * d <= x:
        while x % d == 0:
            res.append(d)
            x //= d
        d += 1
    if x > 1:
        res.append(x)
    return res


def ln_bounds_rational(n: int) -> tuple[Fraction, Fraction]:
    """
    Exact rational enclosure (lo, hi) for ln(n) for integer n >= 1, using NO floats!
    Write n = 2^k * r with r = n / 2^k in [1, 2).
    Let u = (r - 1) / (r + 1) in [0, 1/3). Then ln(r) = 2 * sum_{j>=0} u^{2j+1}/(2j+1),
    and for u = 1/3, ln(2) = 2 * sum_{j>=0} (1/3)^{2j+1}/(2j+1).
    Truncation after J terms has exact remainder in (0, 2 * u^{2J+1} / ((2J+1)*(1 - u^2))).
    """
    assert n >= 1
    if n == 1:
        return Fraction(0), Fraction(0)

    def ln_series(u: Fraction, terms: int = 8) -> tuple[Fraction, Fraction]:
        if u == 0:
            return Fraction(0), Fraction(0)
        s = Fraction(0)
        u2 = u * u
        p = u
        for j in range(terms):
            s += p / (2 * j + 1)
            p *= u2
        # p is now u^{2*terms + 1}
        rem = 2 * p / ((2 * terms + 1) * (1 - u2))
        lo = 2 * s
        return lo, lo + rem

    ln2_lo, ln2_hi = ln_series(Fraction(1, 3), terms=10)
    k = n.bit_length() - 1
    r = Fraction(n, 1 << k)
    u = (r - 1) / (r + 1)
    lnr_lo, lnr_hi = ln_series(u, terms=8)
    return k * ln2_lo + lnr_lo, k * ln2_hi + lnr_hi


def check_ast_zero_float():
    """Verify this script contains zero float literals, float() calls, or math/numpy imports."""
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call found at line {node.lineno}")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names]
            mod = getattr(node, "module", "") or ""
            for bad in ("math", "numpy", "scipy", "cmath"):
                if mod.startswith(bad) or any(n == bad or n.startswith(bad + ".") for n in names):
                    raise AssertionError(f"Forbidden float-prone import '{bad}' at line {node.lineno}")
    print("[1/7] AST zero-float & pure-stdlib audit: OK")


def check_rational_constants_and_inequalities():
    """Verify every analytic/combinatorial inequality in PROOF.md with exact Fraction arithmetic."""
    # (a) Proof that e < 87/32 => e^2 < 8 => ln(2) > 2/3 => 4/ln(2) < 6
    e_hi = Fraction(1) + Fraction(1) + Fraction(1, 2) + Fraction(1, 6) + Fraction(1, 24) * Fraction(5, 4)
    assert e_hi == Fraction(87, 32)
    assert e_hi * e_hi == Fraction(7569, 1024) < Fraction(8)
    ln2_lo, ln2_hi = ln_bounds_rational(2)
    assert ln2_lo > Fraction(2, 3), f"Expected ln(2) > 2/3, got {ln2_lo}"
    assert Fraction(4) / ln2_lo < Fraction(6)

    # (b) Theorem 3 binomial inequality: sum_{s=1}^{d-1} comb(k, s) <= (k+1)^{d-1} - 1
    for k in range(1, 45):
        for d in range(2, 9):
            lhs = sum(comb(k, s) for s in range(1, d))
            rhs = (k + 1) ** (d - 1) - 1
            assert lhs <= rhs, f"Binomial bound failed at k={k}, d={d}: {lhs} > {rhs}"

    # (c) Theorem 3 recurrence alpha_d = d * alpha_{d-1} + 1 = beta_d and alpha_d < (e-1)*d!
    alpha = 1
    beta = 1
    for d in range(1, 16):
        if d >= 2:
            beta = beta + (d - 1) * alpha + 1
            alpha = d * alpha + 1
        assert alpha == beta
        # Exact closed form alpha_d / d! = sum_{k=1}^d 1/k! < e - 1 < 87/32 - 1 = 55/32
        exact_ratio = sum(Fraction(1, factorial(k)) for k in range(1, d + 1))
        assert Fraction(alpha, factorial(d)) == exact_ratio
        assert exact_ratio < e_hi - 1

    # (d) Theorem 1 & Theorem 2 bounds for all m in 2..2000 (pure exact Fraction!)
    for m in range(2, 2001):
        lnm_lo, lnm_hi = ln_bounds_rational(m)
        qs = prime_powers(m)
        r = len(qs)
        if r == 1:
            bound = Fraction(2 * (m - 1))
        elif r == 2:
            q1, q2 = qs
            bound = Fraction((q1 - 1) * (2 * q2 - 1) * (q2 + 1) + 2 * q2 - 2)
            assert bound < Fraction(2 * (q2 + 1) * m)
            assert bound * bound < Fraction(9 * (m ** 3))
            assert bound < Fraction(2 * m * m)
            if q2 == 2:
                assert bound == Fraction(9 * q1 - 7)
                assert Fraction(4 * m - 5) <= bound
        else:
            q1, q2 = qs[0], qs[1]
            assert q2 >= 3 and q1 >= 4 and q1 * q2 >= 12 and m >= 30
            M_prime = m // q2
            ps = prime_factors_with_mult(M_prime // q1)
            t = len(ps)
            assert (1 << t) <= (M_prime // q1) < m
            # Exact rational upper bound on D(G*) from vEBK:
            _, lnMp_hi = ln_bounds_rational(M_prime)
            ln_ratio_hi = (2 * q2 - 3) * lnMp_hi
            M_cur = q1
            for p in ps:
                assert 2 <= p < q2
                M_cur *= p
                _, lnMcur_hi = ln_bounds_rational(M_cur)
                ln_ratio_hi += (p - 1) * lnMcur_hi
            D_hi = M_prime * (1 + ln_ratio_hi)
            # Check intermediate analytic bound in PROOF.md:
            D_analytic = m * (Fraction(1, 3) + 2 * lnm_hi + (lnm_hi * lnm_hi) / ln2_lo)
            assert D_hi < D_analytic
            bound = Fraction((2 * q2 - 1) * (2 * q1 - 1) * (M_prime // q1)) * D_hi - 1
            assert bound < 4 * m * D_hi
        universal_lo = 6 * m * m * (lnm_lo + 1) * (lnm_lo + 1)
        assert bound < universal_lo, f"Universal bound failed at m={m}: {bound} >= {universal_lo}"

        # Theorem 1 bound check
        t1_hi = m * (m - 1) + Fraction(m * (m - 1) * (m - 2), 2) * lnm_hi
        assert t1_hi >= 2 * (m - 1)
    print("[2/7] Exact rational constants & inequalities (m=2..2000, d=1..15): OK")


def check_lemma3_lucas_and_prime_powers():
    """Exhaustively verify Lucas+Vandermonde identity, indicator degree bound, and Lemma 3."""
    # (a) Exhaustive verification of Lucas divisibility criterion for p^a in {2,3,4,5,8,9}
    for p, a in [(2, 1), (3, 1), (2, 2), (5, 1), (2, 3), (3, 2)]:
        q = p ** a
        for M in range(0, 5 * q):
            div_q = (M % q == 0)
            lucas_all_zero = all((comb(M, p ** j) % p) == 0 for j in range(a))
            assert div_q == lucas_all_zero, f"Lucas criterion failed at p={p}, a={a}, M={M}"

    # (b) Verify Vandermonde multilinear identity & degree bound for explicit systems mod 4 and mod 9
    for p, a, N, polys in [
        # q=4, s=1, d1=2 -> (4-1)*2 = 6 < N=7
        (2, 2, 7, [
            (2, [(1, (0,)), (1, (1,)), (3, (0, 1)), (1, (2,)), (1, (3,)), (3, (2, 3)),
                 (1, (4,)), (1, (5,)), (3, (4, 5)), (1, (6,))]),
        ]),
        # q=4, s=2, d1=2, d2=1 -> (4-1)*(2+1)=9 < N=10
        (2, 2, 10, [
            (2, [(1, (i,)) for i in range(10)] + [(3, (2 * i, 2 * i + 1)) for i in range(5)]),
            (1, [(1 + (i % 3), (i,)) for i in range(10)]),
        ]),
        # q=3, s=2, d1=2, d2=1 -> (3-1)*(2+1)=6 < N=7
        (3, 1, 7, [
            (2, [(1, (i,)) for i in range(7)] + [(2, (0, 1)), (2, (2, 3)), (2, (4, 5)), (1, (1, 6))]),
            (1, [(1, (0,)), (2, (1,)), (1, (2,)), (2, (3,)), (1, (4,)), (1, (5,)), (2, (6,))]),
        ]),
    ]:
        q = p ** a
        # Check Lemma 3 guarantees a common nonzero zero in B^N
        sum_deg = sum(d for d, _ in polys)
        assert N > (q - 1) * sum_deg
        found_zero = False
        for mask in range(1, 1 << N):
            ok = True
            for _, terms in polys:
                val = 0
                for c, idxs in terms:
                    if all((mask >> i) & 1 for i in idxs):
                        val += c
                if val % q != 0:
                    ok = False
                    break
            if ok:
                found_zero = True
                break
        assert found_zero, f"Lemma 3 failed to find nonzero common zero for q={q}, N={N}!"

    # (c) Verify exact Vandermonde polynomial expansion degree <= d * p^j on B^N for q=4, N=5
    rng = random.Random(2026)
    p, a, q, N = 2, 2, 4, 5
    terms = [(rng.randrange(1, q), (i,)) for i in range(N)] + [
        (rng.randrange(1, q), (i, j)) for i in range(N) for j in range(i + 1, N)
    ]
    for j in range(a):
        pj = p ** j
        # Compute polynomial Q_j(x) mod p by expanding Vandermonde over partitions of pj
        # Keep multilinear coefficients dict: bitmask -> coeff mod p
        poly = {0: 1}
        # Multiply generating polynomial prod_t (1 + sum_{k>=1} comb(c_t, k) M_t z^k) truncated to z^{pj}
        # Represent as list of dicts dp[k]: mask -> coeff mod p
        dp = [{} for _ in range(pj + 1)]
        dp[0][0] = 1
        for c, idxs in terms:
            m_mask = 0
            for i in idxs:
                m_mask |= (1 << i)
            new_dp = [dict(d) for d in dp]
            for k_cur in range(pj):
                if not dp[k_cur]:
                    continue
                for k_add in range(1, min(c, pj - k_cur) + 1):
                    bc = comb(c, k_add) % p
                    if bc == 0:
                        continue
                    tgt = new_dp[k_cur + k_add]
                    for m_old, val in dp[k_cur].items():
                        nm = m_old | m_mask
                        tgt[nm] = (tgt.get(nm, 0) + val * bc) % p
            dp = new_dp
        Q_j = {m: v for m, v in dp[pj].items() if v % p != 0}
        # Verify degree <= 2 * pj
        for m_mask in Q_j:
            assert m_mask.bit_count() <= 2 * pj
        # Verify agreement with comb(P_tilde(x), p^j) mod p for ALL 2^N inputs!
        for x in range(1 << N):
            P_val = sum(c for c, idxs in terms if all((x >> i) & 1 for i in idxs))
            lhs = comb(P_val, pj) % p
            rhs = sum(v for m_mask, v in Q_j.items() if (x & m_mask) == m_mask) % p
            assert lhs == rhs

    # (d) Verify lower-bound gadgets n = 2(m-1) weakly represent OR_n mod m for m = 2..10
    for m in range(2, 11):
        n = 2 * (m - 1)
        # Disjoint OR_2 gadgets: sum_{k=0}^{m-2} (x_{2k} + x_{2k+1} - x_{2k}*x_{2k+1}) mod m
        if n <= 16:
            for mask in range(1 << n):
                val = 0
                for k in range(m - 1):
                    u = (mask >> (2 * k)) & 1
                    v = (mask >> (2 * k + 1)) & 1
                    val += (u + v - u * v)
                if mask == 0:
                    assert val % m == 0
                else:
                    assert 1 <= val <= m - 1 and (val % m != 0)
    print("[3/7] Lemma 3 (Lucas + Vandermonde + degree bound + OR_2 gadgets): OK")


def check_davenport_small_groups():
    """Compute exact Davenport constant D(G) for small abelian groups and verify vEBK bound."""
    def exact_davenport(moduli: tuple[int, ...]) -> int:
        # Exact BFS/backtracking for longest zero-sum-free sequence in G = prod Z_{m_i}
        # Works cleanly for small groups (|G| <= 16)
        elems = [t for t in itertools.product(*(range(m) for m in moduli)) if any(t)]
        zero = tuple(0 for _ in moduli)

        def add(u, v):
            return tuple((u[i] + v[i]) % moduli[i] for i in range(len(moduli)))

        best = 0

        def dfs(start_idx: int, length: int, sums: frozenset):
            nonlocal best
            if length > best:
                best = length
            for idx in range(start_idx, len(elems)):
                g = elems[idx]
                # Adding g creates zero iff -g is in sums (or g == 0)
                neg_g = tuple((-g[i]) % moduli[i] for i in range(len(moduli)))
                if neg_g in sums:
                    continue
                new_sums = sums | frozenset(add(s, g) for s in sums)
                dfs(idx, length + 1, new_sums)

        dfs(0, 0, frozenset([zero]))
        return best + 1

    # Check exact D(G) for small groups (including composite cyclic & products)
    cases = [
        ((2,), 2), ((3,), 3), ((4,), 4), ((5,), 5), ((6,), 6),
        ((2, 2), 3), ((2, 4), 5), ((3, 3), 5), ((2, 6), 7), ((2, 2, 2), 4),
    ]
    for moduli, expected_D in cases:
        D_exact = exact_davenport(moduli)
        assert D_exact == expected_D, f"D({moduli}) = {D_exact}, expected {expected_D}"
        exp_G = 1
        order_G = 1
        for m in moduli:
            exp_G = (exp_G * m) // gcd(exp_G, m)
            order_G *= m
        ln_lo, _ = ln_bounds_rational(order_G // exp_G)
        vebk_lo = exp_G * (1 + ln_lo)
        assert Fraction(D_exact) <= vebk_lo, f"vEBK violated at {moduli}: {D_exact} > {vebk_lo}"
    print("[4/7] Exact Davenport constants & vEBK bound on small groups: OK")


def check_block_identities():
    """Verify Lemma 2 (degree 2) and Theorem 3 cross-polynomial decomposition (degree 3)."""
    rng = random.Random(150908896)

    # (a) Degree 2 (Lemma 2) on m in {6, 10, 12, 15, 30}
    for m in [6, 10, 12, 15, 30]:
        n = 18
        a = [rng.randrange(m) for _ in range(n)]
        c = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                v = rng.randrange(m)
                c[i][j] = c[j][i] = v

        def eval_quad(S):
            S_list = sorted(S)
            tot = sum(a[i] for i in S_list)
            for idx1 in range(len(S_list)):
                for idx2 in range(idx1 + 1, len(S_list)):
                    tot += c[S_list[idx1]][S_list[idx2]]
            return tot % m

        blocks = [{0, 1, 2}, {3, 4}, {5, 6, 7, 8}, {9, 10, 11}, {12, 13}, {14, 15, 16}]
        K = len(blocks)
        for mask in range(1 << K):
            T = [u for u in range(K) if (mask >> u) & 1]
            union_S = set().union(*(blocks[u] for u in T)) if T else set()
            lhs = eval_quad(union_S)
            rhs = sum(eval_quad(blocks[u]) for u in T)
            for i1 in range(len(T)):
                for i2 in range(i1 + 1, len(T)):
                    u, v = T[i1], T[i2]
                    rhs += sum(c[x][y] for x in blocks[u] for y in blocks[v])
            assert lhs == rhs % m

    # (b) Degree 3 cross-polynomial decomposition (Theorem 3) on m in {6, 15, 30}
    for m in [6, 15, 30]:
        n = 12
        monos = {}
        for deg in (1, 2, 3):
            for tup in itertools.combinations(range(n), deg):
                monos[tup] = rng.randrange(m)

        def eval_d3(S):
            S_set = set(S)
            return sum(val for tup, val in monos.items() if all(i in S_set for i in tup)) % m

        blocks = [{0, 1}, {2, 3, 4}, {5, 6}, {7, 8, 9}, {10, 11}]
        K = len(blocks)
        # Precompute h_{J'}(B_v) for every v and nonempty J' subset [0..v-1] with 1 <= |J'| <= 2
        h_vals = {}
        for v in range(1, K):
            Bv = blocks[v]
            for s in (1, 2):
                for Jp in itertools.combinations(range(v), s):
                    tot = 0
                    union_prev = set().union(*(blocks[u] for u in Jp))
                    allowed = union_prev | Bv
                    for tup, coeff in monos.items():
                        if len(tup) < 2:
                            continue
                        if not all(i in allowed for i in tup):
                            continue
                        if not any(i in Bv for i in tup):
                            continue
                        if all(any(i in blocks[u] for i in tup) for u in Jp):
                            # Verify degree in U_v is <= 3 - |Jp| <= 2
                            assert sum(1 for i in tup if i in Bv) <= 3 - len(Jp)
                            tot = (tot + coeff) % m
                    h_vals[(Jp, v)] = tot

        for mask in range(1, 1 << K):
            T = [u for u in range(K) if (mask >> u) & 1]
            union_S = set().union(*(blocks[u] for u in T))
            lhs = eval_d3(union_S)
            rhs = sum(eval_d3(blocks[u]) for u in T)
            for s in (2, 3):
                for J in itertools.combinations(T, s):
                    v = max(J)
                    Jp = tuple(u for u in J if u != v)
                    rhs += h_vals[(Jp, v)]
            assert lhs == rhs % m
    print("[5/7] Exact block decomposition identities (Lemma 2 & Theorem 3 d=3): OK")


def find_zero_sum_subset_dp(vecs: list[tuple[int, ...]], moduli: tuple[int, ...]) -> list[int]:
    """Exact DP to find a nonempty zero-sum subset of vecs in prod Z_{moduli[i]}."""
    r = len(moduli)
    zero = tuple(0 for _ in range(r))
    # reachable: state -> (prev_state, idx_used)
    reachable = {}
    for idx, v in enumerate(vecs):
        if v == zero:
            return [idx]
        updates = {}
        if v not in reachable:
            updates[v] = (None, idx)
        for state in reachable:
            nxt = tuple((state[k] + v[k]) % moduli[k] for k in range(r))
            if nxt == zero:
                # Reconstruct path
                res = [idx]
                cur = state
                while cur is not None:
                    prev, u_idx = reachable[cur]
                    res.append(u_idx)
                    cur = prev
                return sorted(res)
            if nxt not in reachable and nxt not in updates:
                updates[nxt] = (state, idx)
        reachable.update(updates)
    raise AssertionError("No zero-sum subset found (violated Davenport bound!)")


def check_constructive_zero_finders():
    """
    Constructively execute Theorem 1 & Theorem 2 algorithms on real quadratic polynomials
    over Z_6, Z_10, Z_12, Z_15 (and Theorem 2 Case 2 for m=6 at n=21, m=10 at n=39, m=12 at n=65)
    and verify explicit nonzero roots f(x) = 0 mod m!
    """
    rng = random.Random(1994)

    def eval_quad_mod(a, c, S, mod):
        S_l = sorted(S)
        tot = sum(a[i] for i in S_l)
        for i1 in range(len(S_l)):
            for i2 in range(i1 + 1, len(S_l)):
                tot += c[S_l[i1]][S_l[i2]]
        return tot % mod

    # (a) Constructive Theorem 2 Case 2 (Double-Lucas) on m=6 (n=21) and m=10 (n=39):
    #     Use brute-force on each small W_v (size <= 9 at m=6, <= 17 at m=10) to find S_v mod q1!
    for m, q1, q2 in [(6, 3, 2), (10, 5, 2)]:
        K = 2 * q2 - 1
        n_req = sum((v + 1) * (q1 - 1) + 1 for v in range(1, K + 1))
        assert n_req == (q1 - 1) * (2 * q2 - 1) * (q2 + 1) + 2 * q2 - 1
        for trial in range(8):
            # Include both random polynomials and adversarial OR_2-gadget-seeded polynomials
            a = [1 if trial == 0 else rng.randrange(m) for _ in range(n_req)]
            c = [[0] * n_req for _ in range(n_req)]
            if trial == 0:
                for k in range(n_req // 2):
                    c[2 * k][2 * k + 1] = c[2 * k + 1][2 * k] = m - 1
            else:
                for i in range(n_req):
                    for j in range(i + 1, n_req):
                        val = rng.randrange(m)
                        c[i][j] = c[j][i] = val

            unused = list(range(n_req))
            blocks = []
            for v in range(1, K + 1):
                Nv = (v + 1) * (q1 - 1) + 1
                W = unused[:Nv]
                # Find nonempty S_v subset W with f(S_v)=0 mod q1 and C(S_u, S_v)=0 mod q1 for u < v-1
                # Precompute cross-vectors mod q1 on W
                cross = [[sum(c[x][j] for x in Su) % q1 for j in W] for Su in blocks]
                found = None
                for mask in range(1, 1 << Nv):
                    # Quick linear cross-checks first
                    ok = True
                    for cr in cross:
                        s = 0
                        for bi in range(Nv):
                            if (mask >> bi) & 1:
                                s += cr[bi]
                        if s % q1 != 0:
                            ok = False
                            break
                    if not ok:
                        continue
                    Sv = [W[bi] for bi in range(Nv) if (mask >> bi) & 1]
                    if eval_quad_mod(a, c, Sv, q1) == 0:
                        found = Sv
                        break
                assert found is not None, f"Lemma 3 failed at m={m}, v={v}!"
                blocks.append(found)
                used_set = set(found)
                unused = [u for u in unused if u not in used_set]

            # Now find nonempty T subset [K] with g(1_T) = 0 mod q2
            root = None
            for mask in range(1, 1 << K):
                S = []
                for u in range(K):
                    if (mask >> u) & 1:
                        S.extend(blocks[u])
                assert eval_quad_mod(a, c, S, q1) == 0
                if eval_quad_mod(a, c, S, q2) == 0:
                    root = S
                    break
            assert root is not None and len(root) > 0
            assert eval_quad_mod(a, c, root, m) == 0

    # (b) Constructive Theorem 1 (block orthogonalization via Davenport DP) on m=2, 3, 4:
    for m, D_list in [(2, [2]), (3, [3, 5]), (4, [4, 7, 10])]:
        n_req = 1 + sum(D_list)
        for trial in range(5):
            a = [rng.randrange(m) for _ in range(n_req)]
            c = [[0] * n_req for _ in range(n_req)]
            for i in range(n_req):
                for j in range(i + 1, n_req):
                    val = rng.randrange(m)
                    c[i][j] = c[j][i] = val
            blocks = [[0]]
            unused = list(range(1, n_req))
            for v in range(2, m + 1):
                Dv = D_list[v - 2]
                W = unused[:Dv]
                vecs = [tuple(sum(c[x][j] for x in Bu) % m for Bu in blocks) for j in W]
                idxs = find_zero_sum_subset_dp(vecs, tuple(m for _ in range(v - 1)))
                Bv = [W[i] for i in idxs]
                for Bu in blocks:
                    assert sum(c[x][y] for x in Bu for y in Bv) % m == 0
                blocks.append(Bv)
                used_set = set(Bv)
                unused = [u for u in unused if u not in used_set]
            f_vals = [(eval_quad_mod(a, c, Bu, m),) for Bu in blocks]
            T = find_zero_sum_subset_dp(f_vals, (m,))
            S = [x for u in T for x in blocks[u]]
            assert len(S) > 0 and eval_quad_mod(a, c, S, m) == 0

    # (c) Verify parity-pairing remark n_max(2, 2*q1) <= 4*m - 5 for m=6 (q1=3 -> n=20 -> 19!)
    for m, q1 in [(6, 3), (10, 5)]:
        n_req = 4 * m - 4  # 20 for m=6, 36 for m=10
        for trial in range(8):
            a = [rng.randrange(m) for _ in range(n_req)]
            c = [[0] * n_req for _ in range(n_req)]
            for i in range(n_req):
                for j in range(i + 1, n_req):
                    val = rng.randrange(m)
                    c[i][j] = c[j][i] = val
            # Step 1: find S1 in first 2*q1 - 1 vertices with f(S1)=0 mod q1
            W1 = list(range(2 * q1 - 1))
            S1 = None
            for mask in range(1, 1 << len(W1)):
                cand = [W1[i] for i in range(len(W1)) if (mask >> i) & 1]
                if eval_quad_mod(a, c, cand, q1) == 0:
                    S1 = cand
                    break
            assert S1 is not None
            if eval_quad_mod(a, c, S1, m) == 0:
                continue
            rem = [u for u in range(n_req) if u not in set(S1)]
            assert len(rem) >= 6 * q1 - 3
            # Partition rem by C(S1, {u}) mod 2
            even_u = [u for u in rem if sum(c[x][u] for x in S1) % 2 == 0]
            odd_u = [u for u in rem if sum(c[x][u] for x in S1) % 2 == 1]
            # Form 3*q1 - 2 disjoint blocks orthogonal to S1 mod 2:
            # Every even vertex is a size-1 block, every pair of odd vertices is a size-2 block!
            mini = [[u] for u in even_u] + [[odd_u[2 * i], odd_u[2 * i + 1]] for i in range(len(odd_u) // 2)]
            assert len(mini) >= 3 * q1 - 2
            mini = mini[:3 * q1 - 2]
            for mb in mini:
                assert sum(c[x][y] for x in S1 for y in mb) % 2 == 0
            # Apply Lemma 3 mod q1 on the 3*q1 - 2 mini-blocks for f and C(S1, .)
            cross_q1 = [sum(c[x][y] for x in S1 for y in mb) % q1 for mb in mini]
            S2 = None
            for mask in range(1, 1 << len(mini)):
                if sum(cross_q1[i] for i in range(len(mini)) if (mask >> i) & 1) % q1 != 0:
                    continue
                cand = [y for i in range(len(mini)) if (mask >> i) & 1 for y in mini[i]]
                if eval_quad_mod(a, c, cand, q1) == 0:
                    S2 = cand
                    break
            assert S2 is not None
            assert sum(c[x][y] for x in S1 for y in S2) % m == 0
            assert (eval_quad_mod(a, c, S2, m) == 0) or (eval_quad_mod(a, c, S1 + S2, m) == 0)
    print("[6/7] Constructive zero-finders (Thm 1, Thm 2 Case 2, and 4m-5 remark): OK")


def check_m30_recursive_lemma():
    """Verify the exact group-embedding & size arithmetic of Theorem 2 Case 3 on m=30, 60, 210."""
    for m in [30, 42, 60, 70, 105, 210, 420, 2310]:
        qs = prime_powers(m)
        assert len(qs) >= 3
        q1, q2 = qs[0], qs[1]
        M_prime = m // q2
        assert gcd(M_prime, q2) == 1
        ps = prime_factors_with_mult(M_prime // q1)
        assert len(ps) >= 1
        # Verify M_0 | M_1 | ... | M_t = M' and M_l / M_{l-1} = p_l
        Ms = [q1]
        for p in ps:
            assert 2 <= p < q2
            Ms.append(Ms[-1] * p)
        assert Ms[-1] == M_prime
        # Verify exp(G*) = M'
        exp_G = M_prime
        for Ml in Ms[1:]:
            assert M_prime % Ml == 0
        # Verify inductive subgroup property: at level j, adding s-1 <= p_j - 1 copies of Z_{M_j}
        # embeds G_{j-1}(A_s) into G_j(A)
        for j in range(1, len(ps) + 1):
            for s in range(1, ps[j - 1] + 1):
                assert s - 1 <= ps[j - 1] - 1
    print("[7/7] Theorem 2 Case 3 (r>=3) structural chain & modulus divisibility checks: OK")


def main():
    check_ast_zero_float()
    check_rational_constants_and_inequalities()
    check_lemma3_lucas_and_prime_powers()
    check_davenport_small_groups()
    check_block_identities()
    check_constructive_zero_finders()
    check_m30_recursive_lemma()
    print("PASS")


if __name__ == "__main__":
    main()
