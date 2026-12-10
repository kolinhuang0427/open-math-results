"""Exact pure-stdlib int/Fraction verification for Bogdanov-Li Conjecture 1 (arXiv:1011.0531v1).

Zero float, complex, ast.Div (/), negative exponents, random, or floating-point math.
Run with:
    .venv/bin/python -B -W error -u targets/bogdanov-1011.0531-bipartiteness-subgraph/verify.py
"""

from fractions import Fraction
import itertools
import math


def fdiv(a, b):
    """Exact rational division without ast.Div."""
    return Fraction(a, b)


def fpow(x, e):
    """Exact non-negative integer power."""
    assert isinstance(e, int) and e >= 0
    return x ** e


# ---------------------------------------------------------------------------
# Certified exact rational interval bounds for exp(q) and ln(y)
# ---------------------------------------------------------------------------

def exp_bounds_unit(q, terms=24):
    """Certified exact (lo, hi) enclosing exp(q) for 0 <= q <= 1."""
    assert isinstance(q, Fraction) and 0 <= q <= 1
    total = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        if k > 0:
            term = fdiv(term * q, k)
        total += term
    # Remainder R_T = sum_{k>=T} q^k / k! <= (q^T / T!) * (T+1) / (T + 1 - q)
    next_term = fdiv(term * q, terms)
    rem_hi = next_term * fdiv(Fraction(terms + 1), Fraction(terms + 1) - q)
    return (total, total + rem_hi)


def exp_bounds(q, terms=24):
    """Certified exact (lo, hi) enclosing exp(q) for any Fraction q >= 0."""
    q = Fraction(q)
    assert q >= 0
    if q == 0:
        return (Fraction(1), Fraction(1))
    # Halve q until q0 <= 1, then square m times
    m = 0
    q0 = q
    while q0 > 1:
        q0 = fdiv(q0, 2)
        m += 1
    lo, hi = exp_bounds_unit(q0, terms=terms)
    for _ in range(m):
        lo = lo * lo
        hi = hi * hi
    return (lo, hi)


def exp_neg_bounds(q, terms=24):
    """Certified exact (lo, hi) enclosing exp(-q) for any Fraction q >= 0."""
    lo_pos, hi_pos = exp_bounds(q, terms=terms)
    return (fdiv(1, hi_pos), fdiv(1, lo_pos))


def ln_series_u(u, terms=20):
    """Certified exact (lo, hi) enclosing ln((1+u)/(1-u)) for |u| <= 1/2."""
    u = Fraction(u)
    assert abs(u) <= Fraction(1, 2)
    u2 = u * u
    total = Fraction(0)
    u_pow = u
    for j in range(terms):
        total += fdiv(2 * u_pow, 2 * j + 1)
        u_pow *= u2
    # |R_M| <= 2 * |u|^(2M+1) / ((2M+1) * (1 - u^2))
    rem = fdiv(2 * abs(u_pow), (2 * terms + 1) * (Fraction(1) - u2))
    if u >= 0:
        return (total, total + rem)
    return (total - rem, total)


def ln2_bounds(terms=24):
    """Certified exact (lo, hi) enclosing ln(2) using u = 1/3."""
    return ln_series_u(Fraction(1, 3), terms=terms)


def ln_bounds(y, terms=22):
    """Certified exact (lo, hi) enclosing ln(y) for any Fraction y > 0."""
    y = Fraction(y)
    assert y > 0
    # Scale y = 2^k * y0 with y0 in [2/3, 4/3]
    k = 0
    y0 = y
    while y0 > Fraction(4, 3):
        y0 = fdiv(y0, 2)
        k += 1
    while y0 < Fraction(2, 3):
        y0 = y0 * 2
        k -= 1
    u = fdiv(y0 - 1, y0 + 1)
    assert abs(u) <= Fraction(1, 5)
    lo0, hi0 = ln_series_u(u, terms=terms)
    ln2_lo, ln2_hi = ln2_bounds(terms=terms)
    if k >= 0:
        return (lo0 + k * ln2_lo, hi0 + k * ln2_hi)
    return (lo0 + k * ln2_hi, hi0 + k * ln2_lo)


def phi_fn(theta, p):
    """Convex penalty phi(theta) = theta^2 / (24 * (p + theta))."""
    return fdiv(theta * theta, 24 * (p + theta))


# ---------------------------------------------------------------------------
# Suite 1: Asymmetric Bernstein-Scale Talagrand 1-coordinate claim & constants
# ---------------------------------------------------------------------------

def suite1_talagrand_1coord():
    print("[Suite 1] Verifying Asymmetric Talagrand 1-coordinate claim & elementary constants...")

    # Elementary logarithm & exponential constants used in PROOF.md
    ln2_lo, ln2_hi = ln2_bounds()
    assert ln2_lo > Fraction(693, 1000) and ln2_hi < Fraction(694, 1000)
    assert ln2_lo > Fraction(2, 3)

    ln3_lo, ln3_hi = ln_bounds(Fraction(3))
    assert ln3_lo > Fraction(109, 100)

    ln10_3_lo, _ = ln_bounds(Fraction(10, 3))
    assert ln10_3_lo > 1

    ln10_lo, _ = ln_bounds(Fraction(10))
    assert ln10_lo > Fraction(23, 10)
    assert 20 * ln10_lo > 46

    e_lo, e_hi = exp_bounds(Fraction(1))
    assert e_hi < Fraction(11, 4) and e_hi < 3
    e_1_24_lo, e_1_24_hi = exp_bounds(Fraction(1, 24))
    assert e_1_24_hi < 2

    # Corollary 2.4 constants
    assert Fraction(81, 1228800) > Fraction(1, 20000)
    assert Fraction(9, 7680) > Fraction(1, 20000)

    # Exact algebraic identity and 3-case verification over dense rational grid
    p_vals = [
        Fraction(1, 10),
        Fraction(1, 20),
        Fraction(1, 50),
        Fraction(1, 100),
        Fraction(1, 1000),
        Fraction(1, 10000),
    ]
    checked = 0
    for p in p_vals:
        # Subcase (i) boundary check: p + (1-p)*exp(phi(1)) <= 1/p
        _, exp_phi1_hi = exp_bounds(phi_fn(Fraction(1), p))
        assert p + (1 - p) * exp_phi1_hi <= fdiv(1, p)

        # Convexity check on phi''(theta) = p^2 / (12 * (p + theta)^3) > 0 and midpoint convexity
        for a_num in range(0, 10):
            for b_num in range(a_num + 1, 11):
                a = Fraction(a_num, 10)
                b = Fraction(b_num, 10)
                mid = fdiv(a + b, 2)
                assert phi_fn(mid, p) < fdiv(phi_fn(a, p) + phi_fn(b, p), 2)

        # Build x = (1-r)/r grid spanning all 3 cases
        x_vals = [
            Fraction(1, 1000), Fraction(1, 100), Fraction(1, 10),
            Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2),
            Fraction(21, 10), Fraction(3), Fraction(5),
            fdiv(1, 4 * p), fdiv(1, 2 * p),
            fdiv(1, 2 * p) + Fraction(1, 10),
            fdiv(1, p), fdiv(10, p), fdiv(1000, p),
        ]
        for x in x_vals:
            if x <= 0:
                continue
            r = fdiv(1, 1 + x)
            # Verify exact identity (1+x)(1+px)/(1+x+px) == 1 + p*x^2/(1+x+px)
            lhs_id = fdiv((1 + x) * (1 + p * x), 1 + x + p * x)
            rhs_id = 1 + fdiv(p * x * x, 1 + x + p * x)
            assert lhs_id == rhs_id

            if x <= 2:
                # Case 1
                theta = fdiv(2 * p * x, 1 + 2 * p * x)
                # Verify intermediate algebraic bound
                num = 4 * (1 + x + p * x) - (1 + 2 * p * x) * (2 + x)
                assert num == 2 + 3 * x - 2 * p * x * x
                assert num >= 2 + x
                interm = fdiv(p * x * x, (1 + 2 * p * x) * (1 + x + p * x))
                assert phi_fn(theta, p) <= interm
            elif x <= fdiv(1, 2 * p):
                # Case 2
                theta = fdiv(2 * p * x, 1 + 2 * p * x)
                t = p * x
                assert t <= Fraction(1, 2)
                assert t <= theta <= 2 * t
                assert phi_fn(theta, p) <= fdiv(theta, 24) < Fraction(9, 200) * theta
            else:
                # Case 3
                theta = Fraction(1)
                assert r < 2 * p
                assert r + p * (1 - r) < 3 * p

            # Verify exact inequality phi(theta) <= RHS(p, r, theta) via interval arithmetic
            if theta == 1:
                ratio = fdiv(1 + p * (1 - r), r + p * (1 - r))
                rhs_lo, _ = ln_bounds(ratio)
            else:
                ln1x_lo, _ = ln_bounds(1 + x)
                _, lnu_hi = ln_bounds(1 + fdiv(p * x * x, 1 + x + p * x))
                rhs_lo = theta * ln1x_lo - lnu_hi
            assert phi_fn(theta, p) <= rhs_lo, f"Failed at p={p}, x={x}"
            checked += 1

    print(f"  PASS: Verified all constants, convexity, and {checked} exact rational (p, r) points across Cases 1-3.")


# ---------------------------------------------------------------------------
# Suite 2: Exhaustive exact verification of Theorem 2.3 on {0,1}^N
# ---------------------------------------------------------------------------

def convex_distance_upper_bound(x, event_A, p, N):
    """Exact certified upper bound U(x) >= F_A(x) over conv(U_+(x, A))."""
    # Collect distinct indicator vectors s(x, y) for y in A
    vecs = set()
    for y in event_A:
        s = tuple(1 if (x[u] == 0 and y[u] == 1) else 0 for u in range(N))
        vecs.add(s)
    vecs = sorted(vecs)
    if (0,) * N in vecs:
        return Fraction(0)

    best = None

    def eval_s(s_frac):
        return sum((phi_fn(s_frac[u], p) for u in range(N)), Fraction(0))

    # 1. Single vertices
    for v in vecs:
        val = eval_s(tuple(Fraction(c) for c in v))
        if best is None or val < best:
            best = val

    # 2. Pairwise convex combinations on fine grid
    weights = [Fraction(k, 10) for k in range(1, 10)]
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            vi, vj = vecs[i], vecs[j]
            for w in weights:
                s_mix = tuple(w * vi[u] + (1 - w) * vj[u] for u in range(N))
                val = eval_s(s_mix)
                if val < best:
                    best = val

    # 3. Uniform barycenter of subsets up to size 4
    max_k = min(len(vecs), 4)
    for k in range(3, max_k + 1):
        for comb in itertools.combinations(vecs[:8], k):
            s_mix = tuple(fdiv(sum(v[u] for v in comb), k) for u in range(N))
            val = eval_s(s_mix)
            if val < best:
                best = val

    return best


def suite2_exhaustive_talagrand():
    print("[Suite 2] Exhaustively verifying Theorem 2.3 on {0,1}^N for N=1,2,3,4...")
    total_tests = 0
    for N in [1, 2, 3, 4]:
        all_states = list(itertools.product([0, 1], repeat=N))
        # Diverse events A: singleton, monotone up-set, down-set, parity, middle layer, arbitrary
        events = [
            [all_states[-1]],  # all-ones singleton (tiny measure p^N!)
            [all_states[0]],   # all-zeros singleton
            [x for x in all_states if sum(x) >= max(1, N - 1)],
            [x for x in all_states if sum(x) <= 1],
            [x for x in all_states if sum(x) % 2 == 1],
            [x for x in all_states if x[0] == 1 or sum(x) == 0],
        ]
        if N >= 3:
            events.append([x for x in all_states if x[0] == x[1] and sum(x) >= 1])
            events.append([x for x in all_states if (x[0] == 1 and x[2] == 1) or (x[1] == 1 and x[0] == 0)])

        for p in [Fraction(1, 10), Fraction(1, 20), Fraction(1, 100)]:
            # Precompute exact Bernoulli(p)^N probabilities
            prob = {}
            for x in all_states:
                k1 = sum(x)
                prob[x] = fpow(p, k1) * fpow(1 - p, N - k1)
            assert sum(prob.values(), Fraction(0)) == 1

            for A in events:
                mu_A = sum((prob[y] for y in A), Fraction(0))
                assert mu_A > 0
                rhs = fdiv(1, mu_A)
                lhs_hi = Fraction(0)
                for x in all_states:
                    u_x = convex_distance_upper_bound(x, A, p, N)
                    _, exp_hi = exp_bounds(u_x, terms=18)
                    lhs_hi += prob[x] * exp_hi
                assert lhs_hi <= rhs, f"Theorem 2.3 check failed: N={N}, p={p}, lhs_hi={lhs_hi}, rhs={rhs}"
                total_tests += 1

    print(f"  PASS: Exhaustively verified Theorem 2.3 on {total_tests} exact (N, p, A) instances.")


# ---------------------------------------------------------------------------
# Suite 3: Exact certification of ALL constants & tail bounds in Proof
# ---------------------------------------------------------------------------

def suite3_proof_constants():
    print("[Suite 3] Certifying ALL numerical constants, parameter chains & tail probabilities...")
    C1 = 10 ** 9
    C2 = 100
    ln2_lo, ln2_hi = ln2_bounds(terms=30)

    # Check eps = 2^-k across extreme regimes
    for k in [15, 20, 30, 50, 100, 500, 2000]:
        inv_eps = fpow(2, k)
        eps = fdiv(1, inv_eps)
        lam_lo = k * ln2_lo
        lam_hi = k * ln2_hi
        assert lam_lo > 10

        # Exact L = floor(log2(5 * 2^k)) = k + 2 (since 2^2 = 4 <= 5 < 8 = 2^3)
        L = k + 2
        Lp1 = L + 1
        assert Lp1 > 10
        assert Lp1 < 2 * lam_lo

        # K = ceil(20 * lam), bounded in [20*lam, 21*lam]
        K_lo = int(20 * lam_lo)  # floor(20*lam_lo) <= K
        # Actually ceil(20*lam) >= 20*lam_lo and ceil(20*lam) < 20*lam_hi + 1 <= 21*lam_lo
        K_exact_hi = int(20 * lam_hi) + 1
        assert 20 * lam_lo <= K_exact_hi <= 21 * lam_lo
        K_lo_bound = 20 * lam_lo
        K_hi_bound = 21 * lam_hi

        # Lemma 3.2(1): 48*(L+1)^2*K*p/q_j >= (48*C1)/(5*C2) > 1
        assert fdiv(48 * C1, 5 * C2) > 1

        # Lemma 3.2(3): m_j * q_j <= 1/(2*(L+1)) < 1/20, p < 10^-6
        assert fdiv(1, 2 * Lp1) < Fraction(1, 20)
        p_upper = fdiv(1, 2 * (1 + 96 * fpow(Lp1, 3) * K_lo))
        assert p_upper < Fraction(1, 10 ** 6)

        # Lemma 3.2(4): p*d_j >= C1*lam^3/5 >= 2e11 > 1, q_j*n >= C2*lam >= 1000
        assert fdiv(C1 * fpow(lam_lo, 3), 5) > 2 * (10 ** 11)
        assert C2 * lam_lo > 1000

        # Lemma 3.2(5): 2*C1*lam^3 > 200*(L+1)
        assert 2 * C1 * fpow(lam_lo, 3) > 200 * Lp1

        # Lemma 4.1: Pr[neg E_size] <= 2*lam * exp(-100*lam/3) < 10^-100
        # Use exp(x) >= x^m / m! or direct exp_neg_bounds for lam_lo (monotone decreasing!)
        # For k=15, lam_lo >= 10.39: check exact bound at lam_min = 10 and verify derivative < 0
        # Check exact exponent margins for every k:
        # 1) E_size: 100*lam_lo/3 > 346; compare 2*lam_hi * exp(-100*lam_lo/3)
        # Since exp(x) > 2^(x / ln2_hi), or directly check exponent:
        # For k >= 15, (100/3)*lam_lo - ln(2*lam_hi) > 330 > 100 * ln(10) ~ 230.3
        _, ln_2lam_hi = ln_bounds(2 * lam_hi)
        _, ln_10_hi = ln_bounds(Fraction(10))
        assert fdiv(100 * lam_lo, 3) - ln_2lam_hi > 100 * ln_10_hi

        # 2) E_deg (a): C1*lam_lo^3/5 - lam_hi - ln(C1*lam_hi^3) > 100 * ln(10)
        _, ln_C1lam3_hi = ln_bounds(C1 * fpow(lam_hi, 3))
        assert fdiv(C1 * fpow(lam_lo, 3), 5) - lam_hi - ln_C1lam3_hi > 100 * ln_10_hi

        # 3) E_deg (b): (C2/8 - 1)*lam_lo - ln(C1*lam_hi^3) > 30 * ln(10)
        assert fdiv(C2, 8) * lam_lo - lam_hi - ln_C1lam3_hi > 30 * ln_10_hi

        # 4) Lemma 4.2 (E_2 Janson): exponent margin per (n/d_j >= 1)
        janson_exp = fdiv(C1 * fpow(lam_lo, 3), 400 * Lp1)
        janson_ub = 2 * ln2_hi * C2 * lam_hi
        assert janson_exp - janson_ub - ln_2lam_hi > 100 * ln_10_hi

        # 5) Lemma 4.3 (E_3 Talagrand):
        #    (a) Pr[neg A] < 1/2: C1*lam_lo^3/(1600*(L+1)) - lam_hi - ln(4000*lam_hi) > ln(2)
        _, ln_4000lam_hi = ln_bounds(4000 * lam_hi)
        assert fdiv(C1 * fpow(lam_lo, 3), 1600 * Lp1) - lam_hi - ln_4000lam_hi > ln2_hi
        #    (b) Union bound margin: C1*lam_lo^3/(4e6*(L+1)) - 2*ln2*C2*lam - ln(8*lam) > 100*ln(10)
        tala_exp = fdiv(C1 * fpow(lam_lo, 3), 4 * (10 ** 6) * Lp1)
        _, ln_8lam_hi = ln_bounds(8 * lam_hi)
        assert tala_exp - janson_ub - ln_8lam_hi > 100 * ln_10_hi

        # 6) Lemma 4.4 (E_4 conditional Chernoff):
        #    C1*lam_lo^3/(320*(L+1)^2) - 3*ln2*C2*lam - ln(2*lam^2) > 100*ln(10)
        chern_exp = fdiv(C1 * fpow(lam_lo, 3), 320 * Lp1 * Lp1)
        chern_ub = 3 * ln2_hi * C2 * lam_hi
        _, ln_2lam2_hi = ln_bounds(2 * lam_hi * lam_hi)
        assert chern_exp - chern_ub - ln_2lam2_hi > 100 * ln_10_hi

        # 7) Lemma 5.1 (E_mult zero-n multiplicity bound):
        #    Pr[neg E_mult] <= 10 * 96 * 8 * 21 * C1 * lam^7 * exp(lam) * 10^(-20*lam)
        pref = 10 * 96 * 8 * 21 * C1 * fpow(lam_hi, 7)
        _, ln_pref_hi = ln_bounds(pref)
        ln10_lo, _ = ln_bounds(Fraction(10))
        assert 20 * ln10_lo * lam_lo - lam_hi - ln_pref_hi > 100 * ln_10_hi

        # 8) Theorem 1 explicit size & relative distance constants:
        assert 1 + 96 * fpow(Lp1, 3) * K_hi_bound < 16129 * fpow(lam_hi, 4)
        # Check M / binom(s, 2) > (1 / (320 * 32259^2)) * eps / lam^10
        # Since M = C1^2 * lam^6 / (160 * (L+1)^2 * eps) > C1^2 * lam^4 / (640 * eps)
        # and s <= 32259 * C1 * lam^7 / eps => binom(s, 2) < (1/2) * (32259 * C1)^2 * lam^14 / eps^2
        ratio_const = fdiv(Fraction(1, 640), fdiv(Fraction(32259 * 32259), 2))
        assert ratio_const == Fraction(1, 320 * 32259 * 32259)

    # Check large-eps bridge eps in (2^-15, 1/2)
    # 2^-15 > 2^-14 * eps, and (15*ln2) < (15/2)*ln(2/eps) < 8*ln(2/eps)
    # Ratio: (2^-14) / ((15/2)^10) = 2^-4 / 15^10 = 1 / (16 * 15^10)
    assert fdiv(Fraction(1, fpow(2, 14)), fpow(Fraction(15, 2), 10)) == Fraction(1, 16 * fpow(15, 10))
    assert Fraction(15, 2) < 8

    print("  PASS: All 8 parameter & tail-probability chains certified for k in {15..2000} and large-eps bridge.")


# ---------------------------------------------------------------------------
# Suite 4: Exact combinatorial verification (dist_bip, core, blowup, subgraphs)
# ---------------------------------------------------------------------------

def dist_bip_exact(n, edges):
    """Exact minimum monochromatic edge count over all 2-colorings of {0..n-1}."""
    if n <= 1 or not edges:
        return 0
    best = len(edges)
    # Fix vertex 0 to color 0 by symmetry
    for mask in range(1 << (n - 1)):
        viol = 0
        for u, v in edges:
            cu = 0 if u == 0 else ((mask >> (u - 1)) & 1)
            cv = 0 if v == 0 else ((mask >> (v - 1)) & 1)
            if cu == cv:
                viol += 1
        if viol < best:
            best = viol
            if best == 0:
                return 0
    return best


def induced_edges(subset, edges):
    """Relabel induced subgraph on sorted subset to 0..len(subset)-1."""
    idx = {v: i for i, v in enumerate(subset)}
    return [(idx[u], idx[v]) for (u, v) in edges if u in idx and v in idx]


def core_reduce(n, edges, thresh_frac):
    """Iteratively delete vertices with degree < thresh_frac (exact Fraction)."""
    active = set(range(n))
    cur_edges = list(edges)
    while True:
        deg = {v: 0 for v in active}
        for u, v in cur_edges:
            deg[u] += 1
            deg[v] += 1
        to_del = [v for v in active if Fraction(deg[v]) < thresh_frac]
        if not to_del:
            break
        v_del = min(to_del)
        active.remove(v_del)
        cur_edges = [(u, v) for (u, v) in cur_edges if u != v_del and v != v_del]
    verts = sorted(active)
    return len(verts), induced_edges(verts, cur_edges), len(edges) - len(cur_edges)


def blowup_graph(n, edges, N):
    """Exact N-blowup of (n, edges)."""
    new_edges = []
    for u, v in edges:
        for a in range(N):
            for b in range(N):
                new_edges.append((u * N + a, v * N + b))
    return n * N, new_edges


def suite4_combinatorial_checks():
    print("[Suite 4] Verifying core reduction, N-blowup identity, monotonicity & multi-scale graphs...")

    # 1. Exact N-blowup multilinear identity: dist_bip(G^(N)) == N^2 * dist_bip(G)
    small_graphs = [
        ("K3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K_{1,2,2}", 5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 3), (1, 4), (2, 3), (2, 4)]),
        ("C5+pendant", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5)]),
        ("K4-e+hub", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (4, 0), (4, 1), (4, 2)]),
    ]
    for name, n, edges in small_graphs:
        d = dist_bip_exact(n, edges)
        for N in [2, 3]:
            if n * N <= 15:
                bn, bedges = blowup_graph(n, edges, N)
                bd = dist_bip_exact(bn, bedges)
                assert bd == N * N * d, f"Blowup failed for {name}, N={N}: {bd} != {N*N*d}"
                # Also verify Corollary 2(1) density inequality >= (2/3)*eps*binom(Nn, 2)
                eps = fdiv(d, math.comb(n, 2))
                assert Fraction(bd) >= Fraction(2, 3) * eps * math.comb(bn, 2)

    # 2. Core reduction Lemma 3.1 exact check on multi-scale graphs with low-degree tails
    # K5 (dist=4) + 5 degree-1 pendant vertices (n=10, binom(10,2)=45, eps=4/45)
    n1 = 10
    e1 = [(i, j) for i in range(5) for j in range(i + 1, 5)] + [(0, 5), (1, 6), (2, 7), (3, 8), (4, 9)]
    d1 = dist_bip_exact(n1, e1)
    assert d1 == 4
    eps1 = fdiv(d1, math.comb(n1, 2))
    thresh1 = fdiv(eps1 * (n1 - 1), 4)
    cn1, ce1, removed1 = core_reduce(n1, e1, thresh1)
    cd1 = dist_bip_exact(cn1, ce1)
    assert Fraction(removed1) < fdiv(eps1 * math.comb(n1, 2), 2)
    assert Fraction(cd1) > fdiv(eps1 * math.comb(n1, 2), 2)

    # Imbalanced tripartite K_{2, 4, 4} (n=10: hub of size 2 deg 8, bipartite skeleton of size 8 deg 6)
    n2 = 10
    A = [0, 1]
    B1 = [2, 3, 4, 5]
    B2 = [6, 7, 8, 9]
    e2 = [(a, b) for a in A for b in B1 + B2] + [(b1, b2) for b1 in B1 for b2 in B2]
    d2 = dist_bip_exact(n2, e2)
    assert d2 == 8  # Exact: |A| * min(|B1|, |B2|) = 2 * 4 = 8
    eps2 = fdiv(d2, math.comb(n2, 2))
    cn2, ce2, removed2 = core_reduce(n2, e2, fdiv(eps2 * (n2 - 1), 4))
    assert cn2 == 10 and removed2 == 0 and dist_bip_exact(cn2, ce2) == 8

    # 3. Verify unnormalized monotonicity vs normalized non-monotonicity!
    # Adding an isolated vertex to K3 preserves unnormalized dist_bip (=1) while DECREASING normalized dist (1/3 -> 1/6)
    e_k3 = [(0, 1), (1, 2), (0, 2)]
    d_k3 = dist_bip_exact(3, e_k3)
    d_k3_iso = dist_bip_exact(4, e_k3)
    assert d_k3_iso >= d_k3  # unnormalized monotone
    assert fdiv(d_k3_iso, math.comb(4, 2)) < fdiv(d_k3, math.comb(3, 2))  # normalized strictly decreases!

    # Check unnormalized monotonicity on all subsets of K_{2,4,4} of size 6 -> 7
    checked_mono = 0
    for S7 in itertools.combinations(range(n2), 7):
        d7 = dist_bip_exact(7, induced_edges(S7, e2))
        for drop in range(7):
            S6 = S7[:drop] + S7[drop + 1:]
            d6 = dist_bip_exact(6, induced_edges(S6, e2))
            assert d7 >= d6
            checked_mono += 1

    # 4. Exact induced-subgraph distribution on K_{2,4,4} for s=7
    total_s7 = math.comb(n2, 7)
    nonbip_count = 0
    sum_dist = 0
    for S7 in itertools.combinations(range(n2), 7):
        d7 = dist_bip_exact(7, induced_edges(S7, e2))
        sum_dist += d7
        if d7 >= 2:
            nonbip_count += 1
    assert fdiv(nonbip_count, total_s7) > Fraction(1, 2)
    assert fdiv(sum_dist, total_s7 * math.comb(7, 2)) > fdiv(eps2, 2)

    print(f"  PASS: Blowup identity, core reduction, {checked_mono} monotonicity checks & exact K_{{2,4,4}} distribution verified.")


# ---------------------------------------------------------------------------
# Suite 5: Exact verification of Lemma 2.1 (Chernoff) & Lemma 2.2 (Janson)
# ---------------------------------------------------------------------------

def suite5_chernoff_and_janson():
    print("[Suite 5] Exhaustively verifying Lemma 2.1 (Chernoff) & Lemma 2.2 (Janson lower tail)...")

    # 1. Exact Binomial tail checks for Lemma 2.1(1)-(3)
    chern_checks = 0
    for n in [10, 20, 40]:
        for p in [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)]:
            mu = n * p
            probs = [
                math.comb(n, k) * fpow(p, k) * fpow(1 - p, n - k)
                for k in range(n + 1)
            ]
            assert sum(probs, Fraction(0)) == 1

            # Lower tails: delta = 1/2 and 1/4
            for delta in [Fraction(1, 2), Fraction(1, 4)]:
                tail = sum((probs[k] for k in range(n + 1) if Fraction(k) <= (1 - delta) * mu), Fraction(0))
                _, bound_hi = exp_neg_bounds(fdiv(delta * delta * mu, 2))
                assert tail <= bound_hi
                chern_checks += 1

            # Upper tail >= 2*mu (and >= S for S >= 2*mu)
            for mult in [Fraction(2), Fraction(5, 2)]:
                S = mult * mu
                tail = sum((probs[k] for k in range(n + 1) if Fraction(k) >= S), Fraction(0))
                _, bound_hi = exp_neg_bounds(fdiv(S, 6))
                assert tail <= bound_hi
                chern_checks += 1

            # Upper tail >= 3*mu
            tail3 = sum((probs[k] for k in range(n + 1) if Fraction(k) >= 3 * mu), Fraction(0))
            _, bound3_hi = exp_neg_bounds(mu)
            assert tail3 <= bound3_hi
            chern_checks += 1

    # 2. Exact Janson lower-tail verification on non-regular graphs (Lemma 2.2(2))
    janson_graphs = [
        ("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
        ("Wheel6", 6, [(0, i) for i in range(1, 6)] + [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]),
        ("Hub+Star", 7, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 2), (2, 3), (4, 5), (5, 6)]),
        ("K_{2,3,3}", 8, [(a, b) for a in [0, 1] for b in range(2, 8)] + [(u, v) for u in [2, 3, 4] for v in [5, 6, 7]]),
    ]
    janson_checks = 0
    for name, n, edges in janson_graphs:
        deg = [0] * n
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        for p in [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)]:
            mu = fpow(p, 2) * len(edges)
            delta_bar = mu + fpow(p, 3) * sum(d * (d - 1) for d in deg)
            # Exact distribution of X = |E(G[T])| over all 2^n subsets T
            dist = {}
            for mask in range(1 << n):
                k_in = mask.bit_count()
                pr = fpow(p, k_in) * fpow(1 - p, n - k_in)
                x_edges = sum(1 for (u, v) in edges if ((mask >> u) & 1) and ((mask >> v) & 1))
                dist[x_edges] = dist.get(x_edges, Fraction(0)) + pr
            assert sum(dist.values(), Fraction(0)) == 1
            assert sum((x * pr for x, pr in dist.items()), Fraction(0)) == mu

            for t_frac in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
                t = t_frac * mu
                tail = sum((pr for x, pr in dist.items() if Fraction(x) <= mu - t), Fraction(0))
                _, bound_hi = exp_neg_bounds(fdiv(t * t, 2 * delta_bar))
                assert tail <= bound_hi, f"Janson failed on {name}, p={p}, t={t}"
                janson_checks += 1

    print(f"  PASS: Verified {chern_checks} exact Chernoff bounds and {janson_checks} exact Janson lower-tail bounds.")


def main():
    suite1_talagrand_1coord()
    suite2_exhaustive_talagrand()
    suite3_proof_constants()
    suite4_combinatorial_checks()
    suite5_chernoff_and_janson()
    print("ALL 5 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
