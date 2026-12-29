from fractions import Fraction
import ast
import itertools
import pathlib


def pow_frac(x: Fraction, k: int) -> Fraction:
    out = Fraction(1, 1)
    for _ in range(k):
        out = out * x
    return out


def inv_frac(x: Fraction) -> Fraction:
    return Fraction(x.denominator, x.numerator)


def div_frac(a: Fraction, b: Fraction) -> Fraction:
    return a * inv_frac(b)


def frac_lt_sqrt_check(bound: Fraction, x: Fraction) -> bool:
    return bound > 0 and x < bound * bound


def verify_constants() -> None:
    eta = Fraction(1, 200)
    delta_0 = Fraction(1, 128000000)
    eps_0 = 4 * delta_0
    K = 64000000

    assert eps_0 * K == 2

    # Lemma 1: eta <= 1/8, Pr[M] < 1/2, and 1 - exp(-x) >= x/2 on [0,1]
    assert eta <= Fraction(1, 8)
    c_m = div_frac(Fraction(8, 1), eta * eta)
    c_sm = div_frac(Fraction(16, 1), eta * eta)
    assert c_m == 320000
    assert c_sm == 640000
    assert c_m * delta_0 < Fraction(1, 2)
    # e > 2 => 1 - 1/e > 1/2; check Taylor lower bound 1 + 1 + 1/2 = 5/2 > 2
    assert Fraction(5, 2) > 2

    # Lemma 2: 7/4 > 5/4
    assert 2 * Fraction(7, 8) == Fraction(7, 4)
    assert Fraction(9, 8) - Fraction(-1, 8) == Fraction(5, 4)
    assert Fraction(7, 4) > Fraction(5, 4)
    c_l = Fraction(256, 1)

    # Lemma 3: Pr[L] <= 256*delta < 1/1000
    assert c_l * delta_0 < Fraction(1, 1000)
    assert Fraction(1, 4) * Fraction(1, 4) == Fraction(1, 16)
    assert Fraction(1, 16) > Fraction(1, 1000)
    assert Fraction(1, 4) * Fraction(1, 8) == Fraction(1, 32)
    assert Fraction(1, 32) > Fraction(1, 1000)
    assert Fraction(1024, 1) * delta_0 < Fraction(1, 2)

    # Rigorous upper bound on e < 272/100 via Taylor remainder after k=10:
    # sum_{k=0}^{10} 1/k! + 1/(10! * 10) < 272/100
    fact = 1
    e_ub = Fraction(0, 1)
    for k in range(11):
        if k > 0:
            fact = fact * k
        e_ub = e_ub + Fraction(1, fact)
    e_ub = e_ub + Fraction(1, fact * 10)
    assert e_ub < Fraction(272, 100)
    # e^{0.01} < 1 / (1 - 0.01) = 100/99
    e001_ub = Fraction(100, 99)
    assert Fraction(272, 100) * Fraction(272, 100) * e001_ub < Fraction(8, 1)

    # Lemma 4a: exact rational verification
    step = 4 * eta
    assert step == Fraction(1, 50)
    v0 = Fraction(1, 100)
    vmax = v0 + step * step
    assert vmax == Fraction(26, 2500)
    m4 = step * step * vmax + 3 * vmax * vmax
    assert m4 == Fraction(2054, 6250000)
    assert m4 < Fraction(329, 1000000)
    p = Fraction(1, 1000)
    gap = Fraction(1, 80)
    assert gap == Fraction(125, 10000)

    # |r| > 3/10 contradiction
    e0_min = Fraction(1, 2) - p
    assert e0_min == Fraction(499, 1000)
    d_e0 = Fraction(3, 10) - gap
    assert d_e0 == Fraction(23, 80)
    assert e0_min * d_e0 * d_e0 > Fraction(41, 1000)
    assert Fraction(41, 1000) > vmax

    # On E1: W_k > -1/80 + 7/10 = 55/80 > 13/20
    c_e1 = Fraction(13, 20)
    assert Fraction(7, 10) - gap > c_e1
    pr_e1_ub = div_frac(m4, pow_frac(c_e1, 4))
    w2_e1_ub = div_frac(m4, pow_frac(c_e1, 2))
    w1_e1_ub = div_frac(m4, pow_frac(c_e1, 3))
    assert pr_e1_ub < Fraction(2, 1000)
    assert w2_e1_ub < Fraction(8, 10000)
    assert w1_e1_ub < Fraction(12, 10000)

    # On E^c: Cauchy-Schwarz upper bounds
    assert frac_lt_sqrt_check(Fraction(6, 10000), m4 * p)
    assert frac_lt_sqrt_check(Fraction(33, 10000), vmax * p)
    assert Fraction(12, 10000) + Fraction(33, 10000) == Fraction(45, 10000)

    pr_e0_lb = Fraction(1, 1) - p - Fraction(2, 1000)
    assert pr_e0_lb == Fraction(997, 1000)
    r_ub = Fraction(171, 10000)
    assert gap + div_frac(Fraction(45, 10000), pr_e0_lb) < r_ub
    assert gap + r_ub == Fraction(296, 10000)
    assert pow_frac(gap + r_ub, 2) < Fraction(9, 10000)
    assert Fraction(9, 10000) + Fraction(8, 10000) + Fraction(6, 10000) == Fraction(23, 10000)
    assert Fraction(23, 10000) < v0

    delta_prime_thr = p * gap * gap
    assert delta_prime_thr == Fraction(1, 6400000)
    assert 8 * delta_0 < delta_prime_thr
    assert 2 * delta_0 < delta_prime_thr

    # Lemma 4b: mean proximity and L^2 bound
    t_mean = Fraction(3, 16)
    pr_mean = Fraction(1, 1) - div_frac(v0, t_mean * t_mean)
    assert pr_mean == Fraction(644, 900)
    assert pr_mean > Fraction(7, 10)
    assert Fraction(7, 10) * Fraction(1, 256) > Fraction(1, 400)
    assert Fraction(1, 400) > delta_prime_thr

    t_g = Fraction(1, 4)
    pr_gc_ub = div_frac(v0, t_g * t_g)
    assert pr_gc_ub == Fraction(4, 25)
    pr_g_lb = Fraction(1, 1) - pr_gc_ub
    assert pr_g_lb == Fraction(21, 25)
    m4_coeff = step * step + 3 * v0
    assert m4_coeff == Fraction(76, 2500)
    w2_gc_coeff = div_frac(m4_coeff, t_g * t_g)
    assert w2_gc_coeff == Fraction(304, 625)
    w2_g_coeff = Fraction(1, 1) - w2_gc_coeff
    assert w2_g_coeff == Fraction(321, 625)
    var_coeff_lb = w2_g_coeff - div_frac(w2_gc_coeff * pr_gc_ub, pr_g_lb)
    assert var_coeff_lb == Fraction(5525, 13125)
    assert var_coeff_lb > Fraction(2, 5)
    v_coeff = Fraction(5, 2)
    mu_coeff = div_frac(Fraction(1, 1) + v_coeff, Fraction(21, 50))
    assert mu_coeff == Fraction(25, 3)
    assert v_coeff + mu_coeff == Fraction(65, 6)
    assert Fraction(65, 6) < 11

    # Case 1 constants
    assert c_sm + 2048 == 642048
    assert Fraction(642048, 1) * delta_0 < Fraction(1, 2)
    assert 16 * 22 == 352
    assert 642048 + 352 + 16 == 642416
    assert 642416 <= K

    # Case 2 constants
    assert c_sm * delta_0 == Fraction(1, 200)
    assert Fraction(1, 4) + Fraction(1, 200) < Fraction(1, 2)
    assert Fraction(3, 4) + 3 * eta < Fraction(7, 8)
    assert 4 * eta < Fraction(3, 4)
    assert 16 * 88 == 1408
    assert Fraction(1408, 1) * delta_0 < Fraction(1, 2)
    assert 2 * 640000 == 1280000
    assert 2048 + 2 * 640000 == 1282048
    assert 1280000 + 64 + 1282048 == 2562112
    assert Fraction(1408, 1) * Fraction(1005, 1000) <= 1416
    assert 2562112 + 1408 + 1416 + 4 == 2564940
    assert 2564940 <= K
    print("Suite 1 PASS: all exact rational constants verified (K = 64000000)")


def analyze_function(m: int, parts: list[list[int]], f_pm1: list[int]) -> tuple[Fraction, Fraction, Fraction]:
    # f_pm1 indexed by bitmask x in 0..(2^m - 1), values in {-1, +1}
    total = 1 << m
    n = len(parts)
    # Build block indices for each x
    part_masks = []
    for p in parts:
        pm = 0
        for i in p:
            pm |= (1 << i)
        part_masks.append(pm)
    # Compute F = (1 - f)/2 in {0, 1}
    F = [0 if v == 1 else 1 for v in f_pm1]
    mu_F = Fraction(sum(F), total)
    # Block marginals G_j[submask]
    G = []
    for j in range(n):
        pm = part_masks[j]
        sums = {}
        cnts = {}
        for x in range(total):
            key = x & pm
            sums[key] = sums.get(key, 0) + F[x]
            cnts[key] = cnts.get(key, 0) + 1
        G.append({k: Fraction(sums[k], cnts[k]) - mu_F for k in sums})
    # Exact additive error delta = E[(F - Z)^2]
    sq_err = Fraction(0, 1)
    for x in range(total):
        z = mu_F
        for j in range(n):
            z = z + G[j][x & part_masks[j]]
        diff = Fraction(F[x], 1) - z
        sq_err = sq_err + diff * diff
    delta = div_frac(sq_err, Fraction(total, 1))
    eps = 4 * delta

    # Also verify Parseval directly for m <= 6
    if m <= 6:
        non_cross = Fraction(0, 1)
        for S in range(total):
            # check if exists j with S subseteq part_masks[j]
            ok = False
            for pm in part_masks:
                if (S & pm) == S:
                    ok = True
                    break
            if not ok:
                continue
            coeff = 0
            for x in range(total):
                parity = (x & S).bit_count() & 1
                chi = -1 if parity else 1
                coeff += f_pm1[x] * chi
            fhat = Fraction(coeff, total)
            non_cross = non_cross + fhat * fhat
        assert Fraction(1, 1) - non_cross == eps

    # Best OR_0 / AND_0 approximation over h_j: {0,1}^{|I_j|} -> {0,1}
    # Skip exhaustive h_j search if sum |dom_j| > 10; use exact for small partitions
    doms = [sorted(G[j].keys()) for j in range(n)]
    total_bits = sum(len(d) for d in doms)
    best_err = Fraction(min(sum(F), total - sum(F)), total)
    if total_bits <= 10:
        # Enumerate all h_j tuples with each h_j non-constant or const 0/1
        all_h = [list(itertools.product((0, 1), repeat=len(d))) for d in doms]
        # Map x -> (idx_0, ..., idx_{n-1})
        dom_pos = [{k: idx for idx, k in enumerate(d)} for d in doms]
        x_keys = [tuple(dom_pos[j][x & part_masks[j]] for j in range(n)) for x in range(total)]
        for hs in itertools.product(*all_h):
            err_or = 0
            err_and = 0
            for x in range(total):
                xk = x_keys[x]
                ov = 0
                av = 1
                for j in range(n):
                    bit = hs[j][xk[j]]
                    if bit:
                        ov = 1
                    else:
                        av = 0
                if ov != F[x]:
                    err_or += 1
                if av != F[x]:
                    err_and += 1
            cand = Fraction(min(err_or, err_and), total)
            if cand < best_err:
                best_err = cand
    else:
        # Use threshold h_j = 1[G_j >= t] and negated versions for larger structured examples
        for t_num in [-1, 0, 1, 2, 3, 4, 5]:
            thr = Fraction(t_num, 8)
            for pol in (0, 1):
                err_or = 0
                err_and = 0
                for x in range(total):
                    ov = 0
                    av = 1
                    for j in range(n):
                        val = G[j][x & part_masks[j]]
                        bit = (1 if val >= thr else 0) if pol == 0 else (1 if val <= -thr else 0)
                        if bit:
                            ov = 1
                        else:
                            av = 0
                    if ov != F[x]:
                        err_or += 1
                    if av != F[x]:
                        err_and += 1
                cand = Fraction(min(err_or, err_and), total)
                if cand < best_err:
                    best_err = cand
    return eps, 4 * best_err, delta


def verify_boolean_examples() -> None:
    K = 64000000
    eta = Fraction(1, 200)

    # 1. Exhaustive m=3 (all 256 functions, full range of eps) + m=4 (eps<=1/8)
    max_ratio = Fraction(0, 1)
    checked = 0
    for parts in ([[0], [1, 2]], [[0], [1], [2]]):
        for mask in range(1 << 8):
            f_pm1 = [-1 if ((mask >> x) & 1) else 1 for x in range(8)]
            eps2, err, _ = analyze_function(3, parts, f_pm1)
            if eps2 == 0:
                assert err == 0
            else:
                ratio = div_frac(err, eps2)
                if ratio > max_ratio:
                    max_ratio = ratio
            assert err <= K * eps2
            checked += 1
    for parts in ([[0, 1], [2, 3]], [[0], [1], [2, 3]]):
        for mask in range(1 << 16):
            if mask == 0 or mask == (1 << 16) - 1:
                continue
            f_pm1 = [-1 if ((mask >> x) & 1) else 1 for x in range(16)]
            total = 16
            part_masks = []
            for p in parts:
                pm = 0
                for i in p:
                    pm |= (1 << i)
                part_masks.append(pm)
            F = [0 if v == 1 else 1 for v in f_pm1]
            mu_F = Fraction(sum(F), total)
            G = []
            for j in range(len(parts)):
                pm = part_masks[j]
                sums = {}
                cnts = {}
                for x in range(total):
                    key = x & pm
                    sums[key] = sums.get(key, 0) + F[x]
                    cnts[key] = cnts.get(key, 0) + 1
                G.append({k: Fraction(sums[k], cnts[k]) - mu_F for k in sums})
            sq_err = Fraction(0, 1)
            for x in range(total):
                z = mu_F
                for j in range(len(parts)):
                    z = z + G[j][x & part_masks[j]]
                d = Fraction(F[x], 1) - z
                sq_err = sq_err + d * d
            eps = div_frac(4 * sq_err, Fraction(total, 1))
            if eps <= Fraction(1, 8):
                eps2, err, _ = analyze_function(4, parts, f_pm1)
                assert eps2 == eps
                if eps == 0:
                    assert err == 0
                else:
                    ratio = div_frac(err, eps)
                    if ratio > max_ratio:
                        max_ratio = ratio
                assert err <= K * eps
                checked += 1
    assert checked > 0
    print(f"Suite 2a PASS: m=3 all + m=4 (eps<=1/8) checked={checked}, max ratio={max_ratio.numerator}/{max_ratio.denominator}")

    # 2. Structured families on m=6 (tribes, XOR of ANDs, MAJ, threshold-2, exact-1)
    #    and exact verification of Lemma 1 & Lemma 2 swap bounds on each!
    cases = [
        ("tribes_2x3", 6, [[0, 1, 2], [3, 4, 5]],
         lambda x: -1 if ((x & 7) == 7 or ((x >> 3) & 7) == 7) else 1),
        ("tribes_3x2", 6, [[0, 1], [2, 3], [4, 5]],
         lambda x: -1 if ((x & 3) == 3 or ((x >> 2) & 3) == 3 or ((x >> 4) & 3) == 3) else 1),
        ("xor_of_ands_2x3", 6, [[0, 1, 2], [3, 4, 5]],
         lambda x: -1 if (((x & 7) == 7) ^ (((x >> 3) & 7) == 7)) else 1),
        ("xor_of_ands_3x2", 6, [[0, 1], [2, 3], [4, 5]],
         lambda x: -1 if ((((x & 3) == 3) + (((x >> 2) & 3) == 3) + (((x >> 4) & 3) == 3)) % 2 == 1) else 1),
        ("exact1_of_ands_3x2", 6, [[0, 1], [2, 3], [4, 5]],
         lambda x: -1 if ((((x & 3) == 3) + (((x >> 2) & 3) == 3) + (((x >> 4) & 3) == 3)) == 1) else 1),
        ("maj_of_6", 6, [[i] for i in range(6)],
         lambda x: -1 if x.bit_count() >= 4 else 1),
    ]
    for name, m, parts, fn in cases:
        f_pm1 = [fn(x) for x in range(1 << m)]
        eps, err, delta = analyze_function(m, parts, f_pm1)
        assert err <= K * eps
        # Exact swap-lemma verification (Lemmas 1 & 2) on G_j
        total = 1 << m
        part_masks = []
        for p in parts:
            pm = 0
            for i in p:
                pm |= (1 << i)
            part_masks.append(pm)
        F = [0 if v == 1 else 1 for v in f_pm1]
        mu_F = Fraction(sum(F), total)
        G = []
        for j in range(len(parts)):
            pm = part_masks[j]
            sums = {}
            cnts = {}
            for x in range(total):
                key = x & pm
                sums[key] = sums.get(key, 0) + F[x]
                cnts[key] = cnts.get(key, 0) + 1
            G.append({k: Fraction(sums[k], cnts[k]) - mu_F for k in sums})
        # Exact Pr[M] and Pr[L] across product of independent block pairs
        pr_no_m = Fraction(1, 1)
        p_list = []
        for j in range(len(parts)):
            vals = list(G[j].values())
            cnt_m = 0
            cnt_l = 0
            nv = len(vals)
            for a in vals:
                for b in vals:
                    d = abs(a - b)
                    if eta < d < Fraction(7, 8):
                        cnt_m += 1
                    if d >= Fraction(7, 8):
                        cnt_l += 1
            qj = Fraction(cnt_m, nv * nv)
            pj = Fraction(cnt_l, nv * nv)
            pr_no_m = pr_no_m * (Fraction(1, 1) - qj)
            p_list.append(pj)
        pr_m = Fraction(1, 1) - pr_no_m
        # Pr[at least 2 of A_j]
        pr_0 = Fraction(1, 1)
        pr_1 = Fraction(0, 1)
        for pj in p_list:
            new_pr_0 = pr_0 * (Fraction(1, 1) - pj)
            new_pr_1 = pr_1 * (Fraction(1, 1) - pj) + pr_0 * pj
            pr_0 = new_pr_0
            pr_1 = new_pr_1
        pr_l = Fraction(1, 1) - pr_0 - pr_1
        assert pr_m <= div_frac(Fraction(8, 1), eta * eta) * delta
        assert pr_l <= 256 * delta
    print("Suite 2b PASS: structured m=6 families + exact Lemma 1 & Lemma 2 bounds verified")


def verify_ast_clean() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(f"float:{node.value}")
    assert not bad, f"Disallowed AST nodes: {bad}"
    print("Suite 3 PASS: AST_BAD: [] (zero float, zero Div/FloorDiv/Pow)")


if __name__ == "__main__":
    verify_constants()
    verify_boolean_examples()
    verify_ast_clean()
    print("PASS")
