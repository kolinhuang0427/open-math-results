"""
Exact Fraction verification suite for Hitchcock (2003) Open Questions 1 & 2
(arXiv:cs/0208043 / IPL 2003 Section 4 ll. 279-290):
  - Suite 1 (Theorem 1 / Question 1, t > r >= 0): Dyadic-binned t-gale d* on finite binary trees
    verifying exact t-gale equality, root bound < 2*d_tilde('') / (1 - 2^(r-t)),
    multiplicative domination d*(w) + tail >= d_tilde(w) everywhere,
    and strict monotone stage approximation h*(w, m) <= h*(w, m+1) < d*(w).
  - Suite 2 (Theorem 2 / Question 2, t = r > 0): Minimal-prefix dynamic additive measure mu_k
    and r-gale g* under adversarial multi-stage ancestor-emergence enumerations:
    deep descendants trigger at early stages and ancestors emerge at later stages, verifying
    bottom-up tilde_M_t <= M_final, exact additivity mu_{k,t}(v) = mu_{k,t}(v0)+mu_{k,t}(v1),
    exact Invariant I after every single update s in M_t, root bound 1 < g*('') <= 7/4,
    exact r-gale equality, and g*(u) >= 2^k on triggered minimal prefixes.
  - Suite 3 (Theorem 2 boundaries): r = 0, r = 1 prefix-free martingale, and r > 1 uniform gale.
  - Suite 4 (AST exactness): verifies zero floats, zero float() calls, zero true-divisions, zero random.
"""

import ast
from fractions import Fraction


def frac_div(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def all_strings(max_len):
    res = [""]
    frontier = [""]
    for _ in range(max_len):
        nxt = []
        for s in frontier:
            nxt.append(s + "0")
            nxt.append(s + "1")
        res.extend(nxt)
        frontier = nxt
    return res


def check_exact_gale(g, pow2_s, max_len):
    for s in all_strings(max_len - 1):
        assert g[s] * pow2_s == g[s + "0"] + g[s + "1"], f"Gale equality failed at {s}"


def check_supergale(d, pow2_s, max_len):
    for s in all_strings(max_len - 1):
        assert d[s] * pow2_s >= d[s + "0"] + d[s + "1"], f"Supergale failed at {s}"


def build_hitchcock_dn(a_n, n, inv_t, step_up, max_len):
    g = {}
    for w in all_strings(max_len):
        lw = len(w)
        if lw <= n:
            cnt = sum(1 for v in a_n if v.startswith(w))
            g[w] = cnt * (inv_t ** (n - lw))
        else:
            pref = w[:n]
            base = 1 if pref in a_n else 0
            g[w] = base * (step_up ** (lw - n))
    return g


def ceil_frac(q):
    """Exact integer ceiling of Fraction q without floats or true-division."""
    num, den = q.numerator, q.denominator
    return -((-num) // den)


def floor_frac(q):
    """Exact integer floor of Fraction q without floats or true-division."""
    return q.numerator // q.denominator


def verify_lemma1_exponentials():
    """Verify Lemma 1 q_m(x) on negative, zero, and fractional exponents with adversarial f_x."""
    test_exps = [
        ("x=-10", Fraction(-10, 1), Fraction(1, 1024), 1, 16),
        ("x=-2", Fraction(-2, 1), Fraction(1, 16), 2, 8),
        ("x=-1/2", Fraction(-1, 2), Fraction(1, 2), 2, 8),
        ("x=0", Fraction(0, 1), Fraction(1, 1), 1, 8),
        ("x=1/2", Fraction(1, 2), Fraction(2, 1), 2, 8),
        ("x=3/2", Fraction(3, 2), Fraction(8, 1), 2, 8),
    ]
    for label, x, target_pow, exp_pow, m_max in test_exps:
        for bias0 in [Fraction(-1, 1), Fraction(1, 1)]:
            def f_x(k, x=x, bias0=bias0):
                if k == 0:
                    return x + bias0
                return x - Fraction(1, 1 << k)

            s0 = max(0, ceil_frac(Fraction(2, 1) - f_x(0)))
            k0 = max(1, ceil_frac(Fraction(5, 1) - f_x(0)))
            vals = []
            for m in range(0, m_max + 1):
                best = Fraction(1, 1 << s0)
                for k in range(k0, m + 1):
                    uk = floor_frac((1 << k) * (f_x(k) - Fraction(2, 1 << k)))
                    uk_frac = Fraction(uk, 1 << k)
                    assert x - Fraction(4, 1 << k) < uk_frac <= x - Fraction(1, 1 << k)
                    rhs_exp = (k << k) + uk
                    assert rhs_exp > 0
                    rhs = 1 << rhs_exp
                    exp2k = 1 << k
                    lo, hi = 1, 1 << max(2, k + ceil_frac(x) + 2)
                    while lo < hi:
                        mid = (lo + hi + 1) // 2
                        if pow(mid, exp2k) < rhs:
                            lo = mid
                        else:
                            hi = mid - 1
                    pk = lo
                    assert pk >= 1 and pow(pk, exp2k) < rhs <= pow(pk + 1, exp2k)
                    cand = Fraction(pk, 1 << k)
                    if cand > best:
                        best = cand
                assert 0 < best
                assert (best ** exp_pow) < target_pow
                if vals:
                    assert best >= vals[-1]
                vals.append(best)
            assert vals[0] == Fraction(1, 1 << s0)
            assert (vals[-1] ** exp_pow) < target_pow
    print("  [Lemma 1] q_m(x) on x in {-10, -2, -1/2, 0, 1/2, 3/2} monotone & < 2^x: PASS")


def suite1_question1():
    print("Suite 1: Lemma 1 & Theorem 1 (t > r >= 0) dyadic-binned multiplicatively optimal t-gale")
    verify_lemma1_exponentials()
    max_len = 6
    strs = all_strings(max_len)
    cases = [
        ("r=0, 2^t=3/2", Fraction(1, 1), Fraction(3, 2)),
        ("2^r=4/3, 2^t=3/2", Fraction(4, 3), Fraction(3, 2)),
        ("2^r=3/2, 2^t=5/2 (t>1)", Fraction(3, 2), Fraction(5, 2)),
    ]
    for label, pow2_r, pow2_t in cases:
        inv_t = Fraction(pow2_t.denominator, pow2_t.numerator)
        step_up_r = Fraction(pow2_r.numerator, 2 * pow2_r.denominator)
        step_up_t = Fraction(pow2_t.numerator, 2 * pow2_t.denominator)

        d_raw = {}
        for w in strs:
            lw = len(w)
            spike = (pow2_r ** lw) if set(w) <= {"0"} else Fraction(0, 1)
            cantor = (
                (pow2_r ** lw) * Fraction(1, 1 << ((lw + 1) // 2))
                if all(w[i] == w[i + 1] for i in range(0, lw - 1, 2))
                else Fraction(0, 1)
            )
            d_raw[w] = Fraction(1, 2) * spike + Fraction(1, 2) * cantor
        check_supergale(d_raw, pow2_r, max_len)

        d_tilde = {w: d_raw[w] + (step_up_r ** len(w)) for w in strs}
        check_supergale(d_tilde, pow2_r, max_len)

        min_dt = min(d_tilde.values())
        max_dt = max(d_tilde.values())
        k_min = -30
        while Fraction(1, 1 << (-k_min)) >= min_dt * Fraction(1, 4):
            k_min -= 5
        k_max = 10
        while Fraction(1 << k_max, 1) < max_dt:
            k_max += 2

        d_star = {w: Fraction(0, 1) for w in strs}
        for n in range(max_len + 1):
            layer_n = [w for w in strs if len(w) == n]
            for k in range(k_min, k_max + 1):
                thresh = Fraction(1 << k, 1) if k >= 0 else Fraction(1, 1 << (-k))
                a_nk = {w for w in layer_n if d_tilde[w] > thresh}
                if not a_nk:
                    continue
                dnk = build_hitchcock_dn(a_nk, n, inv_t, step_up_t, max_len)
                for w in strs:
                    d_star[w] += thresh * dnk[w]

        check_exact_gale(d_star, pow2_t, max_len)

        r_over_t = Fraction(pow2_r.numerator * pow2_t.denominator, pow2_r.denominator * pow2_t.numerator)
        infinite_bound = 2 * d_tilde[""] * Fraction(r_over_t.denominator, r_over_t.denominator - r_over_t.numerator)
        assert d_star[""] < infinite_bound

        min_ratio = min(frac_div(d_star[w], d_tilde[w]) for w in strs)
        tail_val = Fraction(1, 1 << (-k_min))
        for v in strs:
            assert d_star[v] + tail_val >= d_tilde[v]
        assert min_ratio >= Fraction(3, 4)

        prev_h = None
        for m in range(1, max_len + 1):
            a_m = inv_t * Fraction((1 << m) - 1, 1 << m)
            b_m = step_up_t * Fraction((1 << m) - 1, 1 << m)
            dt_m = {w: d_tilde[w] * Fraction((1 << (m + 1)) - 1, 1 << (m + 1)) for w in strs}
            h_m = {w: Fraction(0, 1) for w in strs}
            for n in range(min(m, max_len) + 1):
                layer_n = [w for w in strs if len(w) == n]
                for k in range(-m, m + 1):
                    thresh = Fraction(1 << k, 1) if k >= 0 else Fraction(1, 1 << (-k))
                    a_nkm = {w for w in layer_n if dt_m[w] > thresh}
                    if not a_nkm:
                        continue
                    dnkm = build_hitchcock_dn(a_nkm, n, a_m, b_m, max_len)
                    for w in strs:
                        h_m[w] += thresh * dnkm[w]
            if prev_h is not None:
                assert all(h_m[w] >= prev_h[w] for w in strs)
            assert all(h_m[w] < d_star[w] for w in strs)
            prev_h = h_m

        print(f"  [{label}] d*('')={d_star['']} < bound={infinite_bound}, min_ratio={min_ratio}, staged h* < d*: PASS")


def suite2_question2():
    print("Suite 2: Theorem 2 (t = r > 0) dynamic minimal-prefix additive measure & ancestor-emergence")
    max_len = 10
    strs = all_strings(max_len)

    for label, pow2_r in [("2^r=5/4", Fraction(5, 4)), ("2^r=3/2", Fraction(3, 2))]:
        inv_r = Fraction(pow2_r.denominator, pow2_r.numerator)
        step_up_r = Fraction(pow2_r.numerator, 2 * pow2_r.denominator)

        # Target normalized r-supergale M_final with M_final('') = 7/8 < 1
        M_final = {}
        for w in strs:
            lw = len(w)
            s1 = Fraction(5, 8) * (Fraction(1, 1) if set(w) <= {"0"} else Fraction(0, 1))
            s2 = Fraction(1, 8) * (
                Fraction(1, 1 << ((lw + 1) // 2))
                if all(w[i] == w[i + 1] for i in range(0, lw - 1, 2))
                else Fraction(0, 1)
            )
            s3 = Fraction(1, 8) * Fraction(1, 1 << lw)
            M_final[w] = s1 + s2 + s3
        assert M_final[""] == Fraction(7, 8) < 1
        for s in all_strings(max_len - 1):
            assert M_final[s] >= M_final[s + "0"] + M_final[s + "1"]

        # Adversarial 5-stage enumeration forcing deep descendants to trigger first,
        # and ancestors (like "0"*9, "0"*6, ...) to emerge at later stages!
        stages = []
        # Stage 1: only leaves of length 10 appear
        stages.append({w: (pow2_r ** len(w)) * M_final[w] * Fraction(7, 8) if len(w) == max_len else Fraction(0, 1) for w in strs})
        # Stage 2: lengths 9..10 appear (deep ancestor emergence on "0"*9)
        stages.append({w: (pow2_r ** len(w)) * M_final[w] * Fraction(8, 9) if len(w) >= 9 else Fraction(0, 1) for w in strs})
        # Stage 3: lengths 6..10 appear (shallower ancestor emergence + non-supergale raw approximations)
        stages.append({w: (pow2_r ** len(w)) * M_final[w] * Fraction(9, 10) if len(w) >= 6 else Fraction(0, 1) for w in strs})
        # Stage 4: lengths 3..10 appear
        stages.append({w: (pow2_r ** len(w)) * M_final[w] * Fraction(19, 20) if len(w) >= 3 else Fraction(0, 1) for w in strs})
        # Stage 5: all lengths appear
        stages.append({w: (pow2_r ** len(w)) * M_final[w] * Fraction(99, 100) for w in strs})

        for t in range(1, len(stages)):
            for w in strs:
                if stages[t][w] < stages[t - 1][w]:
                    stages[t][w] = stages[t - 1][w]

        g_sum = {w: (step_up_r ** len(w)) for w in strs}
        ancestor_emergence_seen = False

        for k in [1, 2]:
            c_thresh = Fraction(1 << (2 * k), 1)
            c_target = Fraction(1 << k, 1)
            gamma = Fraction(1, 1 << k)

            mu = {w: Fraction(0, 1) for w in strs}
            prev_E = set()
            prev_M = set()
            prev_tilde_M = {w: Fraction(0, 1) for w in strs}
            prev_mu = {w: Fraction(0, 1) for w in strs}

            for t, h_t in enumerate(stages, start=1):
                scale_down = Fraction((1 << (t + 5)) - 1, 1 << (t + 5))
                tilde_M = {}
                for length in range(max_len, -1, -1):
                    for w in [s for s in strs if len(s) == length]:
                        base_val = (inv_r ** length) * scale_down * h_t[w]
                        if length == max_len:
                            tilde_M[w] = base_val
                        else:
                            child_sum = tilde_M[w + "0"] + tilde_M[w + "1"]
                            tilde_M[w] = base_val if base_val >= child_sum else child_sum

                assert all(tilde_M[w] >= prev_tilde_M[w] for w in strs)
                assert all(tilde_M[w] <= M_final[w] for w in strs)
                for s in all_strings(max_len - 1):
                    assert tilde_M[s] >= tilde_M[s + "0"] + tilde_M[s + "1"]
                prev_tilde_M = tilde_M

                E_t = {w for w in strs if ((pow2_r ** len(w)) * scale_down) * tilde_M[w] > c_thresh}
                assert prev_E <= E_t
                M_t = {w for w in E_t if not any(w[:i] in E_t for i in range(len(w)))}
                assert "" not in E_t

                if any(any(v.startswith(u) and v != u for v in prev_M) for u in M_t):
                    ancestor_emergence_seen = True

                # Process each minimal prefix s in M_t with uniform subtree distribution
                P = set()
                for s in sorted(M_t, key=lambda x: (len(x), x)):
                    c_s = (inv_r ** len(s)) * scale_down
                    target_mu = c_target * c_s
                    if mu[s] < target_mu:
                        delta = target_mu - mu[s]
                        for v in strs:
                            if s.startswith(v):
                                mu[v] += delta
                            elif v.startswith(s):
                                mu[v] += delta * Fraction(1, 1 << (len(v) - len(s)))
                    P.add(s)

                    # Exact additive measure everywhere on finite tree
                    for node in all_strings(max_len - 1):
                        assert mu[node] == mu[node + "0"] + mu[node + "1"]

                    # Exact Invariant I after every individual update s in M_t
                    for w in strs:
                        has_strict_prefix = any(w[:i] in prev_E or w[:i] in P for i in range(len(w)))
                        if not has_strict_prefix:
                            assert mu[w] <= gamma * tilde_M[w], f"Invariant I failed at w={w}"

                prev_E = E_t
                prev_M = M_t
                assert all(mu[w] >= prev_mu[w] for w in strs)
                prev_mu = dict(mu)
                assert mu[""] <= gamma * M_final[""] < gamma

            g_k = {w: (pow2_r ** len(w)) * mu[w] for w in strs}
            check_exact_gale(g_k, pow2_r, max_len)
            final_scale = Fraction((1 << (len(stages) + 5)) - 1, 1 << (len(stages) + 5))
            for s in M_t:
                assert g_k[s] >= c_target * final_scale
            for w in strs:
                g_sum[w] += g_k[w]

        assert ancestor_emergence_seen, f"Expected ancestor emergence event for {label}"
        check_exact_gale(g_sum, pow2_r, max_len)
        assert Fraction(1, 1) < g_sum[""] <= Fraction(1, 1) + Fraction(1, 2) + Fraction(1, 4)
        print(f"  [{label}] ancestor_emergence=True, exact additivity, Invariant I, 1 < g*('')={g_sum['']} <= 7/4: PASS")


def suite3_boundaries():
    print("Suite 3: Theorem 2 boundaries (r=0, r=1, r>1)")
    max_len = 5
    strs = all_strings(max_len)
    g0 = {w: Fraction(1, 1 << len(w)) for w in strs}
    check_exact_gale(g0, Fraction(1, 1), max_len)

    P = {"0", "10", "110"}
    mu_1 = {}
    for w in strs:
        matched = [p for p in P if w.startswith(p)]
        if matched:
            mu_1[w] = Fraction(1, 1 << len(w))
        else:
            mu_1[w] = sum(Fraction(1, 1 << len(p)) for p in P if p.startswith(w))
    g1 = {w: (1 << len(w)) * mu_1[w] for w in strs}
    check_exact_gale(g1, Fraction(2, 1), max_len)
    assert all(g1[w] == 1 for w in strs if any(w.startswith(p) for p in P))

    pow2_r = Fraction(5, 2)
    step = Fraction(5, 4)
    gr_big = {w: step ** len(w) for w in strs}
    check_exact_gale(gr_big, pow2_r, max_len)
    assert all(gr_big[w] == step ** max_len for w in strs if len(w) == max_len)
    print("  [r=0, r=1, r>1] exact boundary gale identities and growth: PASS")


def suite4_ast_purity():
    print("Suite 4: AST exactness purity check")
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    floats = [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    truedivs = [ast.dump(n) for n in ast.walk(tree) if isinstance(n, ast.Div)]
    float_calls = [
        ast.dump(n)
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    imports = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            imports.extend(alias.name for alias in n.names)
        elif isinstance(n, ast.ImportFrom):
            imports.append(n.module)
    assert not floats and not truedivs and not float_calls
    assert "random" not in imports
    print(f"  AST floats={floats}, truedivs={truedivs}, float_calls={float_calls}, imports={sorted(set(imports))}: PASS")


def main():
    suite1_question1()
    suite2_question2()
    suite3_boundaries()
    suite4_ast_purity()
    print("\nPASS")


if __name__ == "__main__":
    main()
