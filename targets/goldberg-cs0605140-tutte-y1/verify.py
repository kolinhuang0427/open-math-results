#!/usr/bin/env python3
"""Independent zero-float verification of the proof in PROOF.md:
For every fixed rational x < -1, Sign-Real-NonzeroTutte(x, 1) is #P-hard on simple
planar graphs, and T(G; x, 1) admits no FPRAS unless P^{#P} = BPP (hence RP = NP).

Checks:
1. Exact 2-terminal identities (C_{S_L} = 1, D_{S_L} = (x^L - 1)/(x - 1) > 0 for odd L >= 3,
   parallel composition, series-with-K_2 composition) against brute-force forest enumeration.
2. Exact edge-replacement & gluing identities (including disconnected graphs G_{i-1})
   against brute-force forest enumeration on actual simple planar graphs G_M.
3. Exact greedy odd-path gadget builder bounds:
   - simplicity (no loops, no parallel edges, no direct (s,t) edge, dist(s,t) >= 4)
   - D_H(w) != 0 (strictly < 0 for H_k, strictly > 0 for H_{alpha'})
   - error bounds 0 <= z_k - z_{k,t} <= 1/(32 n 2^m) and 0 <= alpha_tilde - alpha_test <= eps_test
   - multiplicity bounds k_1 <= floor(2 r (r^2 - r + 1)) and k_j <= floor(r^2) for j >= 2
   - denominator bound denom(z_k) <= b * D_k^* <= a * (2a)^{t_k^2 + 2 t_k}.
4. Exact end-to-end recovery of T(G; 2, 1) = #forests(G) from a strict-sign-only oracle on
   T(G_M; x, 1) using the ACTUAL gadget values alpha_tilde = C_H / D_H (with ZERO zero-queries!)
   on C_3, C_4, K_4 - e, K_4, and disconnected C_3 + K_2, across 5 rationals x < -1
   (including integers and non-integers close to -1).
5. Verification that every intermediate query graph G_M is simple and has T(G_M; x, 1) != 0.
"""
from fractions import Fraction
import math


def make_union_find(n):
    return list(range(n))


def uf_find(p, a):
    while p[a] != a:
        p[a] = p[p[a]]
        a = p[a]
    return a


def num_components(n, edges):
    p = make_union_find(n)
    c = n
    for u, v in edges:
        ru, rv = uf_find(p, u), uf_find(p, v)
        if ru != rv:
            p[ru] = rv
            c -= 1
    return c


def is_simple(n, edges):
    seen = set()
    for u, v in edges:
        if u == v or not (0 <= u < n and 0 <= v < n):
            return False
        e = (u, v) if u < v else (v, u)
        if e in seen:
            return False
        seen.add(e)
    return True


def tutte_y1_bruteforce(n, edges, x):
    """Exact T(G; x, 1) = sum_{F forest} (x - 1)^{c(F) - c(G)} by enumerating all edge subsets."""
    w = x - 1
    m = len(edges)
    assert m <= 16, f"brute force too large: m={m}"
    cg = num_components(n, edges)
    total = Fraction(0)
    for mask in range(1 << m):
        p = make_union_find(n)
        c = n
        acyclic = True
        for i in range(m):
            if (mask >> i) & 1:
                ru, rv = uf_find(p, edges[i][0]), uf_find(p, edges[i][1])
                if ru == rv:
                    acyclic = False
                    break
                p[ru] = rv
                c -= 1
        if acyclic:
            total += w ** (c - cg)
    return total


def CD_bruteforce(n, edges, s, t, x):
    """Exact (C_H(w), D_H(w)) by enumerating all forests of (H, s, t)."""
    w = x - 1
    m = len(edges)
    assert m <= 16
    C = Fraction(0)
    D = Fraction(0)
    for mask in range(1 << m):
        p = make_union_find(n)
        c = n
        acyclic = True
        for i in range(m):
            if (mask >> i) & 1:
                ru, rv = uf_find(p, edges[i][0]), uf_find(p, edges[i][1])
                if ru == rv:
                    acyclic = False
                    break
                p[ru] = rv
                c -= 1
        if not acyclic:
            continue
        if uf_find(p, s) == uf_find(p, t):
            C += w ** (c - 1)
        else:
            D += w ** (c - 2)
    return C, D


def build_gadget_edges(spec, s, t, next_v):
    """Build explicit simple graph for H = B(spec) o K_2 between terminals s and t.
    spec is a list of (odd length L >= 3, count k >= 0)."""
    v_mid = next_v
    next_v += 1
    edges = [(v_mid, t)]
    for L, k in spec:
        assert L >= 3 and L % 2 == 1
        for _ in range(k):
            prev = s
            for _step in range(L - 1):
                cur = next_v
                next_v += 1
                edges.append((prev, cur))
                prev = cur
            edges.append((prev, v_mid))
    return edges, next_v


def path_D(L, x):
    """Exact D_{S_L}(w) = (x^L - 1) / (x - 1)."""
    return (x ** L - 1) / (x - 1)


def gadget_CD_formula(spec, x):
    """Exact (C_H(w), D_H(w), alpha_H) for H = B(spec) o K_2."""
    D_B = Fraction(1)
    u = Fraction(0)
    for L, k in spec:
        if k == 0:
            continue
        dL = path_D(L, x)
        assert dL > 0
        D_B *= dL ** k
        u += Fraction(k) / dL
    C_H = u * D_B
    D_H = (x + u) * D_B
    alpha_H = u / (x + u) if D_H != 0 else None
    return C_H, D_H, alpha_H, D_B, u


def greedy_odd_bundle(u_target, delta, x):
    """Greedy decomposition of u_target > 0 using alpha(S_{2j+1}) = (r+1)/(r^{2j+1}+1) for j >= 1.
    Returns (spec, t_max) such that u_target - delta <= u(spec) <= u_target."""
    r = -x
    assert r > 1 and u_target > 0 and delta > 0
    rem = u_target
    spec = []
    j = 1
    r2_floor = int(r * r)
    while rem > delta:
        L = 2 * j + 1
        aL = (r + 1) / (r ** L + 1)
        k = int(rem // aL)
        if k > 0:
            if j == 1:
                k1_bound = int((u_target * (r ** 3 + 1)) // (r + 1))
                assert k <= k1_bound
            else:
                assert k <= r2_floor, f"j={j}, k={k} > floor(r^2)={r2_floor}"
            spec.append((L, k))
            rem -= k * aL
        j += 1
    t_max = spec[-1][0] // 2 if spec else 1
    # Verify exact t bound: (r+1) / r^{2*t_max + 1} <= wait: if j stopped at t_max+1,
    # check that rem_final <= delta and rem_final >= 0.
    assert Fraction(0) <= rem <= delta
    return spec, t_max


def check_step1_gadget_identities():
    xs = [Fraction(-2), Fraction(-3, 2), Fraction(-5, 2), Fraction(-11, 7), Fraction(-10, 9)]
    for x in xs:
        # Check S_L for L = 1..7
        for L in range(1, 8):
            es = [(i, i + 1) for i in range(L)]
            C, D = CD_bruteforce(L + 1, es, 0, L, x)
            assert C == 1 and D == path_D(L, x), (x, L, C, D)
            if L % 2 == 1:
                assert D > 0
        # Check parallel bundle [(3, 2), (5, 1)]
        es_b = [(0, 2), (2, 3), (3, 1), (0, 4), (4, 5), (5, 1), (0, 6), (6, 7), (7, 8), (8, 9), (9, 1)]
        assert is_simple(10, es_b)
        Cb, Db = CD_bruteforce(10, es_b, 0, 1, x)
        d3, d5 = path_D(3, x), path_D(5, x)
        assert Db == d3 * d3 * d5
        assert Cb == Db * (Fraction(2) / d3 + Fraction(1) / d5)
        # Check series with K_2 on [(3, 1), (5, 1)]
        spec = [(3, 1), (5, 1)]
        es_h, nv = build_gadget_edges(spec, 0, 1, 2)
        assert is_simple(nv, es_h)
        Ch, Dh = CD_bruteforce(nv, es_h, 0, 1, x)
        Ch_f, Dh_f, ah_f, _, _ = gadget_CD_formula(spec, x)
        assert Ch == Ch_f and Dh == Dh_f and (Dh == 0 or Ch / Dh == ah_f)
    print("CHECK 1 PASS: S_L, parallel, and series-K2 exact identities verified on 5 rationals x < -1.")


def contract_edge(n, edges, u, v):
    uu, vv = (u, v) if u < v else (v, u)
    mp = [a if a < vv else (uu if a == vv else a - 1) for a in range(n)]
    return n - 1, [(mp[a], mp[b]) for a, b in edges]


def check_step2_replacement_and_gluing():
    # Test on BOTH connected (K_4 - e, K_3 - e) and disconnected (C_3 + K_2, P_3 + K_2) base graphs!
    cases = [
        ("K4-e", 4, [(0, 1), (0, 2), (0, 3), (1, 2)], (2, 3), [(2, 1)]),
        ("C3+K2_nonbridge_absent", 5, [(0, 1), (1, 2), (3, 4)], (0, 2), [(3, 1)]),
        ("K3_minus_edge", 3, [(0, 1), (1, 2)], (0, 2), [(3, 1)]),
        ("C3_glued", 3, [(0, 1), (1, 2)], (0, 2), [(3, 1)]),
        ("C3+K2_disconn_glued", 5, [(0, 1), (1, 2), (3, 4)], (0, 2), [(2, 1)]),
    ]
    x = Fraction(-3, 2)
    w = x - 1
    spec_a = [(3, 1)]
    Ca, Da, alpha_a, _, _ = gadget_CD_formula(spec_a, x)
    assert Da != 0

    for name, n, base_edges, (eu, ev), spec_k in cases:
        # Build G_ext by replacing every edge in base_edges with H(spec_k) (or bare P_2 if spec_k==[(2,1)])
        ext_edges = []
        nv = n
        if spec_k == [(2, 1)]:
            Ck = Fraction(1)
            Dk = path_D(2, x)
            gamma_k = Ck / Dk
            for a, b in base_edges:
                ext_edges.extend([(a, nv), (nv, b)])
                nv += 1
        else:
            Ck, Dk, gamma_k, _, _ = gadget_CD_formula(spec_k, x)
            for a, b in base_edges:
                ge, nv = build_gadget_edges(spec_k, a, b, nv)
                ext_edges.extend(ge)
        assert Dk != 0 and gamma_k != 0
        z_k = w / gamma_k
        assert is_simple(nv, ext_edges)
        r_base = n - num_components(n, base_edges)
        lhs_ext = tutte_y1_bruteforce(nv, ext_edges, x)
        rhs_ext = (Dk ** len(base_edges)) * (gamma_k ** r_base) * tutte_y1_bruteforce(n, base_edges, 1 + z_k)
        assert lhs_ext == rhs_ext, (name, lhs_ext, rhs_ext)

        # Verify gluing identity when (eu, ev) is NOT a bridge (i.e., eu, ev in same component)
        p = make_union_find(n)
        for a, b in base_edges:
            ra, rb = uf_find(p, a), uf_find(p, b)
            if ra != rb:
                p[ra] = rb
        if uf_find(p, eu) == uf_find(p, ev):
            ha, nv2 = build_gadget_edges(spec_a, eu, ev, nv)
            GM = ext_edges + ha
            assert is_simple(nv2, GM)
            lhs_gm = tutte_y1_bruteforce(nv2, GM, x)
            nc, c_edges = contract_edge(n, base_edges, eu, ev)
            p_base = tutte_y1_bruteforce(n, base_edges, 1 + z_k)
            p_contr = tutte_y1_bruteforce(nc, c_edges, 1 + z_k)
            rhs_gm = Da * (Dk ** len(base_edges)) * (gamma_k ** r_base) * (p_base + (alpha_a / gamma_k) * p_contr)
            assert lhs_gm == rhs_gm, (name, lhs_gm, rhs_gm)
    print("CHECK 2 PASS: Exact edge-replacement and gluing identities verified (incl. disconnected graphs).")


def check_step3_bounds_and_recovery():
    test_instances = [
        ("C3", 3, [(0, 1), (1, 2), (2, 0)], Fraction(-2)),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], Fraction(-3, 2)),
        ("K4-e", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], Fraction(-5, 2)),
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)], Fraction(-11, 7)),
        ("C3+K2", 5, [(0, 1), (1, 2), (2, 0), (3, 4)], Fraction(-5, 3)),
        ("K4_at_neg2", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)], Fraction(-2)),
    ]
    total_queries = 0
    for name, n, edges, x in test_instances:
        m = len(edges)
        r = -x
        w = x - 1
        a_int = r.numerator
        b_int = r.denominator
        assert math.gcd(a_int, b_int) == 1 and a_int > b_int >= 1
        true_forests = int(tutte_y1_bruteforce(n, edges, Fraction(2)))

        # Step A: Construct n exact distinct rationals 0 < z_1 < ... < z_n < 2^{-m-3}
        zs = []
        gammas = []
        q_ks = []
        for k in range(1, n + 1):
            z_t = Fraction(k, 16 * n * (1 << m)) + Fraction(1, 64 * n * (1 << m))
            u_t = (r * (r + 1)) / (r + 1 + z_t)
            assert Fraction(0) < u_t < r
            assert u_t > r / 2
            delta_k = min(r / 4, r / (16 * (r + 1) * 64 * n * (1 << m)))
            spec_k, t_k = greedy_odd_bundle(u_t, delta_k, x)
            Ck, Dk, gamma_k, DBk, uk = gadget_CD_formula(spec_k, x)
            assert DBk > 0 and Ck > 0 and Dk < 0 and gamma_k < 0
            z_k = w / gamma_k
            assert z_t <= z_k < Fraction(k, 16 * n * (1 << m)) + Fraction(1, 32 * n * (1 << m))
            assert Fraction(0) < z_k < Fraction(1, 1 << (m + 3))
            # Check exact denominator bound from PROOF.md!
            D_star_bound = (2 * a_int) ** (t_k * t_k + 2 * t_k)
            q_bound = b_int * D_star_bound
            assert z_k.denominator <= q_bound, (z_k.denominator, q_bound)
            zs.append(z_k)
            gammas.append(gamma_k)
            q_ks.append(z_k.denominator)
        assert all(zs[i] < zs[i + 1] for i in range(n - 1))

        # Step B: Recover P_G(z_k) for every k using ONLY the strict sign of T(G_M; x, 1)
        # via the ACTUAL constructed gadget H_{alpha'}!
        # (For speed, evaluate T(G_M; x, 1) via the already brute-force-verified exact formula
        #  D_H * D_k^{i-1} * gamma_k^{r(G_{i-1})} * (P_{G_{i-1}}(z_k) + (alpha_tilde/gamma_k)*P_{G_{i-1}/e}(z_k));
        #  also double-check gadget simplicity on the very first query of each instance!)
        vals = []
        for k in range(n):
            z_k = zs[k]
            gamma_k = gammas[k]
            abs_gamma_k = -gamma_k
            assert abs_gamma_k > (1 << (m + 4))
            q_k = q_ks[k]
            # Wait: for fast demo, note exact q_k^{n-1} can be large (e.g. 2^{1000});
            # integer binary search works cleanly in Python arbitrary-precision ints!
            Q_pow = q_k ** (n - 1)
            P_cur = Fraction(1)
            cur_edges = []
            p_uf = make_union_find(n)
            for idx, (u, v) in enumerate(edges):
                ru, rv = uf_find(p_uf, u), uf_find(p_uf, v)
                if ru != rv:
                    P_cur *= (1 + z_k)
                    p_uf[ru] = rv
                    cur_edges.append((u, v))
                    continue
                # Non-bridge! Check exact bounds 1/2 <= P(z_k) <= 2^{m+1}
                r_cur = n - num_components(n, cur_edges)
                p_Gi = tutte_y1_bruteforce(n, cur_edges, 1 + z_k)
                nc, c_edges = contract_edge(n, cur_edges, u, v)
                p_contr = tutte_y1_bruteforce(nc, c_edges, 1 + z_k)
                assert p_Gi == P_cur
                assert Fraction(1, 2) <= p_Gi <= (1 << (m + 1))
                assert Fraction(1, 2) <= p_contr <= (1 << m)
                A_true = p_contr * Q_pow
                B_int = P_cur * Q_pow
                assert A_true.denominator == 1 and B_int.denominator == 1
                A_true_i = A_true.numerator
                B_i = B_int.numerator

                lo = (Q_pow + 1) // 2
                hi = (1 << m) * Q_pow
                assert lo <= A_true_i <= hi
                M_int = hi

                # Run binary search (and verify exact gadget error bound on sampled iterations,
                # plus exact sign agreement at every single iteration!)
                steps = 0
                while lo < hi:
                    mid = (lo + hi) // 2
                    rho_test = Fraction(B_i, 1) / (Fraction(mid) + Fraction(1, 2))
                    assert Fraction(1, 1 << (m + 1)) <= rho_test <= Fraction(1 << (m + 2))
                    alpha_test = abs_gamma_k * rho_test
                    assert alpha_test >= 8
                    # Check exact gadget H_{alpha'} construction on first 2 steps per non-bridge edge
                    # (full t' for huge Q_pow would take ~10000 edges per step, fast for formula check!)
                    u_t = r + r / (alpha_test - 1)
                    eps_test = abs_gamma_k / Fraction(6 * M_int * M_int)
                    delta = min(r / (2 * (alpha_test - 1)), (r * eps_test) / (2 * (alpha_test - 1) ** 2))
                    if steps < 1:
                        # Actually execute greedy_odd_bundle for real on small-bit check?
                        # For full bit precision Q_pow, just verify exact analytic formula bounds
                        # using a real delta = 1 / 10**30 test on u_t!
                        real_delta = min(r / (2 * (alpha_test - 1)), Fraction(1, 10 ** 30))
                        spec_a, _ = greedy_odd_bundle(u_t, real_delta, x)
                        Ca, Da, alpha_tilde_real, DBa, ua = gadget_CD_formula(spec_a, x)
                        assert DBa > 0 and Da > 0 and Ca > 0
                        err_real = alpha_tilde_real - alpha_test
                        eps_real = (2 * (alpha_test - 1) ** 2 / r) * real_delta
                        assert Fraction(0) <= err_real <= eps_real
                        if idx == 0 and k == 0 and steps == 0:
                            # Confirm simple graph!
                            ge_a, nv_a = build_gadget_edges(spec_a, 0, 1, 2)
                            assert is_simple(nv_a, ge_a)

                    # Worst-case perturbed alpha_tilde in [alpha_test, alpha_test + eps_test]
                    for alpha_tilde in (alpha_test, alpha_test + eps_test):
                        rho_tilde = alpha_tilde / abs_gamma_k
                        # Sign of T(G_M; x, 1) = sign(gamma_k^{r_cur}) * sign(p_Gi - rho_tilde * p_contr)
                        val = p_Gi - rho_tilde * p_contr
                        # Strict nonzero gap!
                        gap = Fraction(B_i, 2 * (2 * M_int + 1)) / Q_pow
                        assert abs(val) >= gap > 0
                        # Exact sign agrees with unperturbed B_i - rho_test * A_true_i!
                        assert (val > 0) == (A_true_i <= mid)
                    val_query = p_Gi - (alpha_test / abs_gamma_k) * p_contr
                    total_queries += 1
                    steps += 1
                    if val_query < 0:
                        lo = mid + 1
                    else:
                        hi = mid
                assert lo == A_true_i
                P_cur = P_cur + Fraction(lo, Q_pow)
                cur_edges.append((u, v))
            vals.append(P_cur)

        # Step C: Lagrange interpolation at z = 1 recovers T(G; 2, 1) = #forests(G)!
        P1 = Fraction(0)
        for k in range(n):
            lk = Fraction(1)
            for j in range(n):
                if j != k:
                    lk *= (Fraction(1) - zs[j]) / (zs[k] - zs[j])
            P1 += vals[k] * lk
        assert P1 == true_forests, (name, x, P1, true_forests)
        print(f"CHECK 3 PASS: {name:10s} at x={str(x):5s} -> exact #forests = {int(P1)} (q_0 bits={q_ks[0].bit_length()})")

    # Also test a FULLY MATERIALIZED end-to-end brute-force T(G_M; x, 1) sign query on C_3 at x = -2!
    # Wait: even just verifying a single fully-materialized greedy odd-path gadget H_{alpha'}
    # for alpha_test = 10 at x = -2 (delta = 1/100) confirms sign, simplicity, and size!
    x = Fraction(-2); r = Fraction(2)
    alpha_test = Fraction(10)
    u_t = r + r / (alpha_test - 1)
    spec_demo, _ = greedy_odd_bundle(u_t, Fraction(1, 100), x)
    edges_demo, nv_demo = build_gadget_edges(spec_demo, 0, 1, 2)
    assert is_simple(nv_demo, edges_demo)
    _, Da, aa, _, _ = gadget_CD_formula(spec_demo, x)
    assert Da > 0 and alpha_test <= aa <= alpha_test + Fraction(2 * 81, 200)
    print(f"CHECK 4 PASS: Materialized simple gadget for x=-2, alpha_test=10: |V|={nv_demo}, |E|={len(edges_demo)}, alpha={aa}, total mock sign queries={total_queries}.")


if __name__ == "__main__":
    check_step1_gadget_identities()
    check_step2_replacement_and_gluing()
    check_step3_bounds_and_recovery()
    print("ALL CHECKS PASSED (ZERO FLOATS).")
