"""Exact pure-stdlib verifier for the disproof of Barvinok's Conjecture 1.

Target: targets/moore-0906.1702-barvinok-sdet-conc
Primary source: Cristopher Moore and Alexander Russell,
  "Approximating the Permanent via Nonabelian Determinants",
  arXiv:0906.1702v1 (2009) / SIAM J. Comput. 41(2):332-355 (2012),
  DOI:10.1137/100806709, Section 1 Conjecture 1 (permanent-arxiv.tex L195-202).

Uses ONLY Python standard library and exact integer / Fraction arithmetic
(zero float, zero complex, zero ast.Div, zero negative ast.Pow, zero random).
"""

import ast
from fractions import Fraction
import itertools
from math import comb, factorial
from pathlib import Path


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    """Exact Fraction division without using ast.Div (/)."""
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def perm_sign(perm) -> int:
    """Return +1 for even permutation, -1 for odd permutation."""
    n = len(perm)
    inv = 0
    for i in range(n):
        for j in range(i + 1, n):
            if perm[i] > perm[j]:
                inv += 1
    return -1 if (inv & 1) else 1


def perm_compose(p, q):
    """Return composition (p o q)(i) = p[q[i]]."""
    return tuple(p[q[i]] for i in range(len(p)))


def perm_inverse(p):
    """Return inverse permutation p^{-1}."""
    inv = [0] * len(p)
    for i, v in enumerate(p):
        inv[v] = i
    return tuple(inv)


def perm_cycle_lengths(p):
    """Return sorted descending tuple of cycle lengths of permutation p."""
    n = len(p)
    vis = [False] * n
    lengths = []
    for i in range(n):
        if not vis[i]:
            cur = i
            length = 0
            while not vis[cur]:
                vis[cur] = True
                cur = p[cur]
                length += 1
            lengths.append(length)
    lengths.sort(reverse=True)
    return tuple(lengths)


def perm_num_cycles(p) -> int:
    return len(perm_cycle_lengths(p))


def mat_mul_frac(A, B):
    """Exact Fraction matrix multiplication."""
    d = len(A)
    out = [[Fraction(0) for _ in range(d)] for _ in range(d)]
    for i in range(d):
        for k in range(d):
            aik = A[i][k]
            if aik != 0:
                for j in range(d):
                    if B[k][j] != 0:
                        out[i][j] += aik * B[k][j]
    return out


# =============================================================================
# SUITE 1: Lemma 3.1 - Complex Wick & Bargmann-Fock spherical integral identity
# =============================================================================
def suite_1_bargmann_fock():
    print("Suite 1: Lemma 3.1 (Complex Wick & Bargmann-Fock identity)...")

    def check_case(matrices):
        n = len(matrices)
        d = len(matrices[0])

        # LHS: (1/n!) sum_{alpha in S_n} A_{alpha(1)} ... A_{alpha(n)}
        lhs = [[Fraction(0) for _ in range(d)] for _ in range(d)]
        for alpha in itertools.permutations(range(n)):
            prod = matrices[alpha[0]]
            for idx in alpha[1:]:
                prod = mat_mul_frac(prod, matrices[idx])
            for r in range(d):
                for s in range(d):
                    lhs[r][s] += prod[r][s]
        inv_nfact = Fraction(1, factorial(n))
        for r in range(d):
            for s in range(d):
                lhs[r][s] *= inv_nfact

        # RHS: (1/n!) E_Z [ Z^n * prod_{k=1}^n tr(A_k Z^dagger) ]
        # Evaluated purely from independent single-entry complex Gaussian moments
        # E[Z_{pq}^a conj(Z_{pq})^b] = delta_{a,b} * a! (without using permutation sum).
        # Step A: expand prod_{k=1}^n tr(A_k Z^dagger) as dict[multiset_of_zbar -> coeff]
        zbar_poly = {(): Fraction(1)}
        for k in range(n):
            Ak = matrices[k]
            terms = []
            for u in range(d):
                for v in range(d):
                    if Ak[u][v] != 0:
                        terms.append((u * d + v, Ak[u][v]))
            new_poly = {}
            for mon, coeff in zbar_poly.items():
                for var, c in terms:
                    new_mon = tuple(sorted(mon + (var,)))
                    new_poly[new_mon] = new_poly.get(new_mon, Fraction(0)) + coeff * c
            zbar_poly = {m: c for m, c in new_poly.items() if c != 0}

        # Step B: for each (r, s), expand (Z^n)_{r,s} and pair equal multisets
        rhs = [[Fraction(0) for _ in range(d)] for _ in range(d)]
        for r in range(d):
            for s in range(d):
                total = Fraction(0)
                for mid in itertools.product(range(d), repeat=n - 1):
                    path = (r,) + mid + (s,)
                    z_mon = tuple(sorted(path[m] * d + path[m + 1] for m in range(n)))
                    coeff_zbar = zbar_poly.get(z_mon, Fraction(0))
                    if coeff_zbar != 0:
                        # Compute prod_{var} (count(var)!)
                        mom = 1
                        i = 0
                        while i < n:
                            j = i + 1
                            while j < n and z_mon[j] == z_mon[i]:
                                j += 1
                            mom *= factorial(j - i)
                            i = j
                        total += coeff_zbar * mom
                rhs[r][s] = total * inv_nfact

        assert lhs == rhs, f"Bargmann-Fock mismatch for d={d}, n={n}"

    # Non-commuting test matrices (d=2, n=2,3,4 and d=3, n=2)
    M2 = [
        [[Fraction(1), Fraction(2)], [Fraction(-1), Fraction(3)]],
        [[Fraction(0), Fraction(1)], [Fraction(4), Fraction(-2)]],
        [[Fraction(2), Fraction(-3)], [Fraction(5), Fraction(1)]],
        [[Fraction(-1), Fraction(1)], [Fraction(2), Fraction(4)]],
    ]
    check_case(M2[:2])
    check_case(M2[:3])
    check_case(M2[:4])

    M3 = [
        [
            [Fraction(1), Fraction(2), Fraction(-1)],
            [Fraction(0), Fraction(3), Fraction(1)],
            [Fraction(2), Fraction(-2), Fraction(1)],
        ],
        [
            [Fraction(-1), Fraction(0), Fraction(2)],
            [Fraction(3), Fraction(1), Fraction(-1)],
            [Fraction(1), Fraction(2), Fraction(0)],
        ],
    ]
    check_case(M3)

    # Verify polar radial factor: E[R^{2n}] / n! = (n + d^2 - 1)! / (n! (d^2 - 1)!) = comb(n + d^2 - 1, d^2 - 1)
    for d in range(1, 7):
        for n in range(1, 21):
            radial_ratio = Fraction(factorial(n + d * d - 1), factorial(n) * factorial(d * d - 1))
            assert radial_ratio == Fraction(comb(n + d * d - 1, d * d - 1))

    print("  Suite 1 PASS (4 non-commuting matrix cases + 120 radial binomial identities).")


# =============================================================================
# SUITE 2: Lemma 4.1 - Exact Wick expansion & cycle-count identity on J_n
# =============================================================================
def suite_2_exact_wick_Jn():
    print("Suite 2: Lemma 4.1 (Exact Wick expansion & cycle-count identity on J_n)...")

    for n in (2, 3):
        perms = list(itertools.permutations(range(n)))
        # Generate all (n-1)! n-cycles on {0..n-1}
        n_cycles = []
        for p in itertools.permutations(range(1, n)):
            order = (0,) + p
            cyc = [0] * n
            for i in range(n):
                cyc[order[i]] = order[(i + 1) % n]
            n_cycles.append(tuple(cyc))

        # Step 2a: Enumerate ALL (kappa, lambda, mu, nu) in S_n^4
        k_counts = [0] * (n + 1)
        surviving = 0
        for kappa in perms:
            ek = [(i, kappa[i]) for i in range(n)]
            for lam in perms:
                el = [(i, lam[i]) for i in range(n)]
                lhs_mset = sorted(ek + el)
                pi = perm_compose(perm_inverse(kappa), lam)
                fixed_pts = [i for i in range(n) if pi[i] == i]
                for mu in perms:
                    em = [(i, mu[i]) for i in range(n)]
                    for nu in perms:
                        en = [(i, nu[i]) for i in range(n)]
                        if sorted(em + en) != lhs_mset:
                            continue
                        surviving += 1
                        # Verify parity (-1)^{kappa lambda mu nu} == +1
                        sgn = perm_sign(kappa) * perm_sign(lam) * perm_sign(mu) * perm_sign(nu)
                        assert sgn == 1, "Parity lemma failed!"

                        # Verify explicit tau construction from Step 1 of Lemma 4.1
                        L = {i for i in range(n) if kappa[i] != lam[i] and mu[i] == lam[i]}
                        tau = tuple(pi[i] if i in L else i for i in range(n))
                        assert perm_compose(kappa, tau) == mu
                        assert perm_compose(lam, perm_inverse(tau)) == nu

                        # Count nontrivial swapped rows |L| and expand all 2^{|fixed_pts|} Wick pairings
                        base_k = len(L)
                        f_cnt = len(fixed_pts)
                        for j in range(f_cnt + 1):
                            k_counts[base_k + j] += comb(f_cnt, j)

        # Verify exact count (n!)^2 for every k = 0..n
        expected_cnt = factorial(n) ** 2
        for k in range(n + 1):
            assert k_counts[k] == expected_cnt, f"Count mismatch n={n}, k={k}: {k_counts[k]} != {expected_cnt}"

        # Step 2b: Verify exact index-contraction equality for n=2, d in (1,2,3) directly over all d^{2n} index tuples!
        if n == 2:
            for d in (1, 2, 3):
                # Direct brute-force evaluation of F(k) via sum_{x, y} delta conditions
                # vs cycle-count formula (1/d^{2n}) E[d^{c((c1,c2) w_k (c3,c4) w_k)}]
                r = (1, 0)
                R = (1, 0, 3, 2)
                for k in range(n + 1):
                    wk = list(range(2 * n))
                    for i in range(k):
                        wk[i] = n + i
                        wk[n + i] = i
                    wk = tuple(wk)
                    direct_sum = Fraction(0)
                    cycle_sum = Fraction(0)
                    cnt_pq = 0
                    for a in perms:
                        for b in perms:
                            p = tuple(list(a) + [x + n for x in b])
                            pRpinv = perm_compose(p, perm_compose(R, perm_inverse(p)))
                            for g in perms:
                                for de in perms:
                                    q = tuple(list(g) + [x + n for x in de])
                                    qRqinv = perm_compose(q, perm_compose(R, perm_inverse(q)))
                                    wk_qRqinv_wk = perm_compose(wk, perm_compose(qRqinv, wk))
                                    # Direct count over x in [d]^{2n} satisfying x[pRpinv[u]] == x[wk_qRqinv_wk[u]]
                                    valid_x = 0
                                    for x in itertools.product(range(d), repeat=2 * n):
                                        if all(x[pRpinv[u]] == x[wk_qRqinv_wk[u]] for u in range(2 * n)):
                                            valid_x += 1
                                    direct_sum += Fraction(valid_x, d ** (2 * n))
                                    # Cycle count formula:
                                    pRinvpinv = perm_inverse(pRpinv)
                                    comp = perm_compose(pRinvpinv, wk_qRqinv_wk)
                                    cycle_sum += Fraction(d ** perm_num_cycles(comp), d ** (2 * n))
                                    cnt_pq += 1
                    assert direct_sum == cycle_sum
                    # Compare with (n-1)!^4 cycle average
                    cyc_avg = Fraction(0)
                    for c1 in n_cycles:
                        for c2 in n_cycles:
                            A = tuple(list(c1) + [x + n for x in c2])
                            for c3 in n_cycles:
                                for c4 in n_cycles:
                                    B = tuple(list(c3) + [x + n for x in c4])
                                    comp = perm_compose(A, perm_compose(wk, perm_compose(B, wk)))
                                    cyc_avg += Fraction(d ** perm_num_cycles(comp), d ** (2 * n))
                    assert frac_div(direct_sum, Fraction(cnt_pq)) == frac_div(cyc_avg, Fraction(len(n_cycles) ** 4))

    print("  Suite 2 PASS (n=2,3 exact quadruple enumeration, parity, bijection counts, and direct index contraction).")


# =============================================================================
# SUITE 3: Lemma 4.2 Steps 1-2 - Exact Schur-Weyl hook projections & odd-S <= 0
# =============================================================================
def hook_character(n: int, t: int, cycle_lengths) -> int:
    """Exact character chi_{Lambda_t}(pi) of hook Lambda_t = (n-t, 1^t) via Murnaghan-Nakayama rule.

    A hook (a, 1^b) has rim-hook removals of length L only if:
      - L = a + b (entire hook): sign (-1)^b, leaves empty diagram.
      - L < a (removed from right end of first row): sign +1, leaves (a - L, 1^b).
      - L <= b (removed from bottom of first column): sign (-1)^{L-1}, leaves (a, 1^{b-L}).
    """
    memo = {}

    def mn(a: int, b: int, idx: int) -> int:
        if idx == len(cycle_lengths):
            return 1 if (a == 0 and b == 0) else 0
        key = (a, b, idx)
        if key in memo:
            return memo[key]
        L = cycle_lengths[idx]
        total = 0
        if L == a + b:
            total += (-1 if (b & 1) else 1) * mn(0, 0, idx + 1)
        else:
            if L < a:
                total += mn(a - L, b, idx + 1)
            if L <= b:
                total += (-1 if ((L - 1) & 1) else 1) * mn(a, b - L, idx + 1)
        memo[key] = total
        return total

    return mn(n - t, t, 0)


def perm_action_map(perm, d: int):
    """Return tuple row_of_col of length d^n where rho(perm)|col> = |row_of_col[col]>."""
    n = len(perm)
    dim = d ** n
    inv = perm_inverse(perm)
    out = [0] * dim
    for col in range(dim):
        digits = [0] * n
        tmp = col
        for pos in range(n - 1, -1, -1):
            digits[pos] = tmp % d
            tmp //= d
        row = 0
        for pos in range(n):
            row = row * d + digits[inv[pos]]
        out[col] = row
    return tuple(out)


def sparse_mat_mul(A_rows, B_rows, dim: int):
    """Exact sparse Fraction matrix multiplication: A_rows[i] = dict[col -> Fraction]."""
    out = [{} for _ in range(dim)]
    for i in range(dim):
        row_out = out[i]
        for k, aik in A_rows[i].items():
            for j, bkj in B_rows[k].items():
                val = row_out.get(j, Fraction(0)) + aik * bkj
                if val == 0:
                    if j in row_out:
                        del row_out[j]
                else:
                    row_out[j] = val
    return out


def build_swap_table_int(X_int_rows, Y_int_rows, dnk: int, swap_small_side: bool):
    """Build exact integer contraction table for tr((A otimes B) w_k (C otimes D) w_k).

    Each tensor index is idx = a * dnk + b, with a in [d^k], b in [dnk = d^{n-k}].
    - If swap_small_side is False (2*k <= n, so d^k <= dnk):
      Build M(a1, a1', a2', a2) = sum_{b1, b1'} X[(a1,b1),(a1',b1')] * Y[(a2',b1'),(a2,b1)].
      Then tr((A otimes B) w_k (C otimes D) w_k) = contract(M(A, C), M(B, D)).
    - If swap_small_side is True (2*k > n, so dnk < d^k):
      Build N(b1, b1', b2', b2) = sum_{a1, a1'} X[(a1,b1),(a1',b1')] * Y[(a1',b2'),(a1,b2)].
      Then tr((A otimes B) w_k (C otimes D) w_k) = contract(N(A, D), N(B, C)).
    """
    Y_by_inner = {}
    for r_idx, rdict in enumerate(Y_int_rows):
        a_r, b_r = divmod(r_idx, dnk)
        for c_idx, val in rdict.items():
            a_c, b_c = divmod(c_idx, dnk)
            if not swap_small_side:
                key = (b_r, b_c)
                out_pair = (a_r, a_c, val)
            else:
                key = (a_r, a_c)
                out_pair = (b_r, b_c, val)
            if key not in Y_by_inner:
                Y_by_inner[key] = []
            Y_by_inner[key].append(out_pair)
    M = {}
    for r_idx, rdict in enumerate(X_int_rows):
        a1, b1 = divmod(r_idx, dnk)
        for c_idx, xval in rdict.items():
            a1p, b1p = divmod(c_idx, dnk)
            if not swap_small_side:
                ylist = Y_by_inner.get((b1p, b1))
                o1, o1p = a1, a1p
            else:
                ylist = Y_by_inner.get((a1p, a1))
                o1, o1p = b1, b1p
            if not ylist:
                continue
            for o2p, o2, yval in ylist:
                mkey = (o1, o1p, o2p, o2)
                M[mkey] = M.get(mkey, 0) + xval * yval
    return {mk: mv for mk, mv in M.items() if mv != 0}


def contract_swap_tables_int(M1, M2) -> int:
    """Compute sum_{o1, o1', o2', o2} M1(o1, o1', o2', o2) * M2(o2, o2', o1', o1)."""
    if len(M1) > len(M2):
        M1, M2 = M2, M1
    total = 0
    for (o1, o1p, o2p, o2), v1 in M1.items():
        v2 = M2.get((o2, o2p, o1p, o1), 0)
        if v2 != 0:
            total += v1 * v2
    return total


def suite_3_and_4_schur_weyl_and_Gk():
    print("Suite 3 & 4: Lemma 4.2 (Exact Schur-Weyl hook projections, odd-S <= 0, and exact G(k)/I_{n,k}(c))...")

    # Polynomial helpers (list of Fraction coeffs, index = degree)
    def poly_add(p, q):
        m = max(len(p), len(q))
        return [(p[i] if i < len(p) else Fraction(0)) + (q[i] if i < len(q) else Fraction(0)) for i in range(m)]

    def poly_mul(p, q):
        out = [Fraction(0)] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            if a != 0:
                for j, b in enumerate(q):
                    if b != 0:
                        out[i + j] += a * b
        return out

    def poly_pow(p, e: int):
        res = [Fraction(1)]
        for _ in range(e):
            res = poly_mul(res, p)
        return res

    def poly_integrate_0_1(p) -> Fraction:
        return sum(p[deg] * Fraction(1, deg + 1) for deg in range(len(p)))

    def poly_eval(p, x: Fraction) -> Fraction:
        val = Fraction(0)
        xp = Fraction(1)
        for c in p:
            val += c * xp
            xp *= x
        return val

    def build_Ink_poly(n: int, k: int):
        # I_{n,k}(c) = sum_{r=0}^k comb(k, r) * (k!(n-r)! / ((k-r)! n!)) * c^{k-r} * (1-c)^r
        p_c = [Fraction(0), Fraction(1)]
        p_1mc = [Fraction(1), Fraction(-1)]
        total = [Fraction(0)]
        for r in range(k + 1):
            coeff = Fraction(comb(k, r) * factorial(k) * factorial(n - r), factorial(k - r) * factorial(n))
            term = poly_mul(poly_pow(p_c, k - r), poly_pow(p_1mc, r))
            term = [c * coeff for c in term]
            total = poly_add(total, term)
        return total

    # Exact Schur-Weyl checks on (d, n) in {(2,3), (2,4), (3,3), (3,4)}
    for d, n in ((2, 3), (2, 4), (3, 3), (3, 4)):
        dim = d ** n
        nfact = factorial(n)
        nm1fact = factorial(n - 1)
        perms = list(itertools.permutations(range(n)))
        perm_maps = {p: perm_action_map(p, d) for p in perms}
        n_cycles = [p for p in perms if perm_cycle_lengths(p) == (n,)]
        assert len(n_cycles) == nm1fact

        # Build Phi (scaled by (n-1)! as exact int matrix, and as Fraction matrix)
        Phi_int = [{} for _ in range(dim)]
        for cyc in n_cycles:
            amap = perm_maps[cyc]
            for col in range(dim):
                row = amap[col]
                Phi_int[row][col] = Phi_int[row].get(col, 0) + 1
        Phi = [{j: Fraction(v, nm1fact) for j, v in r.items() if v != 0} for r in Phi_int]

        # Build hook projections Pi_{Lambda_t} independently via character formula
        # Store both exact int-scaled n! * Pi_t and Fraction Pi_t
        t_max = min(n - 1, d - 1)
        Pis = []
        Pis_int = []
        for t in range(t_max + 1):
            dim_chi = comb(n - 1, t)
            Pi_t_int = [{} for _ in range(dim)]
            for p in perms:
                chi_val = hook_character(n, t, perm_cycle_lengths(p))
                if chi_val == 0:
                    continue
                coeff = dim_chi * chi_val
                amap = perm_maps[p]
                for col in range(dim):
                    row = amap[col]
                    Pi_t_int[row][col] = Pi_t_int[row].get(col, 0) + coeff
            Pi_t_int = [{j: v for j, v in r.items() if v != 0} for r in Pi_t_int]
            Pi_t = [{j: Fraction(v, nfact) for j, v in r.items()} for r in Pi_t_int]
            Pis.append(Pi_t)
            Pis_int.append(Pi_t_int)

            # Check symmetry Pi_t^T == Pi_t
            for i in range(dim):
                for j, v in Pi_t_int[i].items():
                    assert Pi_t_int[j].get(i, 0) == v, "Pi_t not symmetric!"

            # Check exact rank tr(Pi_t) == comb(n-1, t)^2 * comb(n+d-t-1, n)
            tr_t_int = sum(Pi_t_int[i].get(i, 0) for i in range(dim))
            expected_rank = (comb(n - 1, t) ** 2) * comb(n + d - t - 1, n)
            assert Fraction(tr_t_int, nfact) == Fraction(expected_rank), (
                f"Rank mismatch d={d}, n={n}, t={t}: {Fraction(tr_t_int, nfact)} != {expected_rank}"
            )

            # Check idempotency Pi_t^2 == Pi_t
            Pi_t_sq = sparse_mat_mul(Pi_t, Pi_t, dim)
            assert Pi_t_sq == Pi_t, f"Pi_t not idempotent for d={d}, n={n}, t={t}"

        # Check mutual orthogonality Pi_t Pi_s == 0 for t != s
        for t in range(t_max + 1):
            for s in range(t + 1, t_max + 1):
                prod_ts = sparse_mat_mul(Pis[t], Pis[s], dim)
                assert all(len(r) == 0 for r in prod_ts), f"Pi_{t} Pi_{s} != 0"

        # Check exact operator equality Phi == sum_t (-1)^t / comb(n-1, t) * Pi_t
        Phi_recon = [{} for _ in range(dim)]
        for t in range(t_max + 1):
            wt = Fraction(-1 if (t & 1) else 1, comb(n - 1, t))
            for i in range(dim):
                for j, v in Pis[t][i].items():
                    val = Phi_recon[i].get(j, Fraction(0)) + wt * v
                    if val == 0:
                        if j in Phi_recon[i]:
                            del Phi_recon[i][j]
                    else:
                        Phi_recon[i][j] = val
        assert Phi_recon == Phi, f"Phi != hook sum for d={d}, n={n}"

        # Check tr(Phi^2) == comb(n+d, n+1) - comb(d, n+1)
        Phi_sq = sparse_mat_mul(Phi, Phi, dim)
        tr_phi2 = sum(Phi_sq[i].get(i, Fraction(0)) for i in range(dim))
        ex_ad_dn = comb(n + d, n + 1) - (comb(d, n + 1) if d > n else 0)
        assert tr_phi2 == Fraction(ex_ad_dn)

        # Check exact F(k), odd-S <= 0, Cauchy-Schwarz on T, and G(k) == Beta integral!
        beta_density = [Fraction(d - 1)]
        beta_density = poly_mul(beta_density, poly_pow([Fraction(1), Fraction(-1)], d - 2))
        sym_dim_sq = comb(n + d - 1, n) ** 2
        ranks = [(comb(n - 1, t) ** 2) * comb(n + d - t - 1, n) for t in range(t_max + 1)]
        nfact_4 = nfact ** 4
        nm1fact_4 = nm1fact ** 4

        for k in range(n + 1):
            dnk = d ** (n - k)
            # Brute-force cycle count for d^{2n} F(k)
            wk = list(range(2 * n))
            for i in range(k):
                wk[i] = n + i
                wk[n + i] = i
            wk = tuple(wk)
            cyc_sum = 0
            for c1 in n_cycles:
                for c2 in n_cycles:
                    A = tuple(list(c1) + [x + n for x in c2])
                    for c3 in n_cycles:
                        for c4 in n_cycles:
                            B = tuple(list(c3) + [x + n for x in c4])
                            comp = perm_compose(A, perm_compose(wk, perm_compose(B, wk)))
                            cyc_sum += d ** perm_num_cycles(comp)
            Fk_dn2_exact = Fraction(cyc_sum, nm1fact_4)

            swap_small = (2 * k > n)
            # Trace formula from Phi (exact int table)
            M_phi = build_swap_table_int(Phi_int, Phi_int, dnk, swap_small)
            Fk_dn2_trace = Fraction(contract_swap_tables_int(M_phi, M_phi), nm1fact_4)
            assert Fk_dn2_trace == Fk_dn2_exact, f"F(k) mismatch d={d}, n={n}, k={k}"

            # Precompute cached exact integer tables M_cache[(t, s)] for all hook pairs (t, s)
            M_cache = {}
            for t in range(t_max + 1):
                for s in range(t_max + 1):
                    M_cache[(t, s)] = build_swap_table_int(Pis_int[t], Pis_int[s], dnk, swap_small)

            # Check ALL individual hook terms T(t1, t2; s1, s2; k) >= 0 and their signed sum == Fk_dn2_exact
            hook_sum = Fraction(0)
            for t1 in range(t_max + 1):
                for t2 in range(t_max + 1):
                    for s1 in range(t_max + 1):
                        for s2 in range(t_max + 1):
                            if not swap_small:
                                T_int = contract_swap_tables_int(M_cache[(t1, s1)], M_cache[(t2, s2)])
                            else:
                                T_int = contract_swap_tables_int(M_cache[(t1, s2)], M_cache[(t2, s1)])
                            T_val = Fraction(T_int, nfact_4)
                            assert T_val >= 0, f"T < 0 for ({t1},{t2};{s1},{s2}), k={k}!"
                            assert T_val * T_val <= Fraction(ranks[t1] * ranks[t2] * ranks[s1] * ranks[s2])
                            S_ord = t1 + t2 + s1 + s2
                            denom = comb(n - 1, t1) * comb(n - 1, t2) * comb(n - 1, s1) * comb(n - 1, s2)
                            term = T_val * Fraction(-1 if (S_ord & 1) else 1, denom)
                            if S_ord & 1:
                                assert term <= 0, "Odd-S term must be <= 0!"
                            hook_sum += term
            assert hook_sum == Fk_dn2_exact

            # Verify G(k) == comb(n+d-1, n)^2 * int_0^1 I_{n,k}(c)^2 (d-1)(1-c)^{d-2} dc
            Gk_mat = Fraction(contract_swap_tables_int(M_cache[(0, 0)], M_cache[(0, 0)]), nfact_4)
            Ink_poly = build_Ink_poly(n, k)
            Gk_beta = Fraction(sym_dim_sq) * poly_integrate_0_1(poly_mul(poly_mul(Ink_poly, Ink_poly), beta_density))
            assert Gk_mat == Gk_beta, f"G(k) Beta integral mismatch d={d}, n={n}, k={k}: {Gk_mat} != {Gk_beta}"

    # Additional Suite 4 checks: I_{n,k}(c) == I_{n,n-k}(c), pointwise upper bound, and Beta sum <= 8(d-1)/(3(d-2))
    for n in (4, 7, 10, 14):
        for k in range(n + 1):
            p1 = build_Ink_poly(n, k)
            p2 = build_Ink_poly(n, n - k)
            # Strip trailing zeros and compare polynomials exactly
            while len(p1) > 1 and p1[-1] == 0:
                p1.pop()
            while len(p2) > 1 and p2[-1] == 0:
                p2.pop()
            assert p1 == p2, f"Symmetry I_{{n,k}} == I_{{n,n-k}} failed for n={n}, k={k}"
            for num in range(21):
                c = Fraction(num, 20)
                val = poly_eval(p1, c)
                bound1 = (c + Fraction(k, n) * (Fraction(1) - c)) ** k
                assert val <= bound1
                if 2 * k <= n:
                    bound2 = (Fraction(1) + c) ** k * Fraction(1, 2 ** k)
                    assert val <= bound2

    for d in (3, 4, 5, 8):
        beta_density = poly_mul([Fraction(d - 1)], poly_pow([Fraction(1), Fraction(-1)], d - 2))
        upper_target = Fraction(8 * (d - 1), 3 * (d - 2))
        assert upper_target <= Fraction(16, 3)
        for n in (4, 8, 12, 16):
            total_G_ratio = Fraction(0)
            for k in range(n + 1):
                Ink_poly = build_Ink_poly(n, k)
                total_G_ratio += poly_integrate_0_1(poly_mul(poly_mul(Ink_poly, Ink_poly), beta_density))
            assert total_G_ratio <= upper_target, f"Beta sum exceeded bound for d={d}, n={n}"

    print("  Suite 3 & 4 PASS (exact hook matrices up to 81x81, odd-S <= 0, exact Beta integrals & bounds).")


# =============================================================================
# SUITE 5: Lemma 4.2 Step 3 & Theorem 1 - Exact algebraic & threshold bounds
# =============================================================================
def suite_5_algebraic_and_thresholds():
    print("Suite 5: Lemma 4.2 Step 3 & Theorem 1 (Exact rational polynomial & threshold inequalities)...")

    def poly_add(p, q):
        m = max(len(p), len(q))
        return [(p[i] if i < len(p) else Fraction(0)) + (q[i] if i < len(q) else Fraction(0)) for i in range(m)]

    def poly_mul(p, q):
        out = [Fraction(0)] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i + j] += a * b
        return out

    def poly_pow(p, e: int):
        res = [Fraction(1)]
        for _ in range(e):
            res = poly_mul(res, p)
        return res

    # Verify (1+x)^4 + (1-x)^4 - 2(1-x^2)^4 == 2 * (10 x^2 - x^4 ((x^2 - 2)^2 + 1))
    p_1px_4 = poly_pow([Fraction(1), Fraction(1)], 4)
    p_1mx_4 = poly_pow([Fraction(1), Fraction(-1)], 4)
    p_1mx2_4 = poly_pow([Fraction(1), Fraction(0), Fraction(-1)], 4)
    lhs = poly_add(poly_add(p_1px_4, p_1mx_4), [Fraction(-2) * c for c in p_1mx2_4])

    p_x2m2_sq_p1 = poly_add(poly_pow([Fraction(-2), Fraction(0), Fraction(1)], 2), [Fraction(1)])
    p_x4_part = poly_mul([Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(-1)], p_x2m2_sq_p1)
    rhs_half = poly_add([Fraction(0), Fraction(0), Fraction(10)], p_x4_part)
    rhs = [Fraction(2) * c for c in rhs_half]
    assert lhs == rhs, f"Polynomial identity failed: {lhs} != {rhs}"

    # Verify exact rational inequality 1/2((1-x)^{-4} + (1+x)^{-4}) - 1 <= (2560/81) x^2 < 32 x^2 on (0, 1/2]
    assert Fraction(2560, 81) < Fraction(32)
    for num in range(1, 11):
        x = Fraction(num, 20)
        inv1 = frac_div(Fraction(1), (Fraction(1) - x) ** 4)
        inv2 = frac_div(Fraction(1), (Fraction(1) + x) ** 4)
        exact_val = Fraction(1, 2) * (inv1 + inv2) - Fraction(1)
        assert exact_val <= Fraction(2560, 81) * (x ** 2)
        assert exact_val < Fraction(32) * (x ** 2)

    # Verify binomial ratio comb(n+d-t-1, n) / comb(n+d-1, n) <= ((d-1)/n)^t
    # and threshold inequalities for all d in 3..30 and n >= 4(d-1)
    for d in range(3, 31):
        n0 = 4 * (d - 1)
        assert n0 >= 8
        assert Fraction(n0 + 1, n0) <= Fraction(9, 8)
        assert Fraction(16, 3) + Fraction(36 * (d - 1)) == Fraction(36 * d) - Fraction(92, 3)
        assert Fraction(16, 3) + Fraction(36 * (d - 1)) < Fraction(36 * d)
        for n in (n0, n0 + 1, 10 * d):
            # Theorem 1 threshold: (1/(2d)) * comb(n+d, n+1) > 1
            assert Fraction(comb(n + d, n + 1), 2 * d) > Fraction(1)
            # Binomial ratio bound
            if d <= 15:
                for t in range(d):
                    lhs_r = Fraction(comb(n + d - t - 1, n), comb(n + d - 1, n))
                    rhs_r = Fraction(d - 1, n) ** t
                    assert lhs_r <= rhs_r

    print("  Suite 5 PASS (exact S>=2 polynomial identity, 2560/81 < 32, binomial ratios, and d=3..30 thresholds).")


# =============================================================================
# SUITE 6: Lemma 3.2 & Theorem 1 - Exact certified rational bounds on constants
# =============================================================================
def suite_6_certified_constants():
    print("Suite 6: Lemma 3.2 & Theorem 1 (Certified exact rational bounds on gamma_Euler, e^{gamma_Euler}, 4/pi)...")

    # Exact rational bracket for ln((1+u)/(1-u)) = 2 * sum_{k=0}^infty u^{2k+1} / (2k+1), u in (0, 1)
    # Truncating at K terms: tail <= 2 * u^{2K+1} / ((2K+1) * (1 - u^2))
    def ln_bracket_from_u(u: Fraction, K: int):
        s = Fraction(0)
        upow = u
        u2 = u * u
        for k in range(K):
            s += upow * Fraction(2, 2 * k + 1)
            upow *= u2
        # Tail: 2 * sum_{k=K}^infty u^{2k+1}/(2k+1) <= (2 / (2K+1)) * u^{2K+1} / (1 - u^2)
        tail_hi = frac_div(upow * Fraction(2, 2 * K + 1), Fraction(1) - u2)
        return s, s + tail_hi

    # ln(2) via u = 1/3 -> (1+u)/(1-u) = 2
    ln2_lo, ln2_hi = ln_bracket_from_u(Fraction(1, 3), 12)
    # ln(5/4) via u = 1/9 -> (1+u)/(1-u) = 5/4
    ln54_lo, ln54_hi = ln_bracket_from_u(Fraction(1, 9), 10)
    ln5_lo = Fraction(2) * ln2_lo + ln54_lo
    ln5_hi = Fraction(2) * ln2_hi + ln54_hi
    # ln(2000) = 4*ln(2) + 3*ln(5) (since 2000 = 2^4 * 5^3)
    ln2000_lo = Fraction(4) * ln2_lo + Fraction(3) * ln5_lo
    ln2000_hi = Fraction(4) * ln2_hi + Fraction(3) * ln5_hi

    # Exact H_2000
    N = 2000
    H_N = Fraction(0)
    for k in range(1, N + 1):
        H_N += Fraction(1, k)

    # Lemma 3.2(3): H_N - ln(N) - 1/(2N) < gamma_Euler < H_N - ln(N)
    gamma_lo = H_N - ln2000_hi - Fraction(1, 2 * N)
    gamma_hi = H_N - ln2000_lo
    assert gamma_lo > Fraction(577, 1000), f"gamma_lo too small: {gamma_lo}"
    assert gamma_hi < Fraction(578, 1000), f"gamma_hi too large: {gamma_hi}"

    # Exact rational bracket for exp(x), x in (0, 1):
    # sum_{k=0}^{K-1} x^k / k! < exp(x) < sum_{k=0}^{K-1} x^k / k! + 2 * x^K / K! (for K >= 2, x < 1)
    def exp_bracket(x: Fraction, K: int):
        s = Fraction(0)
        xpow = Fraction(1)
        for k in range(K):
            s += xpow * Fraction(1, factorial(k))
            xpow *= x
        tail_hi = Fraction(2) * xpow * Fraction(1, factorial(K))
        return s, s + tail_hi

    eg_lo, _ = exp_bracket(gamma_lo, 14)
    _, eg_hi = exp_bracket(gamma_hi, 14)
    assert eg_lo > Fraction(1780, 1000)
    assert eg_hi < Fraction(1783, 1000)
    # Stronger sanity: check eg_lo > 1781/1000? Let's verify exact bracket!
    assert eg_lo > Fraction(17805, 10000)

    eg_half_lo, _ = exp_bracket(gamma_lo * Fraction(1, 2), 14)
    assert eg_half_lo > Fraction(1334, 1000)

    # Exact rational bracket for pi via Machin's formula: pi/4 = 4*arctan(1/5) - arctan(1/239)
    # Alternating series arctan(u) = sum_{k=0}^infty (-1)^k u^{2k+1} / (2k+1) for u in (0, 1]
    def arctan_bracket(u: Fraction, pairs: int):
        # 2*pairs terms ends with negative term (lower bound); +1 term gives upper bound
        s = Fraction(0)
        upow = u
        u2 = u * u
        for k in range(2 * pairs):
            term = upow * Fraction(1, 2 * k + 1)
            s = s + term if ((k & 1) == 0) else s - term
            upow *= u2
        lo = s
        hi = s + upow * Fraction(1, 4 * pairs + 1)
        return lo, hi

    a5_lo, a5_hi = arctan_bracket(Fraction(1, 5), 6)
    a239_lo, a239_hi = arctan_bracket(Fraction(1, 239), 3)
    pi4_lo = Fraction(4) * a5_lo - a239_hi
    pi4_hi = Fraction(4) * a5_hi - a239_lo
    pi_lo = Fraction(4) * pi4_lo
    pi_hi = Fraction(4) * pi4_hi
    assert pi_lo > Fraction(314159, 100000)
    assert pi_hi < Fraction(314160, 100000)
    four_over_pi_lo = frac_div(Fraction(1), pi4_hi)
    four_over_pi_hi = frac_div(Fraction(1), pi4_lo)
    assert four_over_pi_lo > Fraction(1273, 1000)
    assert four_over_pi_hi < Fraction(1274, 1000)

    print("  Suite 6 PASS (577/1000 < gamma_Euler < 578/1000, 17805/10000 < e^gamma < 1783/1000, 1273/1000 < 4/pi < 1274/1000).")


# =============================================================================
# SUITE 7: Self-AST Purity Audit
# =============================================================================
def suite_7_ast_purity():
    print("Suite 7: Self-AST purity audit...")
    src_path = Path(__file__).resolve()
    tree = ast.parse(src_path.read_text(encoding="utf-8"), filename=str(src_path))
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib"}
    forbidden_names = {"float", "complex", "random", "eval", "exec", "__import__"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, (
                f"Float/complex literal: {node.value}"
            )
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), f"Forbidden ast.Div at line {node.lineno}"
            if isinstance(node.op, ast.Pow):
                # Ensure exponent is not negative literal or UnaryOp(USub)
                assert not (
                    isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub)
                ), f"Negative exponent at line {node.lineno}"
                if isinstance(node.right, ast.Constant):
                    assert isinstance(node.right.value, int) and node.right.value >= 0
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden_names, f"Forbidden call: {node.func.id}"
                assert node.func.id != "pow", f"Avoid pow() at line {node.lineno}"
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, f"Forbidden name: {node.id}"

    print("  Suite 7 PASS (pure stdlib, zero float/complex/Div/neg-Pow/random).")


def main():
    suite_1_bargmann_fock()
    suite_2_exact_wick_Jn()
    suite_3_and_4_schur_weyl_and_Gk()
    suite_5_algebraic_and_thresholds()
    suite_6_certified_constants()
    suite_7_ast_purity()
    print("\nALL 7 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
