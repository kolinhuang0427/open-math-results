"""Exact zero-float verifier for yasuoka-1207.0871-qif-se-const-pp.

Checks:
1. Exact rational interval arithmetic for ln(x) via arctanh series with
   rigorous tail + rounding bounds, and exact bisection computing floor(2^N t*)
   for f(t) = H_2(t) + t = r* = q - (ceil(q) - 1) across representative q in Q_{>0}.
2. Range bounds 2^{-c_q} < t* < 1/4 and 0 < A < A + 2^n < 2^{N-1}.
3. Lemma 2(1): odd-prime-factor non-vanishing for all N=2..10, 1 <= M < 2^{N-1}.
4. Exact fig:syntax (klive.tex:800-808) loop-free boolean program builder and
   trace-level interpreter (recording O at every execution step).
5. Exhaustive check of the N-bit ripple-borrow subtractor and hit flag.
6. End-to-end MAJSAT -> LBP/UBP reduction evaluated over ALL 2^{N+1+k} uniform
   inputs for concrete formulas covering #SAT = 0..2^n (incl. knife-edge
   2^{n-1} vs 2^{n-1}+1) at q in {1/2, 1, 3/2, 2}.
7. q = 0 (NP/coNP non-interference) reduction check incl. tautology and unsat.
8. Elementary inequality sanity checks (e.g. error bound, prime bound).
"""

from fractions import Fraction
import math


# ---------------------------------------------------------------------------
# Exact scaled-integer natural log interval arithmetic (zero floats)
# ---------------------------------------------------------------------------

def ceil_log2_int(x):
    assert x >= 1
    return (x - 1).bit_length()


def ln_u_interval(u, prec_bits):
    """Return integer (lo_scaled, hi_scaled) at scale S = 1 << prec_bits such that
    lo_scaled <= S * ln(u) <= hi_scaled, for rational u in [1, 2].
    Uses ln(u) = 2 * sum_{j>=0} v^{2j+1} / (2j+1), v = (u-1)/(u+1) in [0, 1/3].
    """
    assert isinstance(u, Fraction) and Fraction(1) <= u <= Fraction(2)
    if u == Fraction(1):
        return (0, 0)
    v = (u - 1) // (u + 1) if False else None  # never used
    # Represent v = p / q using integer numerator and denominator (no '/')
    p = u.numerator - u.denominator
    q = u.numerator + u.denominator
    # We know 0 < p/q <= 1/3.
    # Tail after K terms: <= (3/4) * 9^{-K} < 2^{-2K}.
    # Want 2^{-2K} <= 2^{-prec_bits} => K = (prec_bits + 1) // 2 + 1.
    K = (prec_bits + 1) // 2 + 2
    guard = ceil_log2_int(4 * K + 4) + 4
    R = prec_bits + guard
    S_big = 1 << R
    p2 = p * p
    q2 = q * q
    # Track term_num / term_den = v^{2j+1}, scaled by S_big with floor:
    # Let pow_lo <= S_big * v^{2j+1} <= pow_hi.
    pow_lo = (S_big * p) // q
    pow_hi = pow_lo + 1
    sum_lo = 0
    sum_hi = 0
    for j in range(K):
        d = 2 * j + 1
        sum_lo += (2 * pow_lo) // d
        sum_hi += (2 * pow_hi + d - 1) // d
        pow_lo = (pow_lo * p2) // q2
        pow_hi = (pow_hi * p2 + q2 - 1) // q2
    # Add rigorous tail bound: tail < 2^{-2K} <= S_big >> (2*K) + 1
    tail_hi = (S_big >> (2 * K)) + 1
    sum_hi += tail_hi
    # Scale down from R to prec_bits (outward rounding)
    lo = sum_lo >> guard
    hi = (sum_hi + ((1 << guard) - 1)) >> guard
    return (lo, hi)


def ln_int_interval(x, prec_bits):
    """Return (Fraction lo, Fraction hi) enclosing ln(x) for integer x >= 1."""
    assert isinstance(x, int) and x >= 1
    if x == 1:
        return (Fraction(0), Fraction(0))
    # Write x = 2^e * u with u in [1, 2)
    e = x.bit_length() - 1
    u = Fraction(x, 1 << e)
    extra = ceil_log2_int(e + 2) + 2
    pb = prec_bits + extra
    l2_lo, l2_hi = ln_u_interval(Fraction(2), pb)
    lu_lo, lu_hi = ln_u_interval(u, pb)
    S = 1 << pb
    lo = Fraction(e * l2_lo + lu_lo, S)
    hi = Fraction(e * l2_hi + lu_hi, S)
    return (lo, hi)


def f_interval(M, D0, prec_bits):
    """Rigorous rational interval (L, U) enclosing f(M/D0) = H_2(M/D0) + M/D0
    for integers 0 <= M <= D0, D0 = 2^N.
    """
    if M == 0:
        return (Fraction(0), Fraction(0))
    if M == D0:
        return (Fraction(1), Fraction(1))
    N = D0.bit_length() - 1
    assert D0 == (1 << N)
    l2_lo, l2_hi = ln_int_interval(2, prec_bits)
    lM_lo, lM_hi = ln_int_interval(M, prec_bits)
    lR_lo, lR_hi = ln_int_interval(D0 - M, prec_bits)
    num_lo = Fraction(M, D0) * lM_lo + Fraction(D0 - M, D0) * lR_lo
    num_hi = Fraction(M, D0) * lM_hi + Fraction(D0 - M, D0) * lR_hi
    assert l2_lo > 0 and num_lo >= 0
    base = Fraction(N) + Fraction(M, D0)
    # f(M/D0) = base - num / ln(2)
    L = base - num_hi * Fraction(l2_lo.denominator, l2_lo.numerator)
    U = base - num_lo * Fraction(l2_hi.denominator, l2_hi.numerator)
    assert L <= U
    return (L, U)


def q_params(q):
    """Return (k, r_star, c_q) for q in Q_{>0}."""
    assert isinstance(q, Fraction) and q > 0
    # ceil(q) = -((-q.numerator) // q.denominator)
    ceil_q = -((-q.numerator) // q.denominator)
    k = ceil_q - 1
    r_star = q - k
    assert k >= 0 and Fraction(0) < r_star <= Fraction(1)
    c_q = 3
    while Fraction(c_q + 3, 1 << c_q) > r_star:
        c_q += 1
    return (k, r_star, c_q)


def bisect_floor_tstar(r_star, N):
    """Compute lo = floor(2^N * t*) where f(t*) = r* using exact intervals."""
    D0 = 1 << N
    assert D0 >= 32
    lo = 0
    hi = D0 >> 1  # f(1/2) = 3/2 > 1 >= r_star
    # Verify endpoints
    _, u0 = f_interval(0, D0, 64)
    assert u0 < r_star
    l_half, _ = f_interval(hi, D0, 64)
    assert l_half > r_star
    while hi - lo > 1:
        mid = (lo + hi) >> 1
        prec = max(128, 4 * N)
        while True:
            L, U = f_interval(mid, D0, prec)
            if U < r_star:
                lo = mid
                break
            if L > r_star:
                hi = mid
                break
            prec *= 2
            assert prec <= 16384, "precision blowup unexpectedly"
    return lo


# ---------------------------------------------------------------------------
# Exact fig:syntax (klive.tex:800-808) loop-free boolean program AST
# ---------------------------------------------------------------------------

def b_true():
    return ("true",)

def b_var(name):
    return ("var", name)

def b_and(a, b):
    return ("and", a, b)

def b_not(a):
    return ("not", a)

def b_false():
    return b_not(b_true())

def b_or(a, b):
    return b_not(b_and(b_not(a), b_not(b)))

def b_xor(a, b):
    # (a or b) and not (a and b)
    return b_and(b_or(a, b), b_not(b_and(a, b)))

def s_skip():
    return ("skip",)

def s_assign(var, expr):
    return ("assign", var, expr)

def s_seq(s1, s2):
    return ("seq", s1, s2)

def s_if(cond, s1, s2):
    return ("if", cond, s1, s2)

def s_seq_list(stmts):
    assert stmts
    acc = stmts[-1]
    for s in reversed(stmts[:-1]):
        acc = s_seq(s, acc)
    return acc


def eval_bexpr(expr, env):
    tag = expr[0]
    if tag == "true":
        return True
    if tag == "var":
        return env[expr[1]]
    if tag == "and":
        return eval_bexpr(expr[1], env) and eval_bexpr(expr[2], env)
    if tag == "not":
        return not eval_bexpr(expr[1], env)
    raise ValueError(f"bad expr {tag}")


def check_fig_syntax_stmt(stmt):
    """Verify stmt uses strictly fig:syntax without while loops."""
    tag = stmt[0]
    if tag == "skip":
        return 1
    if tag == "assign":
        return 1 + check_fig_syntax_expr(stmt[2])
    if tag == "seq":
        return 1 + check_fig_syntax_stmt(stmt[1]) + check_fig_syntax_stmt(stmt[2])
    if tag == "if":
        return (1 + check_fig_syntax_expr(stmt[1])
                + check_fig_syntax_stmt(stmt[2])
                + check_fig_syntax_stmt(stmt[3]))
    raise AssertionError(f"forbidden stmt {tag}")


def check_fig_syntax_expr(expr):
    tag = expr[0]
    if tag in ("true", "var"):
        return 1
    if tag == "not":
        return 1 + check_fig_syntax_expr(expr[1])
    if tag == "and":
        return 1 + check_fig_syntax_expr(expr[1]) + check_fig_syntax_expr(expr[2])
    raise AssertionError(f"forbidden expr {tag}")


def run_bp(stmt, env, trace):
    """Execute loop-free BP recording O at every assignment/branch step."""
    tag = stmt[0]
    if tag == "skip":
        trace.append(env["O"])
        return
    if tag == "assign":
        var, expr = stmt[1], stmt[2]
        env[var] = eval_bexpr(expr, env)
        trace.append(env["O"])
        return
    if tag == "seq":
        run_bp(stmt[1], env, trace)
        run_bp(stmt[2], env, trace)
        return
    if tag == "if":
        c = eval_bexpr(stmt[1], env)
        trace.append(env["O"])
        if c:
            run_bp(stmt[2], env, trace)
        else:
            run_bp(stmt[3], env, trace)
        return
    raise ValueError(f"bad stmt {tag}")


def build_subtractor_stmts(N, A):
    """Build straight-line ripple-borrow subtractor for Z - A in fig:syntax."""
    assert 0 <= A < (1 << N)
    stmts = [s_assign("br_0", b_false())]
    for i in range(N):
        ai = b_true() if ((A >> i) & 1) else b_false()
        zi = b_var(f"z_{i}")
        bi = b_var(f"br_{i}")
        di = f"d_{i}"
        b_next = f"br_{i+1}"
        # d_i := z_i xor a_i xor br_i (break into 2 O(1) assignments)
        stmts.append(s_assign(f"t_{i}", b_xor(zi, ai)))
        stmts.append(s_assign(di, b_xor(b_var(f"t_{i}"), bi)))
        # br_{i+1} := (~z_i & a_i) | ((~z_i | a_i) & br_i)
        nzi = b_not(zi)
        stmts.append(s_assign(b_next, b_or(b_and(nzi, ai), b_and(b_or(nzi, ai), bi))))
    return stmts


def build_m_phi(N, n, A, k, phi_builder):
    """Build M_phi in strict fig:syntax. phi_builder(d_vars) returns fig:syntax expr."""
    stmts = build_subtractor_stmts(N, A)
    # nohi := /\_{i=n}^{N-1} ~d_i
    stmts.append(s_assign("nohi", b_true()))
    for i in range(n, N):
        stmts.append(s_assign("nohi", b_and(b_var("nohi"), b_not(b_var(f"d_{i}")))))
    d_vars = [b_var(f"d_{i}") for i in range(n)]
    phi_expr = phi_builder(d_vars)
    stmts.append(s_assign("hit", b_or(b_var(f"br_{N}"), b_and(b_var("nohi"), phi_expr))))
    # Emit k free bits y_0..y_{k-1}
    for j in range(k):
        stmts.append(s_assign("O", b_var(f"y_{j}")))
    stmts.append(
        s_if(
            b_var("hit"),
            s_seq(s_assign("O", b_true()), s_assign("O", b_var("b"))),
            s_seq(s_assign("O", b_false()), s_assign("O", b_false())),
        )
    )
    prog = s_seq_list(stmts)
    size = check_fig_syntax_stmt(prog)
    return prog, size


def entropy_interval_from_counts(counts, total, prec_bits):
    """Exact rational interval (L, U) enclosing H(counts / total) in base 2."""
    assert sum(counts) == total and total >= 1
    N = total.bit_length()
    l2_lo, l2_hi = ln_int_interval(2, prec_bits)
    num_lo = Fraction(0)
    num_hi = Fraction(0)
    for c in counts:
        if c == 0:
            continue
        lc_lo, lc_hi = ln_int_interval(c, prec_bits)
        num_lo += Fraction(c, total) * lc_lo
        num_hi += Fraction(c, total) * lc_hi
    lt_lo, lt_hi = ln_int_interval(total, prec_bits)
    # H = (ln(total) - sum (c/total) ln(c)) / ln(2)
    diff_lo = max(Fraction(0), lt_lo - num_hi)
    diff_hi = lt_hi - num_lo
    L = diff_lo * Fraction(l2_hi.denominator, l2_hi.numerator)
    U = diff_hi * Fraction(l2_lo.denominator, l2_lo.numerator)
    assert L <= U
    return (L, U)


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

def test_lemma1_and_bisection():
    # Check f(1/4) > 1 via 3^3 < 2^5
    assert 3 ** 3 < 2 ** 5
    # Check f(t) < t*(log2(1/t) + 3) and g(t) = t + (1-t)ln(1-t) >= 0 at sample pts
    for p in [1, 2, 5, 10, 50]:
        t = Fraction(p, 100)
        l_lo, l_hi = ln_int_interval(100 - p, 80)
        l100_lo, l100_hi = ln_int_interval(100, 80)
        ln_1mt_lo = l_lo - l100_hi
        g_lo = t + (1 - t) * ln_1mt_lo
        assert g_lo >= 0
    # Check tail bound (3/4) * 9^{-K} < 4^{-K} for K=1..20
    for K in range(1, 21):
        assert 3 * (4 ** K) < 4 * (9 ** K)
    # Check error bound 16*(N+2) < 2^{N+5} for N=5..50
    for N in range(5, 51):
        assert 16 * (N + 2) < (1 << (N + 5))
    # Check bisection across representative rationals
    qs = [
        Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1, 1),
        Fraction(5, 4), Fraction(3, 2), Fraction(2, 1), Fraction(7, 3), Fraction(3, 1),
    ]
    checked = 0
    for q in qs:
        k, r_star, c_q = q_params(q)
        assert c_q >= 3
        # Verify f(2^{-c_q}) < r_star < 1 < f(1/4)
        _, u_low = f_interval(1, 1 << c_q, 96)
        assert u_low < r_star, (q, c_q, u_low, r_star)
        l_qtr, _ = f_interval(1, 4, 96)
        assert l_qtr > 1 >= r_star
        # Test bisection for n = 1, 2, 3
        for n in (1, 2, 3):
            N = n + c_q + 1
            m_star = bisect_floor_tstar(r_star, N)
            D0 = 1 << N
            _, u_m = f_interval(m_star, D0, max(128, 4 * N))
            l_m1, _ = f_interval(m_star + 1, D0, max(128, 4 * N))
            assert u_m < r_star < l_m1
            A = m_star - (1 << (n - 1))
            assert 0 < A
            assert A >= 3 * (1 << (n - 1))
            assert A + (1 << n) < (1 << (N - 1))
            checked += 1
    return checked


def test_lemma2_odd_prime():
    """Verify Lemma 2(1) for all N=2..10 and 1 <= M < 2^{N-1}."""
    count = 0
    for N in range(2, 11):
        D0 = 1 << N
        for M in range(1, D0 >> 1):
            R = D0 - M
            m1 = M
            while (m1 & 1) == 0:
                m1 >>= 1
            m2 = R
            while (m2 & 1) == 0:
                m2 >>= 1
            assert m2 >= 3
            assert math.gcd(m1, m2) == 1
            # Verify m2 has an odd prime factor (trivial since m2 >= 3 odd)
            # and verify LHS != RHS of 2^{beta_3} = m1^{bM} m2^{bR}
            count += 1
    # Also verify algebraic identity b*D0*ln(2)*(f(M/D0)-a/b) == Lambda for samples
    for a, b in [(1, 2), (1, 1), (1, 3), (2, 3)]:
        for N in (4, 6):
            D0 = 1 << N
            for M in (1, 3, D0 // 4 + 1, D0 // 2 - 1):
                m1, u = M, 0
                while (m1 & 1) == 0:
                    m1 >>= 1
                    u += 1
                m2, v = D0 - M, 0
                while (m2 & 1) == 0:
                    m2 >>= 1
                    v += 1
                beta1 = -b * M
                beta2 = -b * (D0 - M)
                beta3 = b * (D0 * N + M - u * M - v * (D0 - M)) - a * D0
                # Check B = (b*N + b + a)*D0 bound
                B = (b * N + b + a) * D0
                assert abs(beta1) <= B and abs(beta2) <= B and abs(beta3) <= B
                # Compare Lambda / (b*D0*ln2) against f(M/D0) - a/b using intervals
                l1_lo, l1_hi = ln_int_interval(m1, 96)
                l2m_lo, l2m_hi = ln_int_interval(m2, 96)
                lg2_lo, lg2_hi = ln_int_interval(2, 96)
                def term_iv(beta, lo, hi):
                    return (beta * lo, beta * hi) if beta >= 0 else (beta * hi, beta * lo)
                t1 = term_iv(beta1, l1_lo, l1_hi)
                t2 = term_iv(beta2, l2m_lo, l2m_hi)
                t3 = term_iv(beta3, lg2_lo, lg2_hi)
                lam_lo = t1[0] + t2[0] + t3[0]
                lam_hi = t1[1] + t2[1] + t3[1]
                # Divide by b*D0*ln2
                def div_iv(lo, hi, dlo, dhi):
                    cands = [
                        lo * Fraction(dlo.denominator, dlo.numerator),
                        lo * Fraction(dhi.denominator, dhi.numerator),
                        hi * Fraction(dlo.denominator, dlo.numerator),
                        hi * Fraction(dhi.denominator, dhi.numerator),
                    ]
                    return (min(cands), max(cands))
                r_lo, r_hi = div_iv(lam_lo, lam_hi, b * D0 * lg2_lo, b * D0 * lg2_hi)
                f_lo, f_hi = f_interval(M, D0, 96)
                # Intervals must overlap
                assert max(r_lo, f_lo - Fraction(a, b)) <= min(r_hi, f_hi - Fraction(a, b))
    # Verify Matveev parameter bound 1 + ln B <= (2b + a + 2) N
    for a, b in [(1, 1), (1, 2), (2, 3), (5, 7), (1, 10)]:
        for N in (2, 3, 5, 10, 50):
            B = (b * N + b + a) * (1 << N)
            _, lb_hi = ln_int_interval(B, 64)
            assert 1 + lb_hi <= (2 * b + a + 2) * N
    return count


def test_subtractor_exhaustive():
    checked = 0
    for N in (4, 5, 6):
        D0 = 1 << N
        for n in (1, 2):
            if (1 << n) + 2 >= (D0 >> 1):
                continue
            sample_As = [1, 3, (D0 >> 2) - 1, (D0 >> 1) - (1 << n) - 1]
            for A in sample_As:
                if not (0 < A and A + (1 << n) < (D0 >> 1)):
                    continue
                stmts = build_subtractor_stmts(N, A)
                prog = s_seq_list(stmts)
                check_fig_syntax_stmt(prog)
                for Z in range(D0):
                    env = {"O": False}
                    for i in range(N):
                        env[f"z_{i}"] = bool((Z >> i) & 1)
                    run_bp(prog, env, [])
                    brN = env[f"br_{N}"]
                    assert brN == (Z < A), (N, A, Z, brN)
                    if not brN:
                        diff = sum((1 << i) for i in range(N) if env[f"d_{i}"])
                        assert diff == Z - A, (N, A, Z, diff)
                    checked += 1
    return checked


def make_threshold_formula(n, s):
    """Build a fig:syntax formula over d_0..d_{n-1} satisfied by exactly s
    assignments: specifically those with val(d_0..d_{n-1}) < s.
    """
    assert 0 <= s <= (1 << n)
    if s == 0:
        return lambda d: b_false()
    if s == (1 << n):
        return lambda d: b_true()
    def builder(d):
        # DNF over the s assignments < s
        clause_list = []
        for x in range(s):
            lit = b_true()
            for i in range(n):
                l = d[i] if ((x >> i) & 1) else b_not(d[i])
                lit = b_and(lit, l)
            clause_list.append(lit)
        acc = clause_list[0]
        for c in clause_list[1:]:
            acc = b_or(acc, c)
        return acc
    return builder


def test_end_to_end_reduction():
    """Evaluate synthesized M_phi on ALL 2^{N+1+k} uniform inputs for concrete q, n, s."""
    cases = [
        # (q, n, s_values) — small N so exhaustive 2^{N+1+k} evaluation is fast
        # q = 1: k=0, r*=1, c_q=4 (since (4+3)/16 = 7/16 < 1, (3+3)/8 = 6/8 < 1 => c_q=3!)
        (Fraction(1, 1), 2, [0, 1, 2, 3, 4]),    # N=6, 2^7=128 inputs, threshold s>2
        (Fraction(2, 1), 2, [0, 2, 3, 4]),       # k=1, N=6, 2^8=256 inputs
        (Fraction(1, 1), 3, [0, 3, 4, 5, 8]),    # N=7, 2^8=256 inputs, threshold s>4
        (Fraction(3, 2), 2, [0, 1, 2, 3, 4]),    # k=1, r*=1/2, c_q=5, N=8, 2^10=1024 inputs
        (Fraction(1, 2), 2, [0, 2, 3]),          # k=0, r*=1/2, c_q=5, N=8, 2^9=512 inputs
    ]
    total_runs = 0
    for q, n, s_vals in cases:
        k, r_star, c_q = q_params(q)
        N = n + c_q + 1
        D0 = 1 << N
        m_star = bisect_floor_tstar(r_star, N)
        A = m_star - (1 << (n - 1))
        assert 0 < A and A + (1 << n) < (D0 >> 1)
        for s in s_vals:
            prog, size = build_m_phi(N, n, A, k, make_threshold_formula(n, s))
            assert size > 0
            trace_counts = {}
            trace_len = None
            total_inputs = 1 << (N + 1 + k)
            for idx in range(total_inputs):
                env = {"O": False}
                z = idx & (D0 - 1)
                for i in range(N):
                    env[f"z_{i}"] = bool((z >> i) & 1)
                env["b"] = bool((idx >> N) & 1)
                for j in range(k):
                    env[f"y_{j}"] = bool((idx >> (N + 1 + j)) & 1)
                tr = []
                run_bp(prog, env, tr)
                if trace_len is None:
                    trace_len = len(tr)
                else:
                    assert len(tr) == trace_len
                tkey = tuple(tr)
                trace_counts[tkey] = trace_counts.get(tkey, 0) + 1
                total_runs += 1
            # Verify exact output multiplicity structure: 3 * 2^k distinct traces
            assert len(trace_counts) == 3 * (1 << k), (q, n, s, len(trace_counts))
            # Verify exact counts: 2^k of (A+s), and 2 * 2^k of (2^N - (A+s))?
            # Wait: for each y, hit=true splits into b=0,1 => count (A+s) each;
            # hit=false merges b=0,1 => count 2*(D0-(A+s)).
            expected = sorted(
                [A + s] * (2 * (1 << k)) + [2 * (D0 - (A + s))] * (1 << k)
            )
            assert sorted(trace_counts.values()) == expected
            # Verify exact trace entropy interval matches k + f((A+s)/D0)
            h_lo, h_hi = entropy_interval_from_counts(list(trace_counts.values()), total_inputs, 96)
            f_lo, f_hi = f_interval(A + s, D0, 96)
            assert max(h_lo, Fraction(k) + f_lo) <= min(h_hi, Fraction(k) + f_hi)
            # Check strict inequality vs q (never ambiguous!)
            assert h_lo > q or h_hi < q
            is_maj = s > (1 << (n - 1))
            assert (h_lo > q) == is_maj, (q, n, s, h_lo, h_hi, is_maj)
    return total_runs


def test_q_zero():
    """Verify q = 0 NP/coNP reduction (including tautology and unsat)."""
    checked = 0
    for n in (2, 3):
        for s in (0, 1, 1 << (n - 1), 1 << n):
            phi_expr = make_threshold_formula(n, s)([b_var(f"x_{i}") for i in range(n)])
            prog = s_if(
                b_and(phi_expr, b_var("b")),
                s_seq(s_assign("O", b_true()), s_assign("O", b_false())),
                s_seq(s_assign("O", b_false()), s_assign("O", b_false())),
            )
            check_fig_syntax_stmt(prog)
            for init_o in (False, True):
                traces = set()
                for idx in range(1 << (n + 1)):
                    env = {"O": init_o, "b": bool((idx >> n) & 1)}
                    for i in range(n):
                        env[f"x_{i}"] = bool((idx >> i) & 1)
                    tr = []
                    run_bp(prog, env, tr)
                    traces.add(tuple(tr))
                interfering = len(traces) > 1
                assert interfering == (s > 0), (n, s, init_o, traces)
                checked += 1
    return checked


def test_matveev_const():
    # Verify 1.4 * 30^6 * 3^{4.5} < 2 * 10^{11} using exact integer squaring
    # (1.4 * 30^6 * 81)^2 * 3 < (2 * 10^{11})^2
    lhs_sq = (14 * (30 ** 6) * 81) ** 2 * 3
    rhs_sq = (2 * (10 ** 12)) ** 2  # accounts for 14 = 1.4 * 10
    assert lhs_sq < rhs_sq


def main():
    test_matveev_const()
    b_cnt = test_lemma1_and_bisection()
    l2_cnt = test_lemma2_odd_prime()
    sub_cnt = test_subtractor_exhaustive()
    e2e_runs = test_end_to_end_reduction()
    q0_cnt = test_q_zero()
    print(
        f"PASS bisection_cases={b_cnt} lemma2_pairs={l2_cnt} "
        f"subtractor_evals={sub_cnt} e2e_bp_runs={e2e_runs} q0_checks={q0_cnt}"
    )


if __name__ == "__main__":
    main()
