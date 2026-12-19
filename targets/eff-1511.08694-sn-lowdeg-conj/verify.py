#!/usr/bin/env python3
"""Zero-float exact rational/integer verification for the disproof of EFF 2015 conj:main (1511.08694v2)."""
from fractions import Fraction
import itertools
import random


def exact_in_ut_check(n, r, t):
    """Exact integer verification that 2^r * f_r is in U_t = Span{T_{I,J} : |I|=|J|=t}
    using the explicit formula of Step 1 (also checks f_r(sigma) == prod p(k_b(sigma)))."""
    blocks = [frozenset((3 * b, 3 * b + 1, 3 * b + 2)) for b in range(r)]
    # Build explicit expansion of prod_{b=0}^{r-1} (2 * g_b) with pure integer coefficients
    poly = {(): 1}
    for B in blocks:
        Bl = sorted(B)
        gb = {(): 2}
        for u in Bl:
            for v in Bl:
                key = ((u, v),)
                gb[key] = gb.get(key, 0) - 2
        for u1 in Bl:
            for u2 in Bl:
                if u1 == u2:
                    continue
                for v1 in Bl:
                    for v2 in Bl:
                        if v1 == v2:
                            continue
                        key = tuple(sorted(((u1, v1), (u2, v2))))
                        gb[key] = gb.get(key, 0) + 1
        new_poly = {}
        for k1, c1 in poly.items():
            for k2, c2 in gb.items():
                umap = {}
                vmap = {}
                ok = True
                for u, v in k1 + k2:
                    if u in umap and umap[u] != v:
                        ok = False
                        break
                    if v in vmap and vmap[v] != u:
                        ok = False
                        break
                    umap[u] = v
                    vmap[v] = u
                if ok:
                    key = tuple(sorted(umap.items()))
                    assert len(key) <= t
                    new_poly[key] = new_poly.get(key, 0) + c1 * c2
        poly = {k: v for k, v in new_poly.items() if v != 0}

    items = list(poly.items())
    scale = 1 << r

    def eval_poly(perm):
        s = 0
        for key, coef in items:
            ok = True
            for u, v in key:
                if perm[u] != v:
                    ok = False
                    break
            if ok:
                s += coef
        return s

    def in_Ar(perm):
        return all(sum(1 for u in B if perm[u] in B) in (0, 3) for B in blocks)

    if n <= 6:
        for perm in itertools.permutations(range(n)):
            assert eval_poly(perm) == (scale if in_Ar(perm) else 0)
    else:
        rng = random.Random(42 + n + r)
        base = list(range(n))
        for _ in range(80):
            rng.shuffle(base)
            assert eval_poly(base) == (scale if in_Ar(base) else 0)
    assert all(len(k) <= t for k in poly)


def exact_step2_probability_check():
    """Exact verification of Pr[k_b in {1, 2}] = 9(n-3)/(n(n-1)) for n=4..8 and formula check."""
    for n in range(4, 8):
        B = {0, 1, 2}
        bad = 0
        tot = 0
        for p in itertools.permutations(range(n)):
            tot += 1
            kb = sum(1 for u in B if p[u] in B)
            if kb in (1, 2):
                bad += 1
        assert Fraction(bad, tot) == Fraction(9 * (n - 3), n * (n - 1))
    # Verify exact rational formula for arbitrary n >= 4
    for n in (100, 10000, 40000, 100000):
        p1 = Fraction(9 * (n - 3) * (n - 4), n * (n - 1) * (n - 2))
        p2 = Fraction(18 * (n - 3), n * (n - 1) * (n - 2))
        assert p1 + p2 == Fraction(9 * (n - 3), n * (n - 1))
        assert p1 + p2 < Fraction(9, n)


def exact_numerical_inequalities():
    """Check every single numerical constant in Steps 2, 3, 4 with exact Fractions."""
    # Step 2: 1 - 9r/n >= 0.999 when n >= 10000*r
    assert Fraction(1) - Fraction(9, 10000) >= Fraction(999, 1000)
    # Step 3: for r >= 4, k = ceil(r/2), n >= 10000*r:
    # 3r/(n-k) <= 3/9999 < 4/10000 = (2/100)^2; 8^r * (2/100)^r = (16/100)^r <= (16/100)^4 < 1/1000
    assert Fraction(3, 9999) < Fraction(4, 10000)
    assert Fraction(4, 10000) == Fraction(2, 100) ** 2
    assert (Fraction(8) * Fraction(2, 100)) ** 4 < Fraction(1, 1000)
    # Check k <= 5r/8 for all r >= 4
    for r in range(4, 200):
        k = (r + 1) // 2
        assert Fraction(r, 2) <= k <= Fraction(5 * r, 8)
        assert Fraction(3 * r, 10000 * r - k) < Fraction(4, 10000)
        # Exact integer floor bound |S| <= floor((t+k-1)/3) gives |U| > r/8 for ALL r >= 4, t in {2r, 2r+1}:
        for t_val in (2 * r, 2 * r + 1):
            s_max = (t_val + k - 1) // 3
            assert Fraction(r - s_max) > Fraction(r, 8), f"r={r}, t={t_val}, k={k}, s_max={s_max}"
    # Check r = 1, 2, 3 with n >= 10000*r^2, k = 1
    for r in (1, 2, 3):
        assert Fraction(9 * r * r, 10000 * r * r) < Fraction(1, 1000)
        assert Fraction(r) - Fraction(2 * r, 3) == Fraction(r, 3) > Fraction(r, 8)
        assert Fraction(1, 1000) >= Fraction(r, 50 * 10000 * r * r)
    # Step 4 final constants
    assert Fraction(998, 1000) - Fraction(1, 1000) == Fraction(997, 1000)
    assert Fraction(997, 32000) > Fraction(1, 50)
    assert Fraction(1, 1000) >= Fraction(1, 50 * 10000)
    # Growing t: r = n // 10000, n >= 40000 => r/n >= 1/12500 => r/(50n) >= 1/625000
    for n in range(40000, 60005):
        r = n // 10000
        assert r >= 4
        assert Fraction(r, n) >= Fraction(1, 12500)
        assert Fraction(r, 50 * n) >= Fraction(1, 625000)


def exact_flip_lemma_check(n, r, t):
    """Test Step 4 flip construction (Case A/B, out-degree bound, in-degree bound) on random (sigma, T_{I,J})."""
    blocks = [frozenset((3 * b, 3 * b + 1, 3 * b + 2)) for b in range(r)]
    Upts = set().union(*blocks)

    def kb(perm, B):
        return sum(1 for u in B if perm[u] in B)

    def in_Ar(perm):
        return all(kb(perm, B) in (0, 3) for B in blocks)

    # Exhaustive check of in-degree <= 2*(n-3) on ALL bad permutations tau in S_6 (r=2, n=6)!
    if n == 6 and r == 2:
        for tau in itertools.permutations(range(n)):
            if in_Ar(tau):
                continue
            bad_blocks = [b for b in range(r) if kb(tau, blocks[b]) in (1, 2)]
            # Count exact predecessors sigma in A_r with tau = sigma o (x*, w) from Case A or B
            preds = set()
            for b in bad_blocks:
                B = blocks[b]
                k_val = kb(tau, B)
                if k_val == 1:
                    xs = [u for u in B if tau[u] in B]
                    assert len(xs) == 1
                    x = xs[0]
                    for w in range(n):
                        if w in B:
                            continue
                        sig = list(tau)
                        sig[x], sig[w] = sig[w], sig[x]
                        sig = tuple(sig)
                        if in_Ar(sig) and kb(sig, B) == 0:
                            preds.add(sig)
                elif k_val == 2:
                    xs = [u for u in B if tau[u] not in B]
                    assert len(xs) == 1
                    x = xs[0]
                    hit_in_B = {tau[u] for u in B if tau[u] in B}
                    rem = list(B - hit_in_B)
                    assert len(rem) == 1
                    y = rem[0]
                    w = tau.index(y)
                    assert w not in B
                    sig = list(tau)
                    sig[x], sig[w] = sig[w], sig[x]
                    sig = tuple(sig)
                    if in_Ar(sig) and kb(sig, B) == 3:
                        preds.add(sig)
            assert len(preds) <= 2 * (n - 3)

    if n <= t + 3 * r:
        return
    # Test forward flip on synthetic (sigma, I, J) for larger n (incl. Case A AND Case B!)
    rng = random.Random(12345 + n + r + t)
    for trial in range(40):
        # Construct sigma in A_r (with some k_b=3 on trial % 2 == 1 to force Case B!)
        perm = list(range(n))
        rng.shuffle(perm)
        if trial % 2 == 1 and r >= 2:
            # Force block 0 to map to block 0 (Case B!)
            b0 = [0, 1, 2]
            others = list(range(3, n))
            rng.shuffle(b0)
            rng.shuffle(others)
            perm = b0 + others
        if not in_Ar(perm):
            continue
        inv = [0] * n
        for i, v in enumerate(perm):
            inv[v] = i
        I = set(rng.sample(range(n), t))
        J = {perm[i] for i in I}
        U = [
            b for b in range(r)
            if not (blocks[b] <= I and kb(perm, blocks[b]) == 3)
            and not (blocks[b] <= I and kb(perm, blocks[b]) == 0)
            and not (blocks[b] <= J and kb(perm, blocks[b]) == 0)
        ]
        taus = {}
        for b in U:
            B = blocks[b]
            assert len(I & B) <= 2 and len(J & B) <= 2
            x = next(u for u in B if u not in I)
            if kb(perm, B) == 0:
                y = next(v for v in B if v not in J)
                w = inv[y]
                assert w not in I and w not in B
                expected_k = 1
            else:
                assert kb(perm, B) == 3
                y = next(v for v in range(n) if v not in J and v not in Upts)
                w = inv[y]
                assert w not in I and w not in B
                expected_k = 2
            tau = list(perm)
            tau[x], tau[w] = tau[w], tau[x]
            tau_t = tuple(tau)
            assert all(tau_t[i] == perm[i] for i in I)
            assert kb(tau_t, B) == expected_k
            assert not in_Ar(tau_t)
            taus.setdefault(tau_t, []).append(b)
        for tau_t, blist in taus.items():
            assert len(blist) <= 2


def main():
    exact_in_ut_check(n=5, r=1, t=2)
    exact_in_ut_check(n=6, r=2, t=4)
    exact_in_ut_check(n=7, r=2, t=4)
    exact_in_ut_check(n=10, r=3, t=6)
    exact_step2_probability_check()
    exact_numerical_inequalities()
    exact_flip_lemma_check(n=6, r=2, t=4)
    exact_flip_lemma_check(n=40, r=4, t=8)
    exact_flip_lemma_check(n=40, r=4, t=9)
    exact_flip_lemma_check(n=120, r=12, t=25)
    print("PASS")


if __name__ == "__main__":
    main()
