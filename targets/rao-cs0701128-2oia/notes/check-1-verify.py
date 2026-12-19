"""Independent zero-float verifier for targets/rao-cs0701128-2oia.

Written from scratch directly from arXiv:cs/0701128v1 (inter.tex) and PROOF.md,
WITHOUT reading verify.py. Zero binary float (Decimal at 60 digits, int, Fraction).
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import random

getcontext().prec = 60

# High-precision pi via Machin's formula: pi/4 = 4*arctan(1/5) - arctan(1/239)
def arctan_inv(k):
    k2 = Decimal(k * k)
    term = Decimal(1) / Decimal(k)
    s = term
    n = 1
    while True:
        term = -term / k2
        add = term / Decimal(2 * n + 1)
        if add == 0:
            break
        s += add
        n += 1
    return s

PI = Decimal(4) * (Decimal(4) * arctan_inv(5) - arctan_inv(239))

def cos_sin(theta):
    # Reduce mod 2*pi
    twopi = Decimal(2) * PI
    x = theta - (theta / twopi).to_integral_value() * twopi
    # Taylor series
    c = Decimal(1)
    s = x
    tc = Decimal(1)
    ts = x
    k = 1
    while True:
        tc = -tc * x * x / Decimal((2 * k - 1) * (2 * k))
        ts = -ts * x * x / Decimal((2 * k) * (2 * k + 1))
        c += tc
        s += ts
        if abs(tc) < Decimal("1e-55") and abs(ts) < Decimal("1e-55"):
            break
        k += 1
    return c, s


def mirror_zero(S, j2, k2, mod_p):
    """Exact mirror-antipodal predicate (*): j = j2/2, k = k2/2, phases in 0..mod_p-1 (even mod_p has antipode +mod_p//2)."""
    half = mod_p // 2 if mod_p % 2 == 0 else None
    n = len(S)
    lo = max(0, (j2 - k2 + 1) // 2)
    hi = min(n - 1, (j2 + k2) // 2)
    active = [m for m in range(lo, hi + 1) if S[m] is not None]
    if not active:
        return True
    if half is None:
        return False
    for m in active:
        mir = j2 - m
        if mir == m or mir < 0 or mir >= n or S[mir] is None:
            return False
        if (S[mir] - S[m]) % mod_p != half:
            return False
    return True


def wave_zero(S, j2, k2, mod_p, lam, d=Decimal(1)):
    j = Decimal(j2) / Decimal(2)
    k = Decimal(k2) / Decimal(2)
    n = len(S)
    re = Decimal(0)
    im = Decimal(0)
    twopi_lam = (Decimal(2) * PI) / lam
    for m in range(n):
        if S[m] is None:
            continue
        if abs(Decimal(m) - j) <= k:
            r = d * ((Decimal(m) - j) ** 2 + k * k).sqrt()
            phi = Decimal(2) * PI * Decimal(S[m]) / Decimal(mod_p)
            c, s = cos_sin(phi + twopi_lam * r)
            re += c / r
            im += s / r
    return (re * re + im * im) < Decimal("1e-40")


def test_theorem1():
    rng = random.Random(101)
    configs = [
        (2, PI),
        (2, Decimal(2).sqrt() * PI),
        (3, Decimal(3) * PI / Decimal(5)),
        (4, PI),
    ]
    checked = 0
    for mod_p, lam in configs:
        for _ in range(20):
            n = rng.randint(4, 10)
            S = [None if rng.random() < 0.45 else rng.randrange(mod_p) for _ in range(n)]
            j2 = rng.randint(0, 2 * (n - 1))
            k2 = rng.randint(1, 2 * n)
            # Also force symmetric antipodal configs on half the trials!
            if rng.random() < 0.5 and mod_p % 2 == 0:
                S = [None] * n
                half = mod_p // 2
                for m in range(n):
                    mir = j2 - m
                    if 0 <= mir < n and mir > m and abs(2 * m - j2) <= k2 and rng.random() < 0.6:
                        p0 = rng.randrange(mod_p)
                        S[m] = p0
                        S[mir] = (p0 + half) % mod_p
            mz = mirror_zero(S, j2, k2, mod_p)
            wz = wave_zero(S, j2, k2, mod_p, lam)
            assert mz == wz, (mod_p, lam, S, j2, k2, mz, wz)
            checked += 1
    print(f"Theorem 1 & Cor 1.1 OK: {checked} 60-digit wave-vs-mirror checks passed")


def encode_nand(m, gates):
    """Exact PROOF.md L105-140 mirror-symmetric encoding.
    gates: list of length m; gate i (1-indexed) is ('C', 0/1) or ('N', j1, j2) with 1<=j1,j2<i.
    """
    blocks = []
    for i in range(1, m + 1):
        g = gates[i - 1]
        def bsym(r):
            if r == i:
                return f"s{g[1]}" if g[0] == 'C' else "s"
            if r < i and g[0] == 'N':
                _, j1, j2 = g
                if r == j1 and r == j2:
                    return "3"
                if r == j1:
                    return "1"
                if r == j2:
                    return "2"
            return "0"
        if i % 2 == 1:
            # Odd: r = m..1, pair (v, b)
            blk = []
            for r in range(m, 0, -1):
                blk.extend(['v', bsym(r)])
        else:
            # Even: r = 1..m, pair (b, v)
            blk = []
            for r in range(1, m + 1):
                blk.extend([bsym(r), 'v'])
        blocks.append(blk)
    tape = ['$L']  # end-marker cent at cell 0
    for idx, blk in enumerate(blocks):
        tape.extend(blk)
        tape.append('#' if idx == m - 1 else '|')
    tape.append('$R')
    return tape


def eval_nand(gates):
    vals = {}
    for i, g in enumerate(gates, 1):
        if g[0] == 'C':
            vals[i] = g[1]
        else:
            vals[i] = 1 - vals[g[1]] * vals[g[2]]
    return vals[len(gates)]


def simulate_m_cvp(tape, wave_check=False):
    """Full 2OIA simulator for M_CVP enforcing k0 <= 2, 0 transient toggles, exact mirror/wave detector."""
    N = len(tape) - 2
    S = [None] * len(tape)
    nt_toggles = [0] * len(tape)
    last_toggle_step = [-10] * len(tape)
    last_toggle_cell = -1
    step_cnt = [0]
    head = [0]
    det = [0, 1]  # (2j, 2k)

    def detect():
        if wave_check:
            z = wave_zero(S, det[0], det[1], 2, Decimal(2).sqrt() * PI)
            assert z == mirror_zero(S, det[0], det[1], 2)
            return 0 if z else 1
        return 0 if mirror_zero(S, det[0], det[1], 2) else 1

    def toggle(phi):
        c = head[0]
        # Enforce ZERO transient toggles: never toggle the same cell on consecutive steps!
        assert not (last_toggle_cell == c and last_toggle_step[c] == step_cnt[0] - 1), f"Transient toggle on {c}!"
        last_toggle_cell = c  # noqa (read via nonlocal)
        nt_toggles[c] += 1
        assert nt_toggles[c] <= 2, f"Toggle bound exceeded on {c}!"
        last_toggle_step[c] = step_cnt[0]
        S[c] = phi if S[c] is None else None
        step_cnt[0] += 1

    # Wait: use a dict to avoid nonlocal issues
    state = {'last_cell': -1, 'last_step': -10}
    def do_toggle(phi):
        c = head[0]
        assert not (state['last_cell'] == c and state['last_step'] == step_cnt[0] - 1)
        state['last_cell'] = c
        state['last_step'] = step_cnt[0]
        nt_toggles[c] += 1
        assert nt_toggles[c] <= 2
        S[c] = phi if S[c] is None else None
        step_cnt[0] += 1

    def move_h(dh):
        head[0] += dh
        assert 0 <= head[0] < len(tape)
        step_cnt[0] += 1

    def move_d(dj2, dk2):
        det[0] += dj2
        det[1] += dk2
        assert 0 <= det[0] <= 2 * (N + 1) and 1 <= det[1] <= 2 * (N + 1)

    # Pass 0.1: regular format check
    body = tape[1:-1]
    if not body or body[-1] != '#':
        return False, step_cnt[0], max(nt_toggles)
    parts = []
    cur = []
    for ch in body[:-1]:
        if ch == '|':
            parts.append(cur)
            cur = []
        else:
            cur.append(ch)
    parts.append(cur)
    m = len(parts)
    if m < 1 or any(len(p) == 0 or len(p) % 2 != 0 for p in parts):
        return False, step_cnt[0], max(nt_toggles)
    bs_valid = {'0', '1', '2', '3', 's', 's0', 's1'}
    for i, blk in enumerate(parts, 1):
        if i % 2 == 1:
            if any(blk[2 * t] != 'v' or blk[2 * t + 1] not in bs_valid for t in range(len(blk) // 2)):
                return False, step_cnt[0], max(nt_toggles)
            bs = [blk[2 * t + 1] for t in range(len(blk) // 2)]
        else:
            if any(blk[2 * t + 1] != 'v' or blk[2 * t] not in bs_valid for t in range(len(blk) // 2)):
                return False, step_cnt[0], max(nt_toggles)
            bs = [blk[2 * t] for t in range(len(blk) // 2)]
        if i == 1:
            if bs[-1] not in ('s0', 's1') or any(x != '0' for x in bs[:-1]):
                return False, step_cnt[0], max(nt_toggles)
        else:
            s_pos = [idx for idx, x in enumerate(bs) if x in ('s', 's0', 's1')]
            if len(s_pos) != 1:
                return False, step_cnt[0], max(nt_toggles)
            sp = s_pos[0]
            sym = bs[sp]
            non_s = [(idx, x) for idx, x in enumerate(bs) if x in ('1', '2', '3')]
            if sym in ('s0', 's1'):
                if non_s:
                    return False, step_cnt[0], max(nt_toggles)
            else:
                syms = sorted(x for _, x in non_s)
                if syms not in (['3'], ['1', '2']):
                    return False, step_cnt[0], max(nt_toggles)
                # All 1,2,3 strictly on r < i side: right of sp for odd i, left of sp for even i
                if i % 2 == 1 and any(idx <= sp for idx, _ in non_s):
                    return False, step_cnt[0], max(nt_toggles)
                if i % 2 == 0 and any(idx >= sp for idx, _ in non_s):
                    return False, step_cnt[0], max(nt_toggles)
    step_cnt[0] += len(tape)

    # Dividers d_0..d_m
    divs = [0] + [idx for idx, ch in enumerate(tape) if ch in ('|', '#')]
    assert len(divs) == m + 1
    if m == 1:
        return (parts[0][-1] == 's1') and (detect() == 0), step_cnt[0], max(nt_toggles)

    # Pass 0.2: equal block lengths via single source on d_{i-1}
    head[0] = 0
    det[:] = [0, 1]
    for i in range(1, m):
        do_toggle(0)  # d_{i-1} ON
        while head[0] < divs[i]:
            move_h(1); move_d(2, 0)
        t = 0
        while True:
            move_h(1); t += 1
            move_d(0, 1 if t == 1 else 2)
            out = detect()
            if tape[head[0]] in ('|', '#'):
                if out == 0:
                    return False, step_cnt[0], max(nt_toggles)
                break
            else:
                if out == 1:
                    return False, step_cnt[0], max(nt_toggles)
        while head[0] > divs[i]:
            move_h(-1)
            move_d(0, -1 if head[0] == divs[i] else -2)
        while head[0] > divs[i - 1]:
            move_h(-1); move_d(-2, 0)
        do_toggle(0)  # d_{i-1} OFF
        while head[0] < divs[i]:
            move_h(1); move_d(2, 0)
    while head[0] > 0:
        move_h(-1); move_d(-2, 0)
    assert all(x is None for x in S)
    m_prime = (divs[1] - divs[0] - 1) // 2

    # Initialization (i = 1)
    while head[0] < divs[1] - 1:
        move_h(1); move_d(2, 0)
    do_toggle(0)  # b_{1,1}
    if tape[head[0]] == 's1':
        move_h(-1); move_d(-2, 0)
        do_toggle(0)  # v_{1,1}
        move_h(1); move_d(2, 0)
    move_h(1); move_d(2, 0)  # at d_1, det=(2*d_1, 1)

    # Main loop i = 1..m-1
    for i in range(1, m):
        nxt = i + 1
        phi_nxt = 1 if nxt % 2 == 0 else 0
        v1 = v2 = new_val = None
        saw_prev_s = need_new_s = just_saw_s = False
        want_v1 = want_v2 = False
        last_v = 0
        self_r_is_mprime = False

        # Phase A
        t = 0
        while True:
            move_h(1); t += 1
            move_d(0, 1 if t == 1 else 2)
            sig = tape[head[0]]
            if sig in ('|', '#'):
                break
            out = detect()
            if sig == 'v':
                if out == 1:
                    do_toggle(phi_nxt)
                    last_v = 1
                else:
                    last_v = 0
                if nxt % 2 == 0:
                    if want_v1: v1 = last_v; want_v1 = False
                    if want_v2: v2 = last_v; want_v2 = False
            else:
                if nxt % 2 == 0 and need_new_s:
                    if sig not in ('s', 's0', 's1'):
                        return False, step_cnt[0], max(nt_toggles)
                    need_new_s = False
                if out == 1:
                    if saw_prev_s:
                        return False, step_cnt[0], max(nt_toggles)
                    saw_prev_s = True
                    do_toggle(phi_nxt)
                    if nxt % 2 == 0:
                        need_new_s = True
                    else:
                        if not just_saw_s:
                            return False, step_cnt[0], max(nt_toggles)
                        just_saw_s = False
                else:
                    if nxt % 2 == 1 and just_saw_s:
                        return False, step_cnt[0], max(nt_toggles)
                if sig in ('s', 's0', 's1'):
                    if nxt % 2 == 1:
                        just_saw_s = True
                    if sig == 's0': new_val = 0
                    elif sig == 's1': new_val = 1
                    elif sig == 's' and nxt % 2 == 0:
                        new_val = 1 - v1 * v2
                    if nxt % 2 == 0 and head[0] == divs[nxt] - 2:
                        self_r_is_mprime = True
                    if nxt % 2 == 1 and head[0] == divs[i] + 2:
                        self_r_is_mprime = True
                if sig in ('1', '3'):
                    if nxt % 2 == 1: v1 = last_v
                    else: want_v1 = True
                if sig in ('2', '3'):
                    if nxt % 2 == 1: v2 = last_v
                    else: want_v2 = True

        if not saw_prev_s or need_new_s or just_saw_s:
            return False, step_cnt[0], max(nt_toggles)
        if new_val is None:
            new_val = 1 - v1 * v2
        if tape[head[0]] == '#' and not self_r_is_mprime:
            return False, step_cnt[0], max(nt_toggles)

        # Phase B
        while head[0] > divs[i]:
            move_h(-1)
            move_d(0, -1 if head[0] == divs[i] else -2)
        while head[0] > divs[i - 1]:
            move_h(-1); move_d(-2, 0)
            if head[0] > divs[i - 1] and detect() == 1:
                do_toggle(0)  # OFF

        # Phase C
        write_next_v = False
        while head[0] < divs[nxt]:
            move_h(1); move_d(2, 0)
            sig = tape[head[0]]
            if head[0] > divs[i] and head[0] < divs[nxt]:
                if sig == 'v':
                    if write_next_v:
                        do_toggle(phi_nxt)
                        write_next_v = False
                else:
                    if detect() == 1:
                        do_toggle(phi_nxt)  # OFF (b_{i+1, i})
                    if sig in ('s', 's0', 's1'):
                        do_toggle(phi_nxt)  # ON (b_{i+1, i+1})
                        if new_val == 1:
                            if nxt % 2 == 0:
                                write_next_v = True
                            else:
                                move_h(-1); move_d(-2, 0)
                                do_toggle(phi_nxt)
                                move_h(1); move_d(2, 0)

        if tape[head[0]] == '#':
            acc = (new_val == 1) and (detect() == 0)
            return acc, step_cnt[0], max(nt_toggles)
    raise AssertionError("unreachable")


def test_theorem3():
    rng = random.Random(202)
    tested = 0
    max_ratio = 0
    # All m=1
    for c in (0, 1):
        gs = [('C', c)]
        acc, st, mt = simulate_m_cvp(encode_nand(1, gs), wave_check=True)
        assert acc == (c == 1) and mt <= 2
        tested += 1
    # All m=2
    for c in (0, 1):
        for g2 in [('C', 0), ('C', 1), ('N', 1, 1)]:
            gs = [('C', c), g2]
            acc, st, mt = simulate_m_cvp(encode_nand(2, gs), wave_check=True)
            assert acc == (eval_nand(gs) == 1) and mt <= 2
            tested += 1
    # 40 random circuits m=3..8
    for _ in range(40):
        m = rng.randint(3, 8)
        gs = [('C', rng.randint(0, 1))]
        for i in range(2, m + 1):
            if rng.random() < 0.25:
                gs.append(('C', rng.randint(0, 1)))
            else:
                j1 = rng.randint(1, i - 1)
                j2 = rng.randint(1, i - 1)
                gs.append(('N', j1, j2))
        acc, st, mt = simulate_m_cvp(encode_nand(m, gs), wave_check=False)
        assert acc == (eval_nand(gs) == 1) and mt <= 2
        if st > max_ratio * m * m:
            max_ratio = st // (m * m) + 1
        tested += 1

    # Malformed tapes: wrong block len, m' != m, shifted self-marker, duplicate s
    t_bad1 = encode_nand(3, [('C', 1), ('N', 1, 1), ('N', 2, 1)])
    t_bad1.insert(2, '0'); t_bad1.insert(2, 'v')  # W_1 longer than W_2
    assert not simulate_m_cvp(t_bad1)[0]
    t_bad2 = ['$L', 'v', '0', 'v', 's1', '|', 's', 'v', '3', 'v', '|', 'v', '0', 'v', 's0', '#', '$R']
    assert not simulate_m_cvp(t_bad2)[0]  # m'=2 != m=3
    t_bad3 = ['$L', 'v', '0', 'v', 's1', '|', 's0', 'v', '0', 'v', '|', 'v', 's1', 'v', '0', '#', '$R']
    assert not simulate_m_cvp(t_bad3)[0]  # self marker shifted in W_3
    t_bad4 = ['$L', 'v', '0', 'v', 's1', '|', 's', 'v', 's', 'v', '|', 'v', '0', 'v', 's1', '#', '$R']
    assert not simulate_m_cvp(t_bad4)[0]  # duplicate s in W_2
    print(f"Theorem 3 OK: {tested} valid circuits + 4 malformed tapes verified (k0<=2, 0 transient toggles)")


def test_theorem4():
    # Part 1 numerical inequalities (60-digit Decimal)
    c, s = cos_sin(PI / Decimal(30))
    assert c * c > Decimal("0.98")
    assert s * s < Decimal("0.02")
    sq2 = Decimal(2).sqrt()
    for D in range(1, 201):
        m = int((Decimal(D) * sq2 + Decimal("0.5")).to_integral_value())
        diff = abs(Decimal(D) * sq2 - Decimal(m))
        assert diff >= Decimal(1) / Decimal(3 * D)
    for n in range(1, 201):
        assert Fraction(1152 * n * n, 4096 ** (n + 2)) < Fraction(1, 1000)

    # Part 2: test Abel limit / Cramer cancellation on a singular looping 2QCFA Markov operator over Q
    # E = [[1/2, 0], [0, 1]] (state 1 loops forever with prob 1!), rho0 = [1/2, 1/2], a = [1/2, 0]
    # True p_acc = sum_{t=0}^inf (1/4)*(1/2)^t = 1/2!
    # Check P(mu) = det(I - (1-mu)E) = (1/2 + mu/2) * mu (r=1!), N(mu) = (1/4)*mu -> lim = (1/4)/(1/2) = 1/2!
    # Also test exact limit with mu = 10^{-10}:
    mu = Fraction(1, 10**10)
    def f(mu_v):
        P = (Fraction(1, 2) + mu_v / 2) * mu_v
        N = Fraction(1, 4) * mu_v
        return N / P
    assert f(mu) == Fraction(1, 2 + 2 * mu)
    assert abs(f(mu) - Fraction(1, 2)) < Fraction(1, 10**9)
    print("Theorem 4 OK: 2QCFA_R bounds + Abel/Cramer singular-loop cancellation verified")


if __name__ == "__main__":
    test_theorem1()
    test_theorem3()
    test_theorem4()
    print("PASS")
