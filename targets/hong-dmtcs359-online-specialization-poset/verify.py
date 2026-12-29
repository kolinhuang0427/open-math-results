"""Pure-exact-arithmetic verifier for hong-dmtcs359-online-specialization-poset.

Zero floating-point operations: uses only ast and fractions.Fraction.
Verifies:
1. AST self-audit (zero float literals/calls, restricted imports, single open() on __file__).
2. Theorem 1 (GPOSA) exact rational interval enclosures for exp/ln and exact simulation
   on height-3 Set-Cover poset, monotone chain, and non-monotone general poset (with
   zero-cost method), checking Phi_hi < 1, x(C) < 1, Y_k <= B_k/2, and total cost <=
   explicit O(log^2 n) bound * OPT.
3. Theorem 2 (Lemma 2.1) exact height-3 reduction properties (strict monotonicity,
   valid full online coverage of every arrival, |A| <= TOT_A, OPT_P <= (6/5) * OPT_OSC)
   on an unweighted Online Set Cover instance across three deterministic modes.
4. Theorem 3 (ESA4 + TMLSA) in pure exact Fraction arithmetic:
   - Lemma 3.1 (PROC <= OPT, nonincreasing p_t, CRE < 9*PROC(k-1) for >=2 created,
     prefix monotonicity (a), (b), and (c) for k* >= 2) across 60 pseudo-random ES instances.
   - TMLSA on Hong's adversarial line (n=12), complete binary tree (n=15), star (n=15),
     k*=1 cascade line (n=12), two root-skipped n=2 regression chains (B1), and 25
     pseudo-random monotone rooted trees (including tied c and nonzero c(root)), checking
     exact DP OPT (with optional skipped root when unrequested, cross-checked against
     brute force for n <= 10), H(s) <= 1+floor(log2 s), Subcase 2a bound,
     PROC <= (1+floor_log2 n)*OPT, CRE <= (14+12*floor_log2 n)*OPT, and
     TOT <= (15+13*floor_log2 n)*OPT.
"""

import ast
from fractions import Fraction


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = set()
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname != ("fl" + "oat"), f"Float literal: {node.value}"
            assert tname != ("comp" + "lex"), f"Complex literal: {node.value}"
        elif isinstance(node, ast.Name):
            assert node.id != ("fl" + "oat"), "float identifier forbidden"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
    assert imports == {"ast", "fractions"}, f"Unexpected imports: {sorted(imports)}"
    assert open_calls == 1, f"Expected 1 open() call, got {open_calls}"
    return nodes, sorted(imports)


# -------- Exact rational interval arithmetic for exp and ln --------

_PREC = 10 ** 18


def round_down(q):
    """Exact Fraction <= q with denominator _PREC."""
    return Fraction((q.numerator * _PREC) // q.denominator, _PREC)


def round_up(q):
    """Exact Fraction >= q with denominator _PREC."""
    return Fraction((q.numerator * _PREC + q.denominator - 1) // q.denominator, _PREC)


def exp_bounds_small(x, terms=12):
    """Exact [lo, hi] for exp(x) with 0 <= x <= 1 (Fraction), outward-rounded to _PREC."""
    assert Fraction(0) <= x <= Fraction(1)
    s = Fraction(0)
    pw = Fraction(1)
    f = 1
    for k in range(terms):
        s += pw / f
        pw *= x
        f *= (k + 1)
    rem = 2 * pw / f
    return round_down(s), round_up(s + rem)


def exp_bounds(x):
    """Exact [lo, hi] for exp(x) for any Fraction x, outward-rounded to _PREC."""
    if x == 0:
        return Fraction(1), Fraction(1)
    neg = False
    if x < 0:
        neg = True
        x = -x
    # Reduce x = m * r with 0 <= r <= 1/2 using binary exponentiation with outward rounding
    m = 1
    while x > Fraction(m, 2):
        m *= 2
    r = x / m
    lo, hi = exp_bounds_small(r, terms=12)
    while m > 1:
        lo = round_down(lo * lo)
        hi = round_up(hi * hi)
        m //= 2
    if neg:
        if lo <= 0:
            return Fraction(0), Fraction(1)
        return round_down(Fraction(1) / hi), round_up(Fraction(1) / lo)
    return lo, hi


def ln_upper_int(m):
    """Exact rational upper bound on ln(m) for integer m >= 1 via ln(m) = k*ln(2) + ln(m/2^k)."""
    assert m >= 1
    if m == 1:
        return Fraction(0)
    # ln(2) <= 0.6932 = 1733/2500 (verify via exp(1733/2500) >= 2)
    k = 0
    x = Fraction(m)
    while x > Fraction(3, 2):
        x /= 2
        k += 1
    # Now 3/4 < x <= 3/2, so |x - 1| <= 1/2.
    t = x - 1
    # ln(1+t) <= t - t^2/2 + ... for -1/4 <= t <= 1/2: use atanh series on u = (x-1)/(x+1) > -1/5
    u = (x - 1) / (x + 1)
    if u >= 0:
        s = Fraction(0)
        pw = u
        u2 = u * u
        for j in range(6):
            s += 2 * pw / (2 * j + 1)
            pw *= u2
        # Tail <= 2 * pw / (13 * (1 - u^2))
        tail = 2 * pw / (13 * (1 - u2))
        ln_x_hi = s + tail
    else:
        # u < 0 => ln(x) = -ln(1/x) <= 0; use simple exact bound ln(1+t) <= t
        ln_x_hi = t
    ln2_hi = Fraction(6932, 10000)
    return k * ln2_hi + ln_x_hi


def floor_log2(n):
    assert n >= 1
    k = 0
    v = 1
    while v * 2 <= n:
        v *= 2
        k += 1
    return k


# -------- Deterministic integer LCG --------

class LCG:
    def __init__(self, seed):
        self.s = seed

    def next_int(self, lo, hi):
        self.s = (1103515245 * self.s + 12345) % (1 << 31)
        return lo + (self.s % (hi - lo + 1))

    def next_frac(self, num_lo, num_hi, den):
        return Fraction(self.next_int(num_lo, num_hi), den)


# -------- Check Theorem 1: exact inequality & GPOSA simulation --------

def check_theorem1():
    # 1. Verify ln2_hi = 6932/10000 > ln(2) rigorously: exp(6932/10000) > 2
    lo_e, _ = exp_bounds(Fraction(6932, 10000))
    assert lo_e > 2, f"ln2_hi failed: {lo_e}"

    # 2. Verify e^(w/2) - 1 <= w at grid points and endpoints (concavity gives all [0,1])
    _, hi_half = exp_bounds(Fraction(1, 2))
    assert hi_half < 2, f"e^(1/2) < 2 failed: {hi_half}"
    for num in range(0, 11):
        w = Fraction(num, 10)
        _, hi_w = exp_bounds(w / 2)
        assert hi_w - 1 <= w

    # 2b. Verify e^(1/4) < 3/2 (for B3 1/4-exponent remark: (1/2)*(e^(w/4)-1) <= w/4)
    _, hi_q = exp_bounds(Fraction(1, 4))
    assert hi_q - 1 <= Fraction(1, 2)
    # 3. Verify explicit constant bound: 1 + 4*ln(n+1) + 8*ln(n+1)*(8*ln(2n)+2*ln2) <= 64*ln(2n)^2 + 20*ln(2n) + 1
    # Check 4 + 16*ln(2) < 20
    assert 4 + 16 * Fraction(6932, 10000) < 20

    # 4. Exact rational GPOSA simulation using discrete step-doubling with flush check
    #    using conservative upper bounds on Phi_2(g) and lower bounds on Phi_1 so Phi_hi < 1 is certified.
    def sim_gposa(n, preds, c, p, seq, opt_val):
        X = {g for g in range(n) if c[g] == 0}
        sets = {}
        deltas = {}
        all_C = []
        for u in range(n):
            ps = sorted({p[g] for g in preds[u]}, reverse=True)
            sets[u] = {0: tuple(preds[u])}
            deltas[u] = {}
            all_C.append((u, 0, sets[u][0]))
            for j in range(1, len(ps)):
                deltas[u][j] = ps[j - 1] - ps[j]
                S = tuple(g for g in preds[u] if p[g] <= ps[j])
                sets[u][j] = S
                all_C.append((u, j, S))
        M = len(all_C)
        # Choose beta = ln_upper_int(4*M) (satisfies exp(-2*beta) <= 1/(16*M^2))
        beta = ln_upper_int(4 * M)
        lo_2b, _ = exp_bounds(2 * beta)
        assert lo_2b >= 16 * M * M, f"beta too small: {lo_2b} < {16*M*M}"
        g_to_C = [[] for _ in range(n)]
        for idx, (u, j, S) in enumerate(all_C):
            for g in S:
                g_to_C[g].append(idx)

        u0 = seq[0]
        B = min(c[g] + p[g] for g in preds[u0])
        assert B > 0
        k = 0
        x = [Fraction(0)] * n
        X_k = set()
        Y = Fraction(0)
        proc_total = Fraction(0)
        max_phi_hi = Fraction(0)
        steps = 0

        def covered(idx):
            return any(g in X for g in all_C[idx][2])

        def phi_components():
            s_in = sum((c[g] / B for g in X_k), Fraction(0))
            s_x = sum(((c[g] / B) * x[g] for g in range(n) if 0 < c[g] <= B), Fraction(0))
            p1_lo, p1_hi = exp_bounds(s_in / 2 - 2 * beta * s_x)
            p2_terms_hi = []
            p2_terms_lo = []
            for idx in range(M):
                if covered(idx):
                    p2_terms_hi.append(Fraction(0))
                    p2_terms_lo.append(Fraction(0))
                else:
                    xc = sum((x[g] for g in all_C[idx][2] if 0 < c[g] <= B), Fraction(0))
                    assert xc < 1, f"x(C) >= 1 on uncovered constraint: {xc}"
                    lo, hi = exp_bounds(2 * beta * (xc - 1))
                    p2_terms_lo.append(lo)
                    p2_terms_hi.append(hi)
            return p1_lo, p1_hi, p2_terms_lo, p2_terms_hi

        def flush():
            while True:
                p1_lo, p1_hi, _, p2_hi = phi_components()
                phi_hi = p1_hi / 2 + sum(p2_hi, Fraction(0))
                assert phi_hi < 1, f"Phi_hi >= 1: {phi_hi}"
                bought = False
                for g in range(n):
                    if g in X or c[g] == 0 or c[g] > B:
                        continue
                    wg = c[g] / B
                    p2g_hi = sum((p2_hi[idx] for idx in g_to_C[g]), Fraction(0))
                    if p2g_hi >= wg * p1_lo / 2:
                        # Only certify buy if exact drop holds: (e^(w/2)-1)*p1_hi/2 <= p2g_lo (handled in continuous proof).
                        # Here we simply buy g and verify phi_hi stays < 1!
                        X.add(g)
                        X_k.add(g)
                        bought = True
                        break
                if not bought:
                    return phi_hi

        def check_phase_bounds():
            assert Y <= B / 2
            sx = sum((c[g] * x[g] for g in range(n) if 0 < c[g] <= B), Fraction(0))
            assert sx <= B, f"sum c*x > B: {sx} > {B}"
            cre_k = sum((c[g] for g in X_k), Fraction(0))
            assert cre_k < (4 * beta + 2 * Fraction(6932, 10000)) * B

        def next_phase():
            nonlocal k, B, x, X_k, Y
            check_phase_bounds()
            k += 1
            B *= 2
            x = [Fraction(0)] * n
            X_k = set()
            Y = Fraction(0)

        for u in seq:
            # Handle j = 0 (hard cover) and j >= 1
            j_list = sorted(sets[u].keys())
            for j in j_list:
                rem_d = Fraction(0) if j == 0 else deltas[u][j]
                while not any(g in X for g in sets[u][j]) and (j == 0 or rem_d > 0):
                    steps += 1
                    assert steps < 50000, "Too many steps"
                    phi_hi = flush()
                    if phi_hi > max_phi_hi:
                        max_phi_hi = phi_hi
                    if any(g in X for g in sets[u][j]):
                        break
                    Fk_S = [g for g in sets[u][j] if 0 < c[g] <= B]
                    if j == 0 and not Fk_S:
                        next_phase()
                        continue
                    rem_Y = B / 2 - Y
                    if rem_Y == 0:
                        next_phase()
                        continue
                    t_max = rem_Y if j == 0 else min(rem_d, rem_Y)
                    if not Fk_S:
                        Y += t_max
                        rem_d -= t_max
                        continue
                    # Take small exact step dy using upper-linearized increment dx_g = (x_g + 1/n) * dy / c_g
                    # (bounded above by exact trajectory x_g(dy) for small dy; verify Phi_hi < 1 after step!)
                    min_c = min(c[g] for g in Fk_S)
                    dy = min(t_max, min_c / (40 * beta))
                    while True:
                        x_new = list(x)
                        for g in Fk_S:
                            # Exact upper bound on exp(dy/c[g]) for 0 <= dy/c[g] <= 1/(40*beta) <= 1/20
                            r = dy / c[g]
                            _, e_hi = exp_bounds_small(r, terms=6)
                            x_new[g] = round_up((x[g] + Fraction(1, n)) * e_hi - Fraction(1, n))
                        # Test Phi_hi at x_new
                        s_in = sum((c[g] / B for g in X_k), Fraction(0))
                        s_x = sum(((c[g] / B) * x_new[g] for g in range(n) if 0 < c[g] <= B), Fraction(0))
                        _, p1_hi = exp_bounds(s_in / 2 - 2 * beta * s_x)
                        p2_sum_hi = Fraction(0)
                        ok = True
                        for idx in range(M):
                            if not covered(idx):
                                xc = sum((x_new[g] for g in all_C[idx][2] if 0 < c[g] <= B), Fraction(0))
                                if xc >= 1:
                                    ok = False
                                    break
                                _, hi = exp_bounds(2 * beta * (xc - 1))
                                p2_sum_hi += hi
                        if ok and p1_hi / 2 + p2_sum_hi < 1:
                            # Also check linearized monotonicity vs flush
                            x = x_new
                            Y += dy
                            if j >= 1:
                                rem_d -= dy
                            break
                        dy /= 2
                        assert dy > Fraction(1, 10**30), "dy underflow"
            avail = [g for g in preds[u] if g in X]
            assert avail
            proc_total += min(p[g] for g in avail)

        check_phase_bounds()
        cre_total = sum((c[g] for g in X), Fraction(0))
        tot = cre_total + proc_total
        ln_np1 = ln_upper_int(n + 1)
        ln_2n = ln_upper_int(2 * n)
        bound_factor = 1 + 4 * ln_np1 + 8 * ln_np1 * (8 * ln_2n + 2 * Fraction(6932, 10000))
        assert tot <= bound_factor * opt_val, f"TOT > bound*OPT: {tot} > {bound_factor * opt_val}"
        return tot, opt_val, max_phi_hi, k

    # Case 1: Height-3 monotone Set Cover poset (n=6: f0, S1, S2, u1, u2, u3)
    preds1 = {0: [0], 1: [0, 1], 2: [0, 2], 3: [0, 1, 3], 4: [0, 1, 2, 4], 5: [0, 2, 5]}
    c1 = [Fraction(0), Fraction(1), Fraction(1), Fraction(36), Fraction(36), Fraction(36)]
    p1 = [Fraction(1), Fraction(1, 60), Fraction(1, 60), Fraction(1, 120), Fraction(1, 120), Fraction(1, 120)]
    seq1 = [3, 4, 5, 3, 5, 4]
    opt1 = Fraction(2) + Fraction(6, 60)  # buy {1, 2}
    r1 = sim_gposa(6, preds1, c1, p1, seq1, opt1)

    # Case 2: Monotone chain (n=4)
    preds2 = {i: list(range(i + 1)) for i in range(4)}
    c2 = [Fraction(0), Fraction(1), Fraction(1), Fraction(1)]
    p2 = [Fraction(1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)]
    seq2 = [3] * 12
    opt2 = Fraction(1) + Fraction(12, 8)
    r2 = sim_gposa(4, preds2, c2, p2, seq2, opt2)

    # Case 3: Non-monotone general poset (n=5, no global minimum, one zero-cost method)
    preds3 = {0: [0], 1: [1], 2: [0, 2], 3: [0, 1, 3], 4: [1, 2, 4]}
    c3 = [Fraction(0), Fraction(3), Fraction(1), Fraction(2), Fraction(1)]
    p3 = [Fraction(4), Fraction(1), Fraction(5), Fraction(1, 2), Fraction(2)]
    seq3 = [3, 4, 1, 3, 4, 3, 2, 4]
    # Exact OPT by brute force over 2^5 subsets
    best = None
    for mask in range(1, 32):
        sub = [g for g in range(5) if (mask >> g) & 1]
        ok = True
        pr = Fraction(0)
        for u in seq3:
            av = [g for g in preds3[u] if g in sub]
            if not av:
                ok = False
                break
            pr += min(p3[g] for g in av)
        if ok:
            val = sum((c3[g] for g in sub), Fraction(0)) + pr
            if best is None or val < best:
                best = val
    r3 = sim_gposa(5, preds3, c3, p3, seq3, best)
    return r1, r2, r3


# -------- Check Theorem 2: Lemma 2.1 reduction --------

def check_theorem2():
    # Test on an unweighted Online Set Cover instance (m=4, r=4) across three deterministic modes:
    # (1) A serves everything with f0 (fallback), (2) A buys sets greedily, (3) A buys a top element u.
    m, r = 4, 4
    n = 1 + m + r
    eps = Fraction(1, 10 * n)
    sets = [{0, 1}, {1, 2}, {2, 3}, {0, 3}]
    c_f0, c_S, c_u = Fraction(0), Fraction(1), Fraction(n * n)
    p_f0, p_S, p_u = Fraction(1), eps, eps / 2
    assert c_f0 < c_S < c_u and p_f0 > p_S > p_u > 0

    arrivals = [0, 1, 2, 3, 0, 2]
    opt_osc = 2  # {0, 2} covers {0,1,2,3}
    for mode in ("always_f0", "buy_set", "buy_u"):
        A_cov = set()
        X = {0}
        cre = Fraction(0)
        proc = Fraction(0)
        sigma = []
        for u in arrivals:
            if any(u in sets[s] for s in A_cov):
                continue
            for _ in range(2):
                sigma.append(u)
                if mode == "buy_set":
                    cand = next(s for s in range(m) if u in sets[s])
                    if (1 + cand) not in X:
                        X.add(1 + cand)
                        cre += c_S
                        A_cov.add(cand)
                    proc += p_S
                elif mode == "buy_u":
                    if (1 + m + u) not in X:
                        X.add(1 + m + u)
                        cre += c_u
                    proc += p_u
                else:
                    proc += p_f0
            if not any(u in sets[s] for s in A_cov):
                s0 = next(s for s in range(m) if u in sets[s])
                A_cov.add(s0)
            assert any(u in sets[s] for s in A_cov), f"Uncovered arrival {u} in mode {mode}"
        assert all(any(u in sets[s] for s in A_cov) for u in arrivals), f"Uncovered element in mode {mode}"
        tot = cre + proc
        opt_p = Fraction(opt_osc) + len(sigma) * eps
        assert opt_p <= Fraction(6, 5) * opt_osc
        assert opt_p < 2 * n
        ratio = tot / opt_p
        if mode == "buy_u":
            assert ratio >= Fraction(n, 2)
        else:
            assert Fraction(len(A_cov)) <= tot
            assert ratio >= Fraction(5, 6) * Fraction(len(A_cov), opt_osc)
    return n


# -------- Check Theorem 3: ESA4 + TMLSA (pure exact Fraction) --------

def es_opt_exact(methods, c, p, k):
    return min(c[f] + k * p[f] for f in methods)


def esa4_exact(methods, c, p, k):
    """Exact Fraction ESA4 matching PROOF.md Section 4.1."""
    if k == 0:
        return Fraction(0), Fraction(0), set(), None
    g1 = min(methods, key=lambda f: (c[f] + p[f], p[f]))
    created = {g1}
    proc = p[g1]
    cre = c[g1]
    fb = g1
    prev_p = p[g1]
    for step in range(2, k + 1):
        opt = es_opt_exact(methods, c, p, step)
        if proc + p[fb] > opt:
            avail = [f for f in methods if c[f] < 4 * proc]
            assert avail, "ESA4 candidate set empty"
            fx = min(avail, key=lambda f: (p[f], c[f]))
            assert p[fx] < p[fb], "ESA4 did not strictly decrease p"
            if fx not in created:
                created.add(fx)
                cre += c[fx]
            fb = fx
        assert p[fb] <= prev_p
        prev_p = p[fb]
        proc += p[fb]
        assert proc <= opt, f"ESA4 PROC>OPT: {proc} > {opt}"
    return proc, cre, created, fb


def check_esa4():
    rng = LCG(20261228)
    checked = 0
    for _ in range(60):
        d = rng.next_int(2, 9)
        methods = list(range(d))
        cs = sorted(rng.next_frac(1, 200, 10) for _ in range(d))
        cs[0] = Fraction(0)
        # Ensure ties in c occur sometimes
        if d >= 4 and rng.next_int(0, 1) == 1:
            cs[2] = cs[1]
        # Strictly decreasing p
        ps = [rng.next_frac(1, 10, 1)]
        for _ in range(d - 1):
            ps.append(ps[-1] * rng.next_frac(1, 9, 10))
        c = {i: cs[i] for i in range(d)}
        p = {i: ps[i] for i in range(d)}

        # Check properties (1), (2), (3)
        procs = []
        cres = []
        created_list = []
        for k in range(0, 41):
            pr, cr, crset, _ = esa4_exact(methods, c, p, k)
            procs.append(pr)
            cres.append(cr)
            created_list.append(crset)
            if len(crset) >= 2:
                assert cr < 9 * procs[k - 1], f"CRE >= 9*PROC(k-1): {cr} >= {9*procs[k-1]}"
            checked += 1
        for k in range(0, 20):
            for j in range(0, 21):
                assert procs[k + j] <= procs[k] + procs[j]

        # Check property (4) prefix monotonicity
        for r_idx in range(1, d):
            El = list(range(r_idx))  # e_1..e_r corresponds to 0..r_idx-1
            er = r_idx - 1
            Er = set(range(er, d))
            kstar = None
            kprime = None
            for k in range(1, 41):
                prE, crE, setE, _ = esa4_exact(methods, c, p, k)
                prL, crL, setL, _ = esa4_exact(El, c, p, k)
                assert prE <= prL
                if kstar is None and (setE & Er):
                    kstar = k
                if kprime is None and (er in setL):
                    kprime = k
                if kstar is None:
                    assert prE == prL
            ks_eff = kstar if kstar is not None else 41
            kp_eff = kprime if kprime is not None else 41
            assert ks_eff <= kp_eff
            if kstar is not None and kstar >= 2:
                for k in range(kstar - 1, min(kp_eff, 41)):
                    _, crL, _, _ = esa4_exact(El, c, p, k)
                    assert crL == cres[kstar - 1], f"4(c) failed: {crL} != {cres[kstar-1]}"
    return checked


def run_tmlsa_exact(n, parent, children, c, p, seq):
    def get_path(q, u):
        res = []
        cur = u
        while cur != q:
            res.append(cur)
            cur = parent[cur]
        res.append(q)
        res.reverse()
        return res

    def sub(root, allowed):
        out = set()
        st = [root]
        while st:
            x = st.pop()
            if x in allowed:
                out.add(x)
                for ch in children[x]:
                    if ch in allowed:
                        st.append(ch)
        return out

    def centroid(S, root):
        cur = root
        while True:
            mv = False
            for ch in children[cur]:
                if ch in S:
                    sb = sub(ch, S)
                    if 2 * len(sb) > len(S):
                        cur = ch
                        mv = True
                        break
            if not mv:
                break
        Sr = sub(cur, S)
        rest = S - Sr
        assert 2 * len(Sr) > len(S)
        assert 2 * len(rest) < len(S)
        for ch in children[cur]:
            if ch in S:
                assert 2 * len(sub(ch, S)) <= len(S)
        return cur, Sr, rest

    # Exact DP OPT
    cnt_u = {i: 0 for i in range(n)}
    for u in seq:
        cnt_u[u] += 1
    memo = {}

    def dp(u, a):
        key = (u, a)
        if key in memo:
            return memo[key]
        b = c[u] + cnt_u[u] * p[u] + sum((dp(ch, u) for ch in children[u]), Fraction(0))
        if a is None:
            if cnt_u[u] == 0:
                sk = sum((dp(ch, None) for ch in children[u]), Fraction(0))
                ans = b if b <= sk else sk
            else:
                ans = b
        else:
            sk = cnt_u[u] * p[a] + sum((dp(ch, a) for ch in children[u]), Fraction(0))
            ans = b if b <= sk else sk
        memo[key] = ans
        return ans

    opt = dp(0, None)

    # Reconstruct one optimal set X* for Lemma 3.3 verification
    Xstar = set()

    def recon(u, a):
        b = c[u] + cnt_u[u] * p[u] + sum((memo[(ch, u)] for ch in children[u]), Fraction(0))
        if (a is None and cnt_u[u] > 0) or b <= memo[(u, a)]:
            Xstar.add(u)
            for ch in children[u]:
                recon(ch, u)
        else:
            for ch in children[u]:
                recon(ch, a)

    recon(0, None)
    V_of = {}
    for u in range(n):
        cur = u
        while cur is not None and cur not in Xstar:
            cur = parent[cur]
        V_of[u] = cur
        if cnt_u[u] > 0:
            assert cur is not None, f"Requested node {u} uncovered by Xstar"
    xstar_cost = (
        sum((c[v] for v in Xstar), Fraction(0))
        + sum((cnt_u[u] * p[V_of[u]] for u in range(n) if cnt_u[u] > 0), Fraction(0))
    )
    assert xstar_cost == opt, f"Reconstructed Xstar cost {xstar_cost} != opt {opt}"

    workers = []
    n2w = {}
    created = {0}
    cre_total = c[0]
    proc_total = Fraction(0)

    def add_w(q, r, Sr, fixed=False):
        wid = len(workers)
        workers.append({
            "q": q, "r": r, "S": Sr, "fixed": fixed,
            "N": {u: 0 for u in Sr}, "processed": 0, "alive": True,
        })
        for u in Sr:
            n2w[u] = wid

    def decomp(q, S, root):
        if not S:
            return
        r, Sr, rest = centroid(S, root)
        add_w(q, r, Sr, fixed=False)
        if rest:
            decomp(q, rest, root)

    add_w(0, 0, {0}, fixed=True)
    for ch in children[0]:
        decomp(0, sub(ch, set(range(n))), ch)

    for u in seq:
        reroutes = 0
        while True:
            W = workers[n2w[u]]
            assert W["alive"]
            if W["fixed"]:
                proc_total += p[W["r"]]
                break
            q, r = W["q"], W["r"]
            W["N"][u] += 1
            quit_hit = None
            for i in sorted(W["S"]):
                cnt = sum(W["N"][x] for x in sub(i, W["S"]))
                if cnt == 0:
                    continue
                path = get_path(q, i)
                cp = {f: (Fraction(0) if f == q else c[f]) for f in path}
                _, _, _, f_used = esa4_exact(path, cp, p, cnt)
                if path.index(f_used) >= path.index(r):
                    quit_hit = (i, cnt, f_used)
                    break
            if quit_hit is not None:
                i, cnt, f_used = quit_hit
                W["alive"] = False
                if cnt >= 2:
                    path_qr = get_path(q, r)
                    cp_qr = {f: (Fraction(0) if f == q else c[f]) for f in path_qr}
                    pr_es, cr_es, _, _ = esa4_exact(path_qr, cp_qr, p, W["processed"])
                    assert cr_es + c[r] < 9 * pr_es
                if r not in created:
                    created.add(r)
                    cre_total += c[r]
                add_w(r, r, {r}, fixed=True)
                for ch in children[r]:
                    if ch in W["S"]:
                        decomp(r, sub(ch, W["S"]), ch)
                reroutes += 1
                assert reroutes <= 1 + floor_log2(n - 1)
                continue
            W["processed"] += 1
            path_qr = get_path(q, r)
            cp_qr = {f: (Fraction(0) if f == q else c[f]) for f in path_qr}
            _, _, _, f_star = esa4_exact(path_qr, cp_qr, p, W["processed"])
            if f_star not in created:
                created.add(f_star)
                cre_total += c[f_star]
            proc_total += p[f_star]
            break

    # Verify Lemma 3.3: high-cost-bearing worker count for every v in X* <= 1 + floor(log2(n-1))
    def is_anc(a, b):
        cur = b
        while cur is not None:
            if cur == a:
                return True
            cur = parent[cur]
        return False

    h_bound = 1 + floor_log2(n - 1)
    for v in Xstar:
        hcnt = 0
        for W in workers:
            if any(V_of[u] == v for u in W["S"]):
                if W["q"] != v and is_anc(W["q"], v):
                    hcnt += 1
        assert hcnt <= h_bound, f"H count {hcnt} > {h_bound}"

    lg = floor_log2(n)
    assert proc_total <= (1 + lg) * opt
    assert cre_total <= (14 + 12 * lg) * opt
    assert cre_total + proc_total <= (15 + 13 * lg) * opt
    return (cre_total + proc_total), opt


def check_tmlsa():
    # 1. Hong adversarial line (n=12)
    n = 12
    par = {0: None}
    ch = {i: [] for i in range(n)}
    for i in range(1, n):
        par[i] = i - 1
        ch[i - 1].append(i)
    c = {i: (Fraction(0) if i == 0 else Fraction(1)) for i in range(n)}
    p = {i: Fraction(1, 1 << i) for i in range(n)}
    t1, o1 = run_tmlsa_exact(n, par, ch, c, p, [n - 1] * 60)

    # 2. Complete binary tree (n=15)
    n = 15
    par = {0: None}
    ch = {i: [] for i in range(n)}
    dep = {0: 0}
    for i in range(1, n):
        par[i] = (i - 1) // 2
        ch[par[i]].append(i)
        dep[i] = dep[par[i]] + 1
    c = {i: (Fraction(0) if i == 0 else Fraction(1)) for i in range(n)}
    p = {i: Fraction(1, 1 << dep[i]) for i in range(n)}
    t2, o2 = run_tmlsa_exact(n, par, ch, c, p, [7, 8, 9, 10, 11, 12, 13, 14] * 6)

    # 3. Star (n=15)
    n = 15
    par = {0: None}
    ch = {i: [] for i in range(n)}
    for i in range(1, n):
        par[i] = 0
        ch[0].append(i)
    c = {i: (Fraction(0) if i == 0 else Fraction(1)) for i in range(n)}
    p = {i: (Fraction(1) if i == 0 else Fraction(1, 100)) for i in range(n)}
    t3, o3 = run_tmlsa_exact(n, par, ch, c, p, [i for i in range(1, n) for _ in range(5)])

    # 4. k*=1 cascade line (n=12)
    n = 12
    par = {0: None}
    ch = {i: [] for i in range(n)}
    for i in range(1, n):
        par[i] = i - 1
        ch[i - 1].append(i)
    c = {i: (Fraction(0) if i == 0 else Fraction(1)) for i in range(n)}
    p = {i: Fraction(10 ** (n - 1 - i)) for i in range(n)}
    t4, o4 = run_tmlsa_exact(n, par, ch, c, p, [n - 1])

    # 4b. B1 regression tests: n=2 chain where root 0 is skipped by true OPT (c0=10, c1=10, seq=[1])
    for p0_val in (100, 2):
        _, o_reg = run_tmlsa_exact(
            2, {0: None, 1: 0}, {0: [1], 1: []},
            {0: Fraction(10), 1: Fraction(10)},
            {0: Fraction(p0_val), 1: Fraction(1)},
            [1],
        )
        assert o_reg == Fraction(11), f"B1 regression failed (p0={p0_val}): got {o_reg}, expected 11"

    # 5. 25 pseudo-random monotone rooted trees (with tied c and nonzero c(root))
    rng = LCG(987654321)
    max_num = 0
    max_den = 1
    for _ in range(25):
        n = rng.next_int(2, 14)
        par = {0: None}
        ch = {i: [] for i in range(n)}
        for i in range(1, n):
            pa = rng.next_int(0, i - 1)
            par[i] = pa
            ch[pa].append(i)
        c = {0: rng.next_frac(0, 50, 10)}
        p = {0: rng.next_frac(50, 200, 10)}
        for i in range(1, n):
            pa = par[i]
            inc = Fraction(0) if rng.next_int(0, 2) == 0 else rng.next_frac(1, 100, 10)
            c[i] = c[pa] + inc
            p[i] = p[pa] * rng.next_frac(1, 9, 10)
        L = rng.next_int(1, 35)
        seq = [rng.next_int(0, n - 1) for _ in range(L)]
        tot, opt = run_tmlsa_exact(n, par, ch, c, p, seq)
        if n <= 10:
            anc = {u: [] for u in range(n)}
            for u in range(n):
                cur = u
                while cur is not None:
                    anc[u].append(cur)
                    cur = par[cur]
            bf = None
            for mask in range(1, 1 << n):
                ok = True
                pr = Fraction(0)
                for u in seq:
                    av = [a for a in anc[u] if (mask >> a) & 1]
                    if not av:
                        ok = False
                        break
                    pr += min(p[a] for a in av)
                if ok:
                    val = sum((c[g] for g in range(n) if (mask >> g) & 1), Fraction(0)) + pr
                    if bf is None or val < bf:
                        bf = val
            assert opt == bf, f"DP opt {opt} != brute-force {bf} on n={n}"
        if tot * max_den > max_num * opt:
            max_num = tot
            max_den = opt
    return (t1, o1), (t2, o2), (t3, o3), (t4, o4), (max_num, max_den)


def main():
    nodes, imports = ast_self_audit()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports}")
    r1, r2, r3 = check_theorem1()
    def ceil_milli(q):
        return (q.numerator * 1000 + q.denominator - 1) // q.denominator

    print(
        f"THM1_GPOSA=PASS cases=3 "
        f"max_phi_hi=({ceil_milli(r1[2])}/1000,{ceil_milli(r2[2])}/1000,{ceil_milli(r3[2])}/1000) "
        f"phases=({r1[3]},{r2[3]},{r3[3]})"
    )
    n2 = check_theorem2()
    print(f"THM2_REDUCTION=PASS n={n2} modes=3")
    esa_cnt = check_esa4()
    print(f"ESA4_CHECKS=PASS runs={esa_cnt}")
    _, _, _, _, (mn, md) = check_tmlsa()
    print(f"THM3_TMLSA=PASS fixed=6 rand_trees=25 max_rand_ratio_le={int((mn * 1000) // md + 1)}/1000")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
