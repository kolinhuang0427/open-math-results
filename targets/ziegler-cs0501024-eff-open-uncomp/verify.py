"""Exact zero-float Fraction verification for targets/ziegler-cs0501024-eff-open-uncomp.

Verifies:
1. Exact verbatim check of Question quConjecture(b) & defOpen in cached cs_0501024.src.
2. Exact dyadic interval disjointness, midpoint, endpoint margins, spike support,
   and exact Lipschitz constant L = 2^(2 + s) for T_{n,s}.
3. Exact Fraction simulation of the effective-openness Turing machine M on diverse
   open rational balls B((xc, yc), r), checking:
   - Soundness across ALL 32 subsets K subset {1..5} and adversarial late arrival
     stages s_n > s^* (every emitted open interval lies in f_K[B] via explicit witnesses).
   - Completeness for boundary and interior points (y0 < 0, y0 = 0, y0 = 2^-n,
     y0 = 1/2, y0 > 1/2, y0 = p_n with n in K arriving late at s_n = 8, y0 = p_n with n not in K,
     and off-center y0 in I_n).
4. Exact uncomputability separation at (0, p_n): f(0, p_n) = 2^-n vs 0.
5. Exact 0 <= phi(y) <= 2*max(0, y) bound at sample points.
"""

from fractions import Fraction
import gzip
from itertools import product


def pow2(k: int) -> Fraction:
    if k >= 0:
        return Fraction(1 << k, 1)
    return Fraction(1, 1 << (-k))


def interval_I(n: int) -> tuple[Fraction, Fraction]:
    assert n >= 1
    return (pow2(-n - 1), pow2(-n))


def midpoint_p(n: int) -> Fraction:
    return Fraction(3, 1) * pow2(-n - 2)


def tent_T(n: int, s: int, t: Fraction) -> Fraction:
    assert n >= 1 and s >= 1
    val = Fraction(1, 1) - pow2(n + 2 + s) * abs(t - midpoint_p(n))
    return pow2(-n) * (val if val > 0 else Fraction(0, 1))


def phi(y: Fraction, stage_map: dict[int, int]) -> Fraction:
    """Exact phi(y) given finite stage_map {n: s_n} representing K."""
    if y <= 0 or y >= Fraction(1, 2):
        return Fraction(0, 1)
    n = classify_y(y)
    if n is None:  # y == 2^-k
        return Fraction(0, 1)
    if n in stage_map:
        return tent_T(n, stage_map[n], y)
    return Fraction(0, 1)


def f_val(x: Fraction, y: Fraction, stage_map: dict[int, int]) -> Fraction:
    return x + phi(y, stage_map)


def classify_y(y: Fraction) -> int | None:
    """Return unique n >= 1 with y in (2^(-n-1), 2^(-n)), or None if Case 1."""
    if y <= 0 or y >= Fraction(1, 2):
        return None
    # y = a/b with 0 < a/b < 1/2
    a, b = y.numerator, y.denominator
    k = 1
    while (a << k) < b:
        k += 1
    if (a << k) == b:
        # y == 2^-k (k >= 2)
        return None
    # 2^-k < y < 2^-(k-1), so y in I_{k-1}
    n = k - 1
    lo, hi = interval_I(n)
    assert lo < y < hi
    return n


def s_star_of(delta: Fraction) -> int:
    assert delta > 0
    s = 1
    while (1 << s) * delta < 1:
        s += 1
    return s


def rect_in_ball(x: Fraction, y: Fraction, eps: Fraction, delta: Fraction,
                 xc: Fraction, yc: Fraction, r: Fraction) -> bool:
    r2 = r * r
    for sx in (-1, 1):
        for sy in (-1, 1):
            dx = x + sx * eps - xc
            dy = y + sy * delta - yc
            if dx * dx + dy * dy >= r2:
                return False
    return True


def machine_emit(xc: Fraction, yc: Fraction, r: Fraction,
                 x: Fraction, y: Fraction, eps: Fraction, delta: Fraction,
                 stage_map: dict[int, int]) -> tuple[Fraction, Fraction, str] | None:
    """Simulate Turing machine M on a single 5-tuple (j, x, y, eps, delta)."""
    if not rect_in_ball(x, y, eps, delta, xc, yc, r):
        return None
    n = classify_y(y)
    if n is None:
        return (x - eps, x + eps, "C1")
    lo, hi = interval_I(n)
    if not (lo < y - delta and y + delta < hi):
        return None
    s_star = s_star_of(delta)
    # K_{s^*} = {m : stage_map.get(m) <= s^*}
    if n in stage_map and stage_map[n] <= s_star:
        c = tent_T(n, stage_map[n], y)
        return (x + c - eps, x + c + eps, "2a")
    return (x - eps, x + eps, "2b")


def witness_for_emission(xc: Fraction, yc: Fraction, r: Fraction,
                         x: Fraction, y: Fraction, eps: Fraction, delta: Fraction,
                         emitted: tuple[Fraction, Fraction, str],
                         true_stage_map: dict[int, int]) -> None:
    """Verify exact soundness: emitted (a, b) subset f_{true}[B((xc,yc), r)]."""
    a, b, tag = emitted
    n = classify_y(y)
    if tag == "C1":
        assert n is None
        y_wit = y
        shift = Fraction(0, 1)
    elif tag == "2a":
        assert n is not None and n in true_stage_map
        y_wit = y
        shift = tent_T(n, true_stage_map[n], y)
    else:
        assert tag == "2b" and n is not None
        p = midpoint_p(n)
        y_wit = y + delta / 2 if y >= p else y - delta / 2
        assert abs(y_wit - p) >= delta / 2
        lo, hi = interval_I(n)
        assert lo < y_wit < hi
        assert phi(y_wit, true_stage_map) == 0, f"failed zero at y_wit={y_wit}, n={n}, true={true_stage_map}"
        shift = Fraction(0, 1)
    # Check endpoints (approached from inside open interval) and midpoint
    for frac_pos in (Fraction(1, 1000), Fraction(1, 2), Fraction(999, 1000)):
        v = a + frac_pos * (b - a)
        xw = v - shift
        assert x - eps < xw < x + eps
        assert (xw - xc) ** 2 + (y_wit - yc) ** 2 < r * r
        assert f_val(xw, y_wit, true_stage_map) == v


def check_source_verbatim() -> None:
    import os
    cache_path = "tools/.arxiv_cache/eprint/cs_0501024.src"
    if not os.path.exists(cache_path):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return
    with open(cache_path, "rb") as fh:
        tex = gzip.decompress(fh.read()).decode("utf-8", errors="replace")
    assert "Is there a continuous, effectively open but uncomputable real function?" in tex
    assert "allows to restrict research\nto functions with one-dimensional range\non domains of dimension at least two." in tex
    assert "\\textsf{effectively open} if, from" in tex
    assert "f[U]=\\bigcup_{\\ell} \\ball(\\vec y_\\ell,s_\\ell)_{_\\ell}$." in tex


def check_geometry_and_tent() -> None:
    for n in range(1, 9):
        lo, hi = interval_I(n)
        p = midpoint_p(n)
        assert p == (lo + hi) / 2
        assert p - lo == pow2(-n - 2)
        assert hi - p == pow2(-n - 2)
        if n >= 2:
            lo_prev, _ = interval_I(n - 1)
            assert hi == lo_prev
        margin = pow2(-n - 3)
        for s in range(1, 9):
            assert tent_T(n, s, p) == pow2(-n)
            # Vanishes on boundary margins [lo, lo + margin] and [hi - margin, hi]
            for pt in (lo, lo + margin / 2, lo + margin, hi - margin, hi - margin / 2, hi):
                assert tent_T(n, s, pt) == 0
            # Exact slope / Lipschitz check at representative points
            w = pow2(-n - 2 - s)
            L = pow2(2 + s)
            pts = [p - 2 * w, p - w, p - w / 2, p, p + w / 3, p + w, p + 2 * w]
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    assert abs(tent_T(n, s, pts[i]) - tent_T(n, s, pts[j])) <= L * abs(pts[i] - pts[j])
            assert tent_T(n, s, p) - tent_T(n, s, p - w) == L * w
            # 0 <= T <= 2^-n < 2*y on I_n
            for pt in (lo + margin, p - w / 2, p, p + w / 2, hi - margin):
                tv = tent_T(n, s, pt)
                assert 0 <= tv <= pow2(-n) < 2 * pt


def check_soundness_and_late_arrivals() -> None:
    # Test balls covering y < 0, y = 0, y = 2^-n, y = p_n, y = 1/2, y > 1/2
    balls = [
        (Fraction(0, 1), Fraction(0, 1), Fraction(1, 2)),
        (Fraction(1, 3), Fraction(3, 8), Fraction(1, 4)),  # covers I_1, p_1=3/8, 1/2, 1/4
        (Fraction(-1, 5), Fraction(3, 16), Fraction(1, 8)),  # covers I_2, p_2=3/16, 1/4, 1/8
        (Fraction(2, 1), Fraction(1, 2), Fraction(1, 4)),
    ]
    # Grid of rational tuples (x, y, eps, delta)
    for xc, yc, r in balls:
        tuples = []
        for dx in (Fraction(-1, 20), Fraction(0, 1), Fraction(1, 20)):
            for y in (
                yc,
                yc - r / 3,
                yc + r / 3,
                Fraction(0, 1),
                Fraction(1, 4),
                Fraction(1, 2),
                Fraction(3, 8),
                Fraction(3, 16),
                Fraction(3, 32),
            ):
                for eps in (Fraction(1, 40), Fraction(1, 100)):
                    for delta in (Fraction(1, 16), Fraction(1, 40), Fraction(1, 128)):
                        tuples.append((xc + dx, y, eps, delta))
        # Test across ALL 32 subsets K subset {1..5} with adversarial stages!
        for mask in range(32):
            # Adversarial stage assignment: n gets stage s_star + 1 (just after cutoff!)
            base_map = {n: 1 + ((mask + n) % 3) for n in range(1, 6) if (mask >> (n - 1)) & 1}
            for x, y, eps, delta in tuples:
                em = machine_emit(xc, yc, r, x, y, eps, delta, base_map)
                if em is None:
                    continue
                witness_for_emission(xc, yc, r, x, y, eps, delta, em, base_map)
                # Now adversarially delay any n NOT seen by s^* to stage s^* + 1!
                n = classify_y(y)
                if em[2] == "2b" and n is not None:
                    s_star = s_star_of(delta)
                    late_map = dict(base_map)
                    late_map[n] = s_star + 1
                    witness_for_emission(xc, yc, r, x, y, eps, delta, em, late_map)
                    very_late_map = dict(base_map)
                    very_late_map[n] = s_star + 10
                    witness_for_emission(xc, yc, r, x, y, eps, delta, em, very_late_map)
                    absent_map = {k: v for k, v in base_map.items() if k != n}
                    witness_for_emission(xc, yc, r, x, y, eps, delta, em, absent_map)


def check_completeness_witnesses() -> None:
    # Exact constructive completeness check for Subcases C1, C2, C3, C4
    stage_map = {1: 8, 2: 3, 4: 1}  # n=1 arrives late at s_1=8! n=3,5 not in K
    test_points = [
        # (xc, yc, r, x0, y0)
        (Fraction(0, 1), Fraction(0, 1), Fraction(1, 1), Fraction(1, 10), Fraction(-1, 5)),  # C1 y0<0
        (Fraction(0, 1), Fraction(0, 1), Fraction(1, 1), Fraction(1, 10), Fraction(0, 1)),   # C1 y0=0
        (Fraction(0, 1), Fraction(1, 2), Fraction(1, 1), Fraction(1, 10), Fraction(1, 2)),   # C1 y0=1/2
        (Fraction(0, 1), Fraction(1, 2), Fraction(1, 1), Fraction(1, 10), Fraction(3, 4)),   # C1 y0>1/2
        (Fraction(0, 1), Fraction(1, 4), Fraction(1, 2), Fraction(1, 7), Fraction(1, 4)),    # C2 y0=2^-2
        (Fraction(0, 1), Fraction(1, 8), Fraction(1, 2), Fraction(-1, 9), Fraction(1, 8)),   # C2 y0=2^-3
        (Fraction(0, 1), Fraction(3, 32), Fraction(1, 4), Fraction(1, 13), Fraction(3, 32)), # C3 n=3 not in K
        (Fraction(0, 1), Fraction(3, 8), Fraction(1, 4), Fraction(1, 11), Fraction(3, 8)),   # C4 n=1 s_1=8 (p_1)
        (Fraction(0, 1), Fraction(3, 8), Fraction(1, 4), Fraction(1, 11), Fraction(3, 8) + pow2(-12)),  # C4 slope
        (Fraction(0, 1), Fraction(3, 16), Fraction(1, 4), Fraction(-1, 7), Fraction(3, 16)), # C4 n=2 s_2=3
        (Fraction(0, 1), Fraction(3, 64), Fraction(1, 4), Fraction(1, 5), Fraction(3, 64)),  # C4 n=4 s_4=1
    ]
    for xc, yc, r, x0, y0 in test_points:
        z = f_val(x0, y0, stage_map)
        # Find eta > 0 with closed square [x0-eta,x0+eta] x [y0-eta,y0+eta] subset B
        eta = r / 4
        while not rect_in_ball(x0, y0, eta, eta, xc, yc, r):
            eta /= 2
        if y0 <= 0 or y0 >= Fraction(1, 2):
            eps = delta = eta / 3
            x = x0 + eps / 3
            y = y0 - delta / 3 if y0 <= 0 else y0 + delta / 3
        else:
            n = classify_y(y0)
            if n is None:
                eps = delta = eta / 3
                x = x0 + eps / 3
                y = y0
            else:
                lo, hi = interval_I(n)
                eta_p = min(eta, y0 - lo, hi - y0)
                if n not in stage_map:
                    eps = delta = eta_p / 3
                    x = x0 + eps / 3
                    y = y0 + delta / 4
                else:
                    sn = stage_map[n]
                    L = pow2(2 + sn)
                    eps = eta_p / 3
                    delta = min(eta_p / 3, pow2(-sn), eps / (2 * L))
                    x = x0 + eps / 3
                    y = y0 - delta / 2
        em = machine_emit(xc, yc, r, x, y, eps, delta, stage_map)
        assert em is not None, f"missed emission for ({x0}, {y0})"
        a, b, _ = em
        assert a < z < b, f"z={z} not in ({a}, {b}) for ({x0}, {y0})"
        witness_for_emission(xc, yc, r, x, y, eps, delta, em, stage_map)


def check_uncomputability_gap() -> None:
    for mask in range(16):
        smap = {n: 1 + ((mask + n) % 5) for n in range(1, 5) if (mask >> (n - 1)) & 1}
        for n in range(1, 5):
            val = f_val(Fraction(0, 1), midpoint_p(n), smap)
            expected = pow2(-n) if n in smap else Fraction(0, 1)
            assert val == expected
            # Threshold 2^(-n-1) strictly separates in-K from not-in-K
            if n in smap:
                assert val - pow2(-n - 1) == pow2(-n - 1) > 0
            else:
                assert pow2(-n - 1) - val == pow2(-n - 1) > 0


if __name__ == "__main__":
    check_source_verbatim()
    check_geometry_and_tent()
    check_soundness_and_late_arrivals()
    check_completeness_witnesses()
    check_uncomputability_gap()
    print("PASS")
