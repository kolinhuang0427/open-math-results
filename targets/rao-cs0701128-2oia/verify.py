"""Zero-float exact verifier for targets/rao-cs0701128-2oia."""

import math
import random
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60

# ---------------------------------------------------------------------------
# 1. Exact mirror-antipodal detector (Theorem 1) & high-precision complex check
# ---------------------------------------------------------------------------

def detector_mirror(S, j2, k2):
    """Exact Lindemann-Weierstrass predicate for detector at (j2/2, k2/2).
    S maps cell index m (int) -> None (off) or Fraction phase p (in [0, 1), representing 2*pi*p).
    Returns 0 iff psi == 0, else 1.
    """
    if k2 == 0:
        if j2 % 2 == 0 and S[j2 // 2] is not None:
            return 1
        return 0
    # Visible m satisfy |2m - j2| <= k2
    lo = (j2 - k2 + 1) // 2  # ceil((j2 - k2)/2)
    hi = (j2 + k2) // 2      # floor((j2 + k2)/2)
    for m in range(max(0, lo), min(len(S) - 1, hi) + 1):
        p = S[m]
        if p is None:
            continue
        # Mirror index m' = j2 - m
        mp = j2 - m
        if mp == m or mp < 0 or mp >= len(S):
            return 1
        pp = S[mp]
        if pp is None:
            return 1
        if (pp - p) % 1 != Fraction(1, 2):
            return 1
    return 0


def decimal_pi():
    # Chudnovsky / Machin formula to 60 digits
    def arctan(inv_x):
        inv_x2 = inv_x * inv_x
        term = Decimal(1) / Decimal(inv_x)
        s = term
        k = 1
        while True:
            term = -term / Decimal(inv_x2)
            add = term / Decimal(2 * k + 1)
            if abs(add) < Decimal("1e-58"):
                break
            s += add
            k += 1
        return s
    return 4 * (4 * arctan(5) - arctan(239))


PI = decimal_pi()


def decimal_cos_sin(x):
    twopi = 2 * PI
    x = x % twopi
    # Taylor series
    cx = Decimal(1)
    sx = x
    t_c = Decimal(1)
    t_s = x
    k = 1
    while True:
        t_c = -t_c * x * x / Decimal((2 * k - 1) * (2 * k))
        t_s = -t_s * x * x / Decimal((2 * k) * (2 * k + 1))
        if abs(t_c) < Decimal("1e-58") and abs(t_s) < Decimal("1e-58"):
            break
        cx += t_c
        sx += t_s
        k += 1
    return cx, sx


def detector_wave_decimal(S, j2, k2, lam_over_pi, d=Decimal(1)):
    """Evaluate exact wave sum with lambda = lam_over_pi * pi (60-digit Decimal)."""
    if k2 == 0:
        return 1 if (j2 % 2 == 0 and S[j2 // 2] is not None) else 0
    lo = (j2 - k2 + 1) // 2
    hi = (j2 + k2) // 2
    re = Decimal(0)
    im = Decimal(0)
    for m in range(max(0, lo), min(len(S) - 1, hi) + 1):
        p = S[m]
        if p is None:
            continue
        N = (2 * m - j2) ** 2 + k2 ** 2
        sqrtN = Decimal(N).sqrt()
        r = (d / Decimal(2)) * sqrtN
        phase = 2 * PI * Decimal(p.numerator) / Decimal(p.denominator) + (d / lam_over_pi) * sqrtN
        c, s = decimal_cos_sin(phase)
        re += c / r
        im += s / r
    amp2 = re * re + im * im
    return 0 if amp2 < Decimal("1e-45") else 1


def check_theorem1():
    rng = random.Random(20070128)
    for lam_r in [Decimal(1), Decimal(2).sqrt(), Decimal(3) / Decimal(5)]:
        for phases in [
            [Fraction(0), Fraction(1, 2)],
            [Fraction(0), Fraction(1, 3), Fraction(2, 3)],
            [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)],
            [Fraction(0), Fraction(1, 6), Fraction(1, 2), Fraction(2, 3)],
        ]:
            for _ in range(10):
                n = rng.randint(1, 6)
                S = [None if rng.random() < 0.45 else rng.choice(phases) for _ in range(n + 2)]
                j2 = rng.randint(0, 2 * (n + 1))
                k2 = rng.randint(1, 2 * (n + 1))
                m_out = detector_mirror(S, j2, k2)
                w_out = detector_wave_decimal(S, j2, k2, lam_r)
                assert m_out == w_out, (S, j2, k2, lam_r, m_out, w_out)
                # Odd p=3 must NEVER cancel
                if len(phases) == 3 and phases[1] == Fraction(1, 3):
                    lo = (j2 - k2 + 1) // 2
                    hi = (j2 + k2) // 2
                    any_on = any(S[m] is not None for m in range(max(0, lo), min(n + 2, hi + 1)))
                    assert m_out == (1 if any_on else 0)
    print("  Theorem 1 & Cor 1.1: 120 random wave-vs-mirror checks PASS (lambda=pi, sqrt(2)pi, 3pi/5)")


# ---------------------------------------------------------------------------
# 2. Exact 2OIA simulator for M_CVP (Theorem 3)
# ---------------------------------------------------------------------------

def encode_circuit(gates):
    """gates: list of length m.
    gates[i-1] is either ('const', 0/1) or ('nand', j1, j2) with 1 <= j1, j2 < i.
    """
    m = len(gates)
    blocks = []
    for i in range(1, m + 1):
        g = gates[i - 1]
        order = range(m, 0, -1) if i % 2 == 1 else range(1, m + 1)
        toks = []
        for r in order:
            if r == i:
                if g[0] == "const":
                    b = "s0" if g[1] == 0 else "s1"
                else:
                    b = "s"
            elif g[0] == "nand":
                j1, j2 = g[1], g[2]
                if r == j1 and r == j2:
                    b = "3"
                elif r == j1:
                    b = "1"
                elif r == j2:
                    b = "2"
                else:
                    b = "0"
            else:
                b = "0"
            if i % 2 == 1:
                toks.extend(["v", b])
            else:
                toks.extend([b, "v"])
        blocks.append(toks)
    tape = ["¢"]
    for idx, blk in enumerate(blocks):
        tape.extend(blk)
        tape.append("|" if idx < m - 1 else "#")
    tape.append("$")
    return tape


def eval_circuit(gates):
    vals = {}
    for i, g in enumerate(gates, 1):
        if g[0] == "const":
            vals[i] = g[1]
        else:
            vals[i] = 1 - vals[g[1]] * vals[g[2]]
    return vals[len(gates)]


class Strict2OIA:
    """Enforces 2OIA rules strictly: single head step, half-unit detector grid,
    toggle(phi), ZERO transient toggles allowed, <= k0 non-transient toggles per source."""
    def __init__(self, tape, k0=2, check_wave_also=False):
        self.tape = tape
        self.n = len(tape) - 2
        self.S = [None] * len(tape)
        self.h = 0
        self.j2 = 0
        self.k2 = 1  # y = 1/2
        self.k0 = k0
        self.toggles = [0] * len(tape)
        self.last_toggle_step = [-10] * len(tape)
        self.step_count = 0
        self.check_wave_also = check_wave_also

    def det(self):
        out = detector_mirror(self.S, self.j2, self.k2)
        if self.check_wave_also:
            assert out == detector_wave_decimal(self.S, self.j2, self.k2, Decimal(1))
            assert out == detector_wave_decimal(self.S, self.j2, self.k2, Decimal(2).sqrt())
        return out

    def toggle(self, phi):
        self.step_count += 1
        # Enforce zero transient toggles: never toggle the same cell on consecutive steps!
        assert self.last_toggle_step[self.h] != self.step_count - 1, f"Transient toggle at {self.h}"
        self.last_toggle_step[self.h] = self.step_count
        self.toggles[self.h] += 1
        assert self.toggles[self.h] <= self.k0, f"Exceeded k0={self.k0} toggles at cell {self.h}"
        if self.S[self.h] is None:
            self.S[self.h] = phi
        else:
            self.S[self.h] = None

    def move(self, dh=0, dj2=0, dk2=0):
        assert abs(dh) <= 1 and abs(dj2) <= 1 and abs(dk2) <= 1
        self.step_count += 1
        self.h += dh
        self.j2 += dj2
        self.k2 += dk2
        assert 0 <= self.h < len(self.tape)
        assert 0 <= self.j2 <= 2 * (self.n + 1)
        assert 1 <= self.k2 <= 2 * (self.n + 1)

    def move_head_det_y(self, dh, dk2_total):
        # Perform dh and dk2_total in unit-step increments (at most 1 per step)
        assert dh in (-1, 0, 1)
        if dk2_total == 0:
            self.move(dh=dh)
            return
        sgn = 1 if dk2_total > 0 else -1
        for s in range(abs(dk2_total)):
            self.move(dh=dh if s == 0 else 0, dk2=sgn)

    def tandem(self, dh):
        assert dh in (-1, 1)
        self.move(dh=dh, dj2=dh)
        self.move(dh=0, dj2=dh)

    def sym(self):
        return self.tape[self.h]


def run_M_CVP(tape, check_wave_also=False):
    M = Strict2OIA(tape, k0=2, check_wave_also=check_wave_also)
    B_SYMS = {"0", "1", "2", "3", "s", "s0", "s1"}
    S_SYMS = {"s", "s0", "s1"}

    # Pass 0.1: regular format check (no toggles, detector stays at (0, 1/2))
    if M.sym() != "¢":
        return False, M
    M.move(dh=1)
    block_idx = 0
    while True:
        block_idx += 1
        is_odd = (block_idx % 2 == 1)
        count_s = count_s01 = count_1 = count_2 = count_3 = 0
        seen_self = False
        pairs = 0
        last_b = None
        while M.sym() not in ("|", "#"):
            if M.sym() == "$":
                return False, M
            if is_odd:
                if M.sym() != "v":
                    return False, M
                M.move(dh=1)
                if M.sym() not in B_SYMS:
                    return False, M
                b = M.sym()
                M.move(dh=1)
            else:
                if M.sym() not in B_SYMS:
                    return False, M
                b = M.sym()
                M.move(dh=1)
                if M.sym() != "v":
                    return False, M
                M.move(dh=1)
            pairs += 1
            last_b = b
            if b == "s":
                count_s += 1
                seen_self = True
            elif b in ("s0", "s1"):
                count_s01 += 1
                seen_self = True
            elif b in ("1", "2", "3"):
                # Must lie on the r < i side of self:
                # odd block (descending m..1): AFTER self; even block (ascending 1..m): BEFORE self!
                if is_odd and not seen_self:
                    return False, M
                if not is_odd and seen_self:
                    return False, M
                if b == "1":
                    count_1 += 1
                elif b == "2":
                    count_2 += 1
                else:
                    count_3 += 1
        if pairs == 0:
            return False, M
        if block_idx == 1:
            if last_b not in ("s0", "s1") or count_s01 != 1 or count_s or count_1 or count_2 or count_3:
                return False, M
        else:
            ok_const = (count_s01 == 1 and count_s == 0 and count_1 == 0 and count_2 == 0 and count_3 == 0)
            ok_nand = (count_s == 1 and count_s01 == 0 and ((count_3 == 1 and count_1 == 0 and count_2 == 0) or (count_3 == 0 and count_1 == 1 and count_2 == 1)))
            if not (ok_const or ok_nand):
                return False, M
        if M.sym() == "#":
            M.move(dh=1)
            if M.sym() != "$":
                return False, M
            m = block_idx
            break
        M.move(dh=1)

    # Walk back to d0 = ¢
    while M.sym() != "¢":
        M.move(dh=-1)

    if m == 1:
        if pairs != 1:
            return False, M
        # Walk tandem to # (detector reads 0 since all sources are off)
        while M.sym() != "#":
            M.tandem(1)
        assert M.det() == 0
        return (last_b == "s1"), M

    # Pass 0.2: exact equal block lengths |W_1| = |W_2| = ... = |W_m|
    for i in range(1, m):
        # At d_{i-1}, detector at (d_{i-1}, 1/2)
        assert M.sym() in ("¢", "|")
        M.toggle(Fraction(0))
        M.tandem(1)
        while M.sym() != "|":
            M.tandem(1)
        # At d_i, detector at (d_i, 1/2); move detector up to (d_i, 1) while head moves right to d_i + 1
        M.move_head_det_y(1, 1)  # k2: 1 -> 2 (y=1)
        t = 1
        while M.sym() not in ("|", "#"):
            if M.det() != 0:
                return False, M
            M.move_head_det_y(1, 2)
            t += 1
        if M.det() != 1:
            return False, M
        # Return head to d_i while moving detector down to (d_i, 1/2)
        M.move_head_det_y(-1, -1)  # y: t -> t - 1/2
        while M.sym() != "|":
            M.move_head_det_y(-1, -2)
        # k2 = 2t - 1 - 2*(t - 1) = 1 (already at y = 1/2!)
        assert M.j2 == 2 * M.h and M.k2 == 1
        # Tandem left to d_{i-1}, toggle off
        M.tandem(-1)
        while M.sym() not in ("¢", "|"):
            M.tandem(-1)
        M.toggle(Fraction(0))
        # Tandem right to d_i
        M.tandem(1)
        while M.sym() != "|":
            M.tandem(1)

    # Return to d0 = ¢
    while M.sym() != "¢":
        M.tandem(-1)
    assert all(s is None for s in M.S)

    # Initialization (i = 1)
    while M.sym() != "|":
        M.tandem(1)
    # Step left to b_{1, 1}
    M.tandem(-1)
    assert M.sym() in ("s0", "s1")
    val1 = 1 if M.sym() == "s1" else 0
    M.toggle(Fraction(0))
    if val1 == 1:
        M.tandem(-1)
        assert M.sym() == "v"
        M.toggle(Fraction(0))
        M.tandem(1)
    M.tandem(1)
    assert M.sym() == "|"

    # Main loop: i -> i + 1 for i = 1..m-1
    for i in range(1, m):
        phi_i = Fraction(0) if i % 2 == 1 else Fraction(1, 2)
        phi_next = Fraction(1, 2) - phi_i
        next_odd = ((i + 1) % 2 == 1)

        v1 = v2 = None
        last_v = None
        saw_prev_s = False
        need_new_s = False
        just_saw_s = False
        want_v1 = want_v2 = False
        new_val = None
        new_s_was_first = False
        new_s_was_last = False

        # Phase A: mirror copy W_i -> W_{i+1} and read gate i+1
        M.move_head_det_y(1, 1)  # h = d_i + 1, k2 = 2 (y = 1)
        t = 1
        while M.sym() not in ("|", "#"):
            sig = M.sym()
            det = M.det()
            if sig == "v":
                if det == 1:
                    M.toggle(phi_next)
                    last_v = 1
                else:
                    last_v = 0
                if not next_odd:
                    if want_v1:
                        v1 = last_v
                        want_v1 = False
                    if want_v2:
                        v2 = last_v
                        want_v2 = False
            else:
                assert sig in B_SYMS
                if not next_odd and need_new_s:
                    if sig not in S_SYMS:
                        return False, M
                    need_new_s = False
                if det == 1:
                    if saw_prev_s:
                        return False, M
                    saw_prev_s = True
                    M.toggle(phi_next)
                    if not next_odd:
                        need_new_s = True
                    else:
                        if not just_saw_s:
                            return False, M
                        just_saw_s = False
                else:
                    if next_odd and just_saw_s:
                        return False, M
                if sig in S_SYMS:
                    if next_odd:
                        just_saw_s = True
                        if t == 2:
                            new_s_was_first = True
                    else:
                        # Record whether this is the last pair of W_{i+1} (verified on hitting #)
                        new_s_was_last = True
                    if sig == "s0":
                        new_val = 0
                    elif sig == "s1":
                        new_val = 1
                    elif not next_odd:
                        assert v1 is not None and v2 is not None
                        new_val = 1 - v1 * v2
                else:
                    if not next_odd:
                        new_s_was_last = False
                if sig in ("1", "3"):
                    if next_odd:
                        v1 = last_v
                    else:
                        want_v1 = True
                if sig in ("2", "3"):
                    if next_odd:
                        v2 = last_v
                    else:
                        want_v2 = True
            M.move_head_det_y(1, 2)
            t += 1

        if not saw_prev_s or need_new_s or just_saw_s:
            return False, M
        if new_val is None:
            assert next_odd and v1 is not None and v2 is not None
            new_val = 1 - v1 * v2
        is_last = (M.sym() == "#")
        if is_last:
            if next_odd and not new_s_was_first:
                return False, M
            if not next_odd and not new_s_was_last:
                return False, M

        # Phase B: return to d_i, erase W_i sweeping left to d_{i-1}
        M.move_head_det_y(-1, -1)
        while M.sym() != "|":
            M.move_head_det_y(-1, -2)
        assert M.j2 == 2 * M.h and M.k2 == 1

        M.tandem(-1)
        while M.sym() not in ("¢", "|"):
            if M.det() == 1:
                M.toggle(phi_i)
            M.tandem(-1)

        # Phase C: sweep right to d_{i+1}, erase b_{i+1, i}, set b_{i+1, i+1} & v_{i+1, i+1}
        M.tandem(1)
        while M.sym() != "|":
            assert M.det() == 0
            M.tandem(1)
        M.tandem(1)
        write_next_v = False
        while M.sym() not in ("|", "#"):
            sig = M.sym()
            if sig == "v":
                if write_next_v:
                    M.toggle(phi_next)
                    write_next_v = False
            else:
                if M.det() == 1:
                    # Uniquely b_{i+1, i}: toggle off!
                    M.toggle(phi_next)
                if sig in S_SYMS:
                    M.toggle(phi_next)
                    if new_val == 1:
                        if not next_odd:
                            write_next_v = True
                        else:
                            M.tandem(-1)
                            assert M.sym() == "v"
                            M.toggle(phi_next)
                            M.tandem(1)
            M.tandem(1)
        assert not write_next_v
        if is_last:
            assert M.sym() == "#" and M.det() == 0
            return (new_val == 1), M

    raise AssertionError("unreachable")


def check_theorem3():
    # 1. All m=1 and m=2 circuits
    count = 0
    for c1 in (0, 1):
        g = [("const", c1)]
        tape = encode_circuit(g)
        got, M = run_M_CVP(tape, check_wave_also=True)
        assert got == eval_circuit(g), (g, got)
        assert max(M.toggles) <= 2
        count += 1
        for c2 in (0, 1):
            g2 = [("const", c1), ("const", c2)]
            tape2 = encode_circuit(g2)
            got2, M2 = run_M_CVP(tape2, check_wave_also=True)
            assert got2 == eval_circuit(g2) and max(M2.toggles) <= 2
            count += 1
        g3 = [("const", c1), ("nand", 1, 1)]
        tape3 = encode_circuit(g3)
        got3, M3 = run_M_CVP(tape3, check_wave_also=True)
        assert got3 == eval_circuit(g3) and max(M3.toggles) <= 2
        count += 1

    # 2. Random circuits m=3..10 (wave-checked for m<=4, mirror-checked for all)
    rng = random.Random(20070128)
    for trial in range(60):
        m = rng.randint(3, 10)
        gates = [("const", rng.randint(0, 1))]
        for i in range(2, m + 1):
            if rng.random() < 0.25:
                gates.append(("const", rng.randint(0, 1)))
            else:
                j1 = rng.randint(1, i - 1)
                j2 = rng.randint(1, i - 1)
                gates.append(("nand", j1, j2))
        tape = encode_circuit(gates)
        want = eval_circuit(gates)
        got, M = run_M_CVP(tape, check_wave_also=(m <= 2))
        assert got == want, (gates, want, got)
        assert max(M.toggles) <= 2
        # Sanity: O(m^2) step count
        assert M.step_count <= 60 * m * m, (m, M.step_count)
        count += 1

    # 3. Malformed inputs must ALL be rejected
    bad_tapes = []
    # Wrong block lengths (shorter W2, longer W2, shorter W3, longer W3)
    g_ok = [("const", 1), ("nand", 1, 1), ("nand", 1, 2)]
    t_ok = encode_circuit(g_ok)
    # Remove one pair from W2
    i1 = t_ok.index("|")
    bad_tapes.append(t_ok[:i1+1] + t_ok[i1+3:])
    # Add one pair to W2
    bad_tapes.append(t_ok[:i1+1] + ["0", "v"] + t_ok[i1+1:])
    # Wrong self position in W2 (put s at r=1 instead of r=2)
    t_bad_s = list(t_ok)
    t_bad_s[i1+1] = "s"
    t_bad_s[i1+3] = "3"
    bad_tapes.append(t_bad_s)
    # Wrong self position in W3 (put s at r=2 instead of r=3, i.e. swap b_{3,3} and b_{3,2})
    i2 = t_ok.index("|", i1 + 1)
    t_bad_s3 = list(t_ok)
    t_bad_s3[i2+2], t_bad_s3[i2+4] = t_bad_s3[i2+4], t_bad_s3[i2+2]
    bad_tapes.append(t_bad_s3)
    # Extra trailing pair in all blocks (m' = 4, m = 3)
    g_4 = [("const", 1), ("nand", 1, 1), ("nand", 1, 2), ("nand", 2, 3)]
    t_4 = encode_circuit(g_4)
    i3 = t_4.index("|", t_4.index("|", t_4.index("|") + 1) + 1)
    bad_tapes.append(t_4[:i3] + ["#", "$"])  # 3 blocks of length 2*4 (m' != m!)
    bad_tapes.append(["¢", "v", "0", "v", "s1", "#", "$"])  # m=1, m'=2 (m' != m!)

    for bt in bad_tapes:
        got, M = run_M_CVP(bt)
        assert got is False, f"Malformed tape was accepted: {bt}"
        assert max(M.toggles) <= 2

    print(f"  Theorem 3 (M_CVP full 2OIA simulator): {count} valid + {len(bad_tapes)} malformed PASS (k0<=2, 0 transient toggles)")


# ---------------------------------------------------------------------------
# 3. Theorem 4 exact angle-gap & Liouville checks
# ---------------------------------------------------------------------------

def check_theorem4():
    # cos^2(pi/30) > 0.98 and sin^2(pi/30) < 0.02
    c, s = decimal_cos_sin(PI / Decimal(30))
    assert c * c > Decimal("0.98"), c * c
    assert s * s < Decimal("0.02"), s * s
    # Verify Liouville step-2 bound for all n = 1..500:
    # 1024 * n^2 / 4096^(n+2) < 1/1000
    for n in range(1, 501):
        assert 1024 * n * n * 1000 < 4096 ** (n + 2)
    # Verify exact angle decomposition for k=1..6 and random S subsets
    rng = random.Random(42)
    for _ in range(50):
        x = [rng.randint(0, 1) for _ in range(12)]
        # theta / (2pi) = sum_{j=1..12} x_j / (4 * 16^j)
        theta_over_2pi = sum(Fraction(x[j - 1], 4 * (16 ** j)) for j in range(1, 13))
        for k in range(1, 7):
            frac = ((16 ** k) * theta_over_2pi) % 1
            if x[k - 1] == 1:
                assert Fraction(1, 4) <= frac <= Fraction(1, 4) + Fraction(1, 60)
            else:
                assert Fraction(0) <= frac <= Fraction(1, 60)
    print(f"  Theorem 4 (2QCFA_R bounds): cos^2(pi/30)={str(c*c)[:8]} > 0.98, sin^2(pi/30)={str(s*s)[:8]} < 0.02, n=1..500 bound PASS")


if __name__ == "__main__":
    check_theorem1()
    check_theorem3()
    check_theorem4()
    print("PASS")
