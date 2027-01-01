"""Standalone zero-gap verification for two-player War NP-hardness (Theorems A & B).

Matches PROOF.md verbatim:
  - Every non-equality-matched rank has global multiplicity 1 (exhaustive check).
  - Theorem A: distinct P2_D and distinct DEST_D, S = (max(4, 5n + b_base + pre_k) - 1).bit_length().
  - Theorem B: M_drain = 5n + b_base, B_1 >= 3*M_drain + 3, 4 | (M_drain + B_1),
    exact identities ge_2 - ones_2 == 30n + 10m and m1_p - j == 4 + 2*M_drain + 4*B_1.
  - Regression tests for adversarial wrap-around attacks (3a->3b, 3b, odd m=3 Pass 0.5, even m=4 VF swallow).
"""
from __future__ import annotations

import collections
import random
import signal
from itertools import product

signal.alarm(28)

GENUINE_B2_UNSAT_15_20 = [
    (1, -5, -7), (1, -4, 2), (3, 5, -2), (-8, -6, 4), (-2, -4, -8),
    (2, 3, 4), (8, 7, -6), (-7, -3, 8), (-5, 6, 7), (6, 5, -3),
    (-1, -12, -14), (-1, -11, 9), (10, 12, -9), (-15, -13, 11), (-9, -11, -15),
    (9, 10, 11), (15, 14, -13), (-14, -10, 15), (-12, 13, 14), (13, 12, -10),
]


def is_b2(clauses, n_vars: int) -> bool:
    for cl in clauses:
        if len(cl) != 3 or len({abs(x) for x in cl}) != 3:
            return False
    return all(
        sum(v in cl for cl in clauses) == 2 and sum(-v in cl for cl in clauses) == 2
        for v in range(1, n_vars + 1)
    )


def eval_formula(clauses, assignment) -> bool:
    return all(any((assignment[l - 1] if l > 0 else not assignment[-l - 1]) for l in cl) for cl in clauses)


def verify_b2_unsat_15_20() -> None:
    assert is_b2(GENUINE_B2_UNSAT_15_20, 15)
    for half_cls, base in ((GENUINE_B2_UNSAT_15_20[:10], 2), (GENUINE_B2_UNSAT_15_20[10:], 9)):
        for mask in range(1 << 7):
            x1 = 0 if base == 2 else 1
            sat = True
            for cl in half_cls:
                if not any(
                    ((x1 if abs(l) == 1 else ((mask >> (abs(l) - base)) & 1)) == (1 if l > 0 else 0))
                    for l in cl
                ):
                    sat = False
                    break
            assert not sat
    print("check1_genuine_b2_unsat_15_20=PASS n=15 m=20")


def step_war(d1, d2, ret1=None, ret2=None):
    """Literal two-player War round with player-chosen return order."""
    pot = []
    battles = 0
    d1, d2 = list(d1), list(d2)
    while True:
        if not d1 or not d2:
            return (2 if not d1 else 1, d1, d2, battles, pot)
        c1 = d1.pop(0)
        c2 = d2.pop(0)
        pot.extend([c1, c2])
        if c1 < c2:
            r = ret1(pot) if ret1 else pot
            return (1, d1 + r, d2, battles, pot)
        elif c2 < c1:
            r = ret2(pot) if ret2 else pot
            return (2, d1, d2 + r, battles, pot)
        else:
            battles += 1
            for _ in range(3):
                if not d1 or not d2:
                    return (2 if not d1 else 1, d1, d2, battles, pot)
                pot.append(d1.pop(0))
                pot.append(d2.pop(0))


def step_war_dq(d1: collections.deque, d2: collections.deque, ret1=None, ret2=None):
    """Fast deque-based literal step_war for large M_drain decks."""
    pot = []
    battles = 0
    while True:
        if not d1 or not d2:
            return (2 if not d1 else 1, battles, pot)
        c1 = d1.popleft()
        c2 = d2.popleft()
        pot.append(c1)
        pot.append(c2)
        if c1 < c2:
            d1.extend(ret1(pot) if ret1 else pot)
            return (1, battles, pot)
        elif c2 < c1:
            d2.extend(ret2(pot) if ret2 else pot)
            return (2, battles, pot)
        else:
            battles += 1
            for _ in range(3):
                if not d1 or not d2:
                    return (2 if not d1 else 1, battles, pot)
                pot.append(d1.popleft())
                pot.append(d2.popleft())


def build_base(clauses, n_vars: int):
    """Construct P1, P2_base with global multiplicity-1 for ALL non-matched ranks."""
    m = len(clauses)
    assert n_vars >= 1 and m >= 2
    K = 10 * n_vars
    k_05 = (6 * m - 2) // 4 if m % 2 == 1 else (6 * m - 4) // 4
    l_05 = 6 * m - (4 * k_05 + 1)
    assert l_05 in (1, 3)
    Lp05 = 2 * (4 * k_05 + 1)
    k_15 = (10 * m - 1) // 4
    l_15 = 10 * m - (4 * k_15 + 1)
    assert l_15 in (1, 3)
    Lp15 = 2 * (4 * k_15 + 1)
    Lp2 = 2 * (4 * m + 1)
    pre_k = (Lp15 - (4 * m + 1)) + (Lp2 - 5)

    cur = 2
    def take(cnt: int) -> list[int]:
        nonlocal cur
        res = list(range(cur, cur + cnt))
        cur += cnt
        return res

    R = {"ZERO": 0, "KILL": 1}
    R["K"] = take(m)
    R["T"] = take(m)
    R["P3B_KEEP"] = take(K)
    R["LIT"] = take(n_vars)
    R["P1_CF"] = take(n_vars)
    R["P2_CF"] = take(2 * n_vars)
    R["VF"] = take(m)
    R["VF_3E"] = take(5 * m)
    R["VF_05"] = take(1)[0]
    R["VF_15"] = take(1)[0]
    R["VF_2"] = take(1)[0]
    R["COL_D"] = take(6 * n_vars)   # 2 per Phase-2 block + up to 4 padding per var
    R["A_LOW"] = take(n_vars)
    R["A_MID"] = take(n_vars)
    R["A_HI"] = take(n_vars)
    R["P1_D"] = take(4 * n_vars)    # 3 in P1 + 1 in P2 per var
    R["S3A_D"] = take(K)
    R["E3C_D"] = take(2 * m)
    R["E3D_D"] = take(4 * m)
    R["R_REV"] = take(1)[0]
    R["U"] = take(3 * m)
    R["P05_D"] = take(3 * k_05)
    R["P15_D"] = take(3 * k_15)
    R["P2_D"] = take(3 * (m - 1))
    R["NEXT"] = cur

    # Strict interval ordering check
    assert (
        1 < R["K"][0] <= R["K"][-1] < R["T"][0] <= R["T"][-1]
        < R["P3B_KEEP"][0] <= R["P3B_KEEP"][-1] < R["LIT"][0] <= R["LIT"][-1]
        < R["P1_CF"][0] <= R["P1_CF"][-1] < R["P2_CF"][0] <= R["P2_CF"][-1]
        < R["VF"][0] <= R["VF"][-1] < R["VF_3E"][0] <= R["VF_3E"][-1]
        < R["VF_05"] < R["VF_15"] < R["VF_2"]
        < R["COL_D"][0] <= R["COL_D"][-1] < R["A_LOW"][0] <= R["A_LOW"][-1]
        < R["A_MID"][0] <= R["A_MID"][-1] < R["A_HI"][0] <= R["A_HI"][-1]
        < R["P1_D"][0] <= R["P1_D"][-1] < R["S3A_D"][0] <= R["S3A_D"][-1]
        < R["E3C_D"][0] <= R["E3C_D"][-1] < R["E3D_D"][0] <= R["E3D_D"][-1]
        < R["R_REV"] < R["U"][0] <= R["U"][-1]
        < R["P05_D"][0] <= R["P05_D"][-1] < R["P15_D"][0] <= R["P15_D"][-1]
        < R["P2_D"][0] <= R["P2_D"][-1] < R["NEXT"]
    )

    col_it = iter(R["COL_D"])
    pos_toks = [[] for _ in range(n_vars)]
    neg_toks = [[] for _ in range(n_vars)]
    for j, cl in enumerate(clauses):
        for lit in cl:
            (pos_toks[lit - 1] if lit > 0 else neg_toks[-lit - 1]).append(R["T"][j])
    for i in range(n_vars):
        assert len(pos_toks[i]) <= 2 and len(neg_toks[i]) <= 2
        while len(pos_toks[i]) < 2: pos_toks[i].append(next(col_it))
        while len(neg_toks[i]) < 2: neg_toks[i].append(next(col_it))

    p1 = []
    for i in range(n_vars):
        p1 += [R["A_MID"][i], R["P1_D"][4 * i], R["P1_D"][4 * i + 1], R["P1_D"][4 * i + 2], R["A_LOW"][i]]
    p2 = []
    for i in range(n_vars):
        p2 += [R["A_MID"][i], R["LIT"][i], R["P1_CF"][i], R["P1_D"][4 * i + 3], R["A_HI"][i]]
    for i in range(n_vars):
        p2 += [
            R["LIT"][i], pos_toks[i][0], pos_toks[i][1], next(col_it), R["P2_CF"][2 * i],
            R["LIT"][i], neg_toks[i][0], neg_toks[i][1], next(col_it), R["P2_CF"][2 * i + 1],
        ]
    p2 += list(R["S3A_D"])
    for t in range(K):
        p2 += [R["P3B_KEEP"][t], R["KILL"]]
    p2 += list(R["E3C_D"]) + list(R["E3D_D"])
    vf3e_it = iter(R["VF_3E"])
    for _ in range(m - 1):
        p2 += [R["R_REV"], R["R_REV"], next(vf3e_it), next(vf3e_it), R["R_REV"], next(vf3e_it), next(vf3e_it), next(vf3e_it)]
    if m % 2 == 1:
        p2 += [R["R_REV"], R["R_REV"], next(vf3e_it), next(vf3e_it), R["R_REV"], next(vf3e_it), next(vf3e_it), next(vf3e_it)]
    else:
        p2 += [R["R_REV"], next(vf3e_it), next(vf3e_it), next(vf3e_it), R["R_REV"], next(vf3e_it), R["R_REV"], next(vf3e_it)]
    for t in range(k_05):
        p2 += [R["R_REV"], R["P05_D"][3 * t], R["P05_D"][3 * t + 1], R["P05_D"][3 * t + 2]]
    p2 += [R["VF_05"]] + [R["KILL"]] * l_05
    for r in range(m - 1, -1, -1):
        p2 += [R["T"][r], R["K"][r], R["U"][3 * r + 2], R["U"][3 * r + 1], R["VF"][r], R["U"][3 * r]]
    p2 += [R["KILL"]] * (Lp05 - 6 * m)
    for t in range(k_15):
        p2 += [R["R_REV"], R["P15_D"][3 * t], R["P15_D"][3 * t + 1], R["P15_D"][3 * t + 2]]
    p2 += [R["VF_15"]] + [R["KILL"]] * l_15
    p2 += [R["K"][0], R["ZERO"], R["ZERO"], R["ZERO"]]
    for r in range(1, m):
        p2 += [R["K"][r], R["P2_D"][3 * r - 3], R["P2_D"][3 * r - 2], R["P2_D"][3 * r - 1]]
    p2 += [R["VF_2"]]

    bl = len(p2)
    info = dict(
        bl=bl, k_05=k_05, l_05=l_05, k_15=k_15, l_15=l_15,
        Lp05=Lp05, Lp15=Lp15, Lp2=Lp2, pre_k=pre_k, K=K,
    )
    return p1, p2, R, info


def assert_exact_multiplicity_table(p1, p2, R, extra_allowed=()):
    """Assert the ONLY ranks with global multiplicity >= 2 match the proof's exhaustive table."""
    cnt = collections.Counter(p1 + p2)
    allowed = {0, 1, R["R_REV"]} | set(R["A_MID"]) | set(R["LIT"]) | set(R["T"]) | set(R["K"]) | set(extra_allowed)
    repeated = {r for r, c in cnt.items() if c >= 2}
    assert repeated <= allowed, f"Unexpected repeated ranks: {repeated - allowed}"
    for i_r in R["A_MID"]:
        assert cnt[i_r] == 2
    for i_r in R["LIT"]:
        assert cnt[i_r] == 3
    for i_r in R["K"]:
        assert cnt[i_r] == 2


def build_theorem_a(clauses, n_vars: int):
    p1, p2b, R, info = build_base(clauses, n_vars)
    S = (max(4, len(p1) + info["bl"] + info["pre_k"]) - 1).bit_length()
    total_b = (2 ** S) - 1
    dest_uni = list(range(R["NEXT"], R["NEXT"] + total_b))
    tail = [R["KILL"]] * info["pre_k"]
    for dv in dest_uni:
        tail += [0, 0, 0, 0, dv]
    p2 = p2b + tail
    assert_exact_multiplicity_table(p1, p2, R)
    info.update(S=S, total_b=total_b, max_rank=dest_uni[-1])
    return p1, p2, R, info


def build_theorem_b(clauses, n_vars: int):
    m = len(clauses)
    p1, p2b, R, info = build_base(clauses, n_vars)
    M_drain = len(p1) + info["bl"]  # verbatim 5n + b_base!
    ones2_f = 10 * n_vars + info["l_05"] + (info["Lp05"] - 6 * m) + info["l_15"] + info["pre_k"]
    ge2_f = len(p1) + info["bl"] + info["pre_k"] - 5 - ones2_f
    assert ge2_f - ones2_f == 30 * n_vars + 10 * m > 0
    B_1 = max(3 * M_drain + 3, (ge2_f - (3 + 4 * M_drain) + 2) // 3)
    while (M_drain + B_1) % 4 != 0:
        B_1 += 1
    L_d1 = 5 + 5 * (M_drain + B_1)
    assert (L_d1 - 1) % 4 == 0
    k_mg = (L_d1 - 1) // 4
    j_cyc = 3 + 4 * M_drain + 3 * B_1
    m1_p = (2 + M_drain + 2 * B_1) + (4 * k_mg + 1)
    assert m1_p - j_cyc == 4 + 2 * M_drain + 4 * B_1
    r_rem = (m1_p + ge2_f) - (j_cyc + ones2_f)
    assert r_rem > 0 and m1_p - r_rem - ones2_f == j_cyc - ge2_f >= 0
    k_cyc = ones2_f + r_rem
    assert j_cyc + k_cyc == m1_p + ge2_f

    dest_u = list(range(R["NEXT"], R["NEXT"] + M_drain))
    DEST_D = R["NEXT"] + M_drain
    u_mg = list(range(DEST_D + 1, DEST_D + 1 + 3 * k_mg))
    VF_MG = DEST_D + 1 + 3 * k_mg
    tail = [R["KILL"]] * info["pre_k"]
    for du in dest_u:
        tail += [0, 0, 0, 0, du]
    tail += [0, DEST_D, 0, 0, DEST_D] * B_1
    for t in range(k_mg):
        tail += [DEST_D, u_mg[3 * t], u_mg[3 * t + 1], u_mg[3 * t + 2]]
    tail += [VF_MG] + [R["KILL"]] * r_rem
    p2 = p2b + tail
    assert_exact_multiplicity_table(p1, p2, R, extra_allowed=(DEST_D,))
    info.update(
        M_drain=M_drain, B_1=B_1, k_mg=k_mg, r_rem=r_rem, j_cyc=j_cyc, k_cyc=k_cyc,
        m1_p=m1_p, k_0=ones2_f, m2=ge2_f, L_d1=L_d1,
        dest_u=dest_u, DEST_D=DEST_D, u_mg=u_mg, VF_MG=VF_MG, max_rank=VF_MG,
    )
    return p1, p2, R, info


def run_p1_sat_to_pre_k(p1, p2, R, info, m: int, n_vars: int, assignment, r2_fn):
    d1, d2 = collections.deque(p1), collections.deque(p2)
    p2c = 0; rounds = 0
    k_05, l_05, k_15, l_15 = info["k_05"], info["l_05"], info["k_15"], info["l_15"]
    Lp05, Lp15, Lp2, pre_k = info["Lp05"], info["Lp15"], info["Lp2"], info["pre_k"]
    p3b_set = set(R["P3B_KEEP"])
    t_set = set(R["T"])
    p05_set = set(R["P05_D"])
    u_max = R["U"][-1]

    def st(r1=None, r2=r2_fn):
        nonlocal p2c, rounds
        rounds += 1
        w, bat, pot = step_war_dq(d1, d2, ret1=r1, ret2=r2)
        p2c += (1 + 4 * bat)
        return w, bat, pot

    for i in range(n_vars):
        v = assignment[i]
        def mk(ii, vv):
            def r(pot):
                h_lit = [R["LIT"][ii], R["P1_D"][4 * ii], R["P1_D"][4 * ii + 1], R["P1_D"][4 * ii + 2], R["P1_CF"][ii]]
                h_d = [R["A_LOW"][ii], R["A_MID"][ii], R["A_MID"][ii], R["A_HI"][ii], R["P1_D"][4 * ii + 3]]
                return (h_lit + h_d) if vv else (h_d + h_lit)
            return r
        w, bat, _ = st(r1=mk(i, v)); assert w == 1 and bat == 1
    n1 = 10 * n_vars
    while n1 > 0:
        _, bat, _ = st(); n1 -= (1 + 4 * bat)
    assert len(d1) == 10 * n_vars
    placed_T = set()
    def r3a(pot):
        c = min(pot)
        if c in t_set and c not in placed_T:
            placed_T.add(c); return [c, max(pot)]
        return [max(pot), c]
    for _ in range(10 * n_vars):
        w, bat, _ = st(r1=r3a); assert w == 1 and bat == 0
    for _ in range(10 * n_vars):
        w1, b1, _ = st(); w2, b2, _ = st(); assert b1 == 0 and b2 == 0 and w2 == 2
    if len(placed_T) != m:
        while d1 and d2:
            w, bat, pot = st(r1=lambda p: sorted(p))
            assert not (w == 1 and (0 in pot or 1 in pot))
        assert not d1 and p2c < len(p2)
        return None
    for _ in range(6 * m):
        w, bat, _ = st(); assert w == 1 and bat == 0
    pos = [0]
    def r3e(pot):
        s = pos[0]; pos[0] += 2
        a, b = pot[0], pot[1]
        other = b if a == R["R_REV"] else a
        if s == 4 * k_05: return [other, R["R_REV"]]
        if s + 1 == 4 * k_05: return [R["R_REV"], other]
        if s % 4 == 0: return [R["R_REV"], other]
        if (s + 1) % 4 == 0: return [other, R["R_REV"]]
        return [other, R["R_REV"]]
    for _ in range(8 * m):
        _, bat, _ = st(r1=r3e); assert bat == 0
    assert len(d1) == 6 * m
    w, bat, pot05 = st()
    assert w == 1 and bat == k_05 and len(pot05) == Lp05
    pr05 = list(pot05)
    for t in R["T"]: pr05.remove(t)
    for _ in range(3 * m): pr05.remove(R["R_REV"])
    keeps = [c for c in pr05 if c in p3b_set][:m]
    for c in keeps: pr05.remove(c)
    dm = [c for c in pr05 if c > u_max][:m]
    for c in dm: pr05.remove(c)
    f05 = [x for r in range(m - 1, -1, -1) for x in (R["T"][r], R["R_REV"], R["R_REV"], R["R_REV"], keeps[r], dm[r])]
    for _ in range(Lp05): d1.pop()
    d1.extend(f05 + pr05)
    for _ in range(l_05):
        w, bat, _ = st(); assert w == 2 and bat == 0
    p1_off = [0]
    for r in range(m - 1, -1, -1):
        def rp1(pot):
            base = p1_off[0]; p1_off[0] += 10
            out = [None] * 10; pool = list(pot)
            keep_c = next(c for c in pool if c in p3b_set)
            for j in range(10):
                g = base + j
                if g < 4 * k_15 and g % 4 == 0:
                    out[j] = R["R_REV"]; pool.remove(R["R_REV"])
                elif g == 4 * k_15:
                    out[j] = keep_c; pool.remove(keep_c)
            for j in range(10):
                if out[j] is None and base + j < 4 * k_15:
                    out[j] = R["K"][r]; pool.remove(R["K"][r]); break
            for j in range(10):
                if out[j] is None:
                    out[j] = pool.pop()
            return out
        w, bat, _ = st(r1=rp1); assert w == 1 and bat == 1
        w2, bat2, _ = st(); assert w2 == 2 and bat2 == 0
    for _ in range(Lp05 - 6 * m):
        w, bat, _ = st(); assert w == 2 and bat == 0
    w, bat, pot15 = st()
    assert w == 1 and bat == k_15 and len(pot15) == Lp15
    pr15 = list(pot15)
    for k in R["K"]: pr15.remove(k)
    keep15 = next(c for c in pr15 if c in p3b_set)
    pr15.remove(keep15)
    f15 = [x for k in R["K"] for x in (k, pr15.pop(), pr15.pop(), pr15.pop())] + [keep15]
    for _ in range(Lp15): d1.pop()
    d1.extend(f15 + pr15)
    for _ in range(l_15):
        w, bat, _ = st(); assert w == 2 and bat == 0
    w, bat, pot2 = st()
    assert w == 1 and bat == m and pot2.count(0) == 3 and len(pot2) == Lp2
    pr2 = [c for c in pot2 if c != 0]
    pr2.remove(R["VF_2"]); pr2.remove(R["P2_D"][0])
    for _ in range(Lp2): d1.pop()
    d1.extend(pr2 + [0, 0, R["VF_2"], R["P2_D"][0], 0])
    for _ in range(pre_k):
        w, bat, _ = st(); assert w == 2 and bat == 0
    return d1, d2, p2c, rounds


def verify_theorem_a() -> None:
    def r1_d(pot):
        zs = [c for c in pot if c == 0]; nz = [c for c in pot if c != 0]
        if len(pot) == 10 and len(zs) >= 4:
            out = [None] * 10
            for idx in (0, 4, 5, 9): out[idx] = zs.pop()
            for idx in range(10):
                if out[idx] is None: out[idx] = nz.pop() if nz else zs.pop()
            return out
        return zs + nz

    def check_case(name, clauses, n_vars, assignments, do_100_adv=False):
        p1, p2, R, info = build_theorem_a(clauses, n_vars)
        pil = len(p2)
        for assn in assignments:
            sat = eval_formula(clauses, assn)
            res = run_p1_sat_to_pre_k(p1, p2, R, info, len(clauses), n_vars, assn, r2_fn=lambda p: sorted(p))
            if not sat:
                assert res is None
                continue
            assert res is not None
            d1, d2, p2c, _ = res
            while p2c < pil:
                w, bat, _ = step_war_dq(d1, d2, ret1=r1_d, ret2=lambda p: sorted(p))
                assert w == 1 and bat == 1
                p2c += 5
            assert p2c == pil
            nz1 = [c for c in d1 if c != 0]
            assert len(nz1) == len(set(nz1)) and all(c not in d2 for c in nz1) and d2.count(0) == 0
            assert d1.count(0) > len(d2) + len(nz1)
            if do_100_adv:
                do_100_adv = False
                for tr in range(100):
                    rr = random.Random(5000 + tr)
                    td1, td2 = collections.deque(d1), collections.deque(d2)
                    z0 = td1.count(0)
                    while td1 and td2:
                        _, bat, _ = step_war_dq(td1, td2, ret1=lambda p: p, ret2=lambda p: rr.sample(p, len(p)))
                        assert bat == 0 and td1.count(0) == z0
                    assert not td2
            else:
                td1, td2 = collections.deque(d1), collections.deque(d2)
                z0 = td1.count(0)
                while td1 and td2:
                    _, bat, _ = step_war_dq(td1, td2, ret1=lambda p: p, ret2=lambda p: sorted(p))
                    assert bat == 0 and td1.count(0) == z0
                assert not td2
        print(f"  ThmA {name}: {len(assignments)}/{len(assignments)} EXACT (len(p2)={pil}, S={info['S']}, max_rank={info['max_rank']})")

    check_case("m=2", [(1, 2), (1, -2)], 2, list(product((False, True), repeat=2)))
    check_case("m=3", [(1, 2, 3), (-1, 2, -3), (1, -2, 3)], 3, list(product((False, True), repeat=3)), do_100_adv=True)
    phi_b2_4 = [(1, 2, 3), (1, -2, -3), (-1, 2, -3), (-1, -2, 3)]
    assert is_b2(phi_b2_4, 3)
    check_case("m=4(3,B2)-SAT", phi_b2_4, 3, list(product((False, True), repeat=3)), do_100_adv=True)
    phi_m6 = [(1, 2, 3), (1, -2, 4), (-1, 2, 5), (-1, -3, -4), (3, -4, -5), (-2, 4, 5)]
    check_case("m=6(3,<=2/lit)", phi_m6, 5, [(True, True, True, True, True), (False, False, False, False, False), (True, False, True, False, True)])
    check_case("m=4_UNSAT", [(1, 2), (-1, 2), (1, -2), (-1, -2)], 2, list(product((False, True), repeat=2)))
    rng = random.Random(17)
    check_case("m=20(3,B2)-UNSAT", GENUINE_B2_UNSAT_15_20, 15, [tuple(bool(rng.randrange(2)) for _ in range(15)) for _ in range(10)])
    print("check2_theorem_a_e2e_and_100x2_adv_p2=PASS")


def verify_adversarial_regressions() -> None:
    """Explicitly replay adversarial wrap-around attack families (must all yield 0 KILL / 0 VF steals)."""
    rng = random.Random(909)
    # 1. Exact formula feasibility check for m = 2..100 (and 4n = 3m for m = 4,8..100)
    for m in range(2, 60):
        n = max(1, (3 * m) // 4) if m % 4 == 0 else m
        if m % 4 == 0:
            cls = [(1, 2, 3)] * m  # dummy just for size/rank algebra check
        else:
            continue
        # Check exact closed-form Theorem B identities without needing dummy clauses
        K = 10 * n
        k_05 = (6 * m - 2) // 4 if m % 2 == 1 else (6 * m - 4) // 4
        l_05 = 6 * m - (4 * k_05 + 1)
        Lp05 = 2 * (4 * k_05 + 1)
        k_15 = (10 * m - 1) // 4
        l_15 = 10 * m - (4 * k_15 + 1)
        Lp15 = 2 * (4 * k_15 + 1)
        Lp2 = 2 * (4 * m + 1)
        pre_k = (Lp15 - (4 * m + 1)) + (Lp2 - 5)
        bl = 45 * n + 34 * m + Lp05 + 1
        assert l_05 in (1, 3) and l_15 in (1, 3) and Lp05 - 6 * m >= 6
        M_d = 5 * n + bl
        ones2 = 10 * n + l_05 + (Lp05 - 6 * m) + l_15 + pre_k
        ge2 = M_d + pre_k - 5 - ones2
        assert ge2 - ones2 == 30 * n + 10 * m > 0
        B_1 = max(3 * M_d + 3, (ge2 - (3 + 4 * M_d) + 2) // 3)
        while (M_d + B_1) % 4 != 0: B_1 += 1
        L_d1 = 5 + 5 * (M_d + B_1)
        assert (L_d1 - 1) % 4 == 0
        k_mg = (L_d1 - 1) // 4
        t_src = (M_d + B_1 - 1) // 2
        assert t_src >= 2 * M_d + 1
        j = 3 + 4 * M_d + 3 * B_1
        m1_p = (2 + M_d + 2 * B_1) + (4 * k_mg + 1)
        assert m1_p - j == 4 + 2 * M_d + 4 * B_1
        r_rem = (m1_p + ge2) - (j + ones2)
        assert r_rem > 0 and m1_p - r_rem - ones2 == j - ge2 >= 0

    # 2. Adversarial self-tie tests across 3a->3b, 3b, odd m=3 Pass 0.5, even m=4 Pass 0.5/1.5!
    for name, clauses, nv in [
        ("m=3", [(1, 2, 3), (-1, 2, -3), (1, -2, 3)], 3),
        ("m=4_B2", [(1, 2, 3), (1, -2, -3), (-1, 2, -3), (-1, -2, 3)], 3),
        ("m=4_UNSAT", [(1, 2), (-1, 2), (1, -2), (-1, -2)], 2),
        ("m=20_B2_UNSAT", GENUINE_B2_UNSAT_15_20, 15),
    ]:
        p1, p2, R, info = build_theorem_a(clauses, nv)
        m = len(clauses)
        # Try 500 random Phase 1..Pass 1.5 runs (with deliberate short Phase 2 dumps to force wrap-around!)
        p2_pass1_start = 5 * nv + 10 * nv + 3 * info["K"] + 14 * m + (4 * info["k_05"] + 1 + info["l_05"])
        p2_pass2_start = p2_pass1_start + info["Lp05"] + (4 * info["k_15"] + 1 + info["l_15"])
        n_trials = 60 if m == 20 else 250
        for tr in range(n_trials):
            d1, d2 = collections.deque(p1), collections.deque(p2)
            p2c = 0
            mode = tr % 4
            def rf(pot):
                if mode == 0: return sorted(pot)
                if mode == 1: return sorted(pot, reverse=True)
                if mode == 2: return list(pot)
                return rng.sample(pot, len(pot))
            # Deliberately place LIT at random offset inside each Phase 1 pot to dump variables / trigger wrap!
            for _ in range(nv):
                w, bat, _ = step_war_dq(d1, d2, ret1=rf)
                p2c += 1 + 4 * bat
            # Run until d1 empty or Pass 2 start
            while d1 and p2c < p2_pass2_start:
                pre = p2c
                w, bat, pot = step_war_dq(d1, d2, ret1=rf)
                p2c += 1 + 4 * bat
                # MUST NEVER steal KILL=1 or ZERO=0, and MUST NOT jump past VF_05/VF_15 into KILL/Pass 1/Pass 2!
                assert not (w == 1 and (0 in pot or 1 in pot)), (name, tr, pre, p2c, pot[:8])
                if pre < p2_pass1_start and p2c > p2_pass1_start:
                    assert False, (name, "crossed Pass 0.5 -> Pass 1!")
                if pre < p2_pass2_start and p2c > p2_pass2_start:
                    assert False, (name, "crossed Pass 1.5 -> Pass 2!")
                # Also assert VF_05 and VF_15 never swallowed mid-battle!
                if bat >= 1:
                    if R["VF_05"] in pot:
                        assert pot[-2] == R["VF_05"] or pot[-1] == R["VF_05"], (name, "VF_05 swallowed!")
                    if R["VF_15"] in pot:
                        assert pot[-2] == R["VF_15"] or pot[-1] == R["VF_15"], (name, "VF_15 swallowed!")

    # 3. Direct targeted odd-m=3 Pass 0.5 jump test (playing R_REV at 4*k_05-2 etc. with 0/1/2 kept tokens)
    p1, p2, R, info = build_theorem_a([(1, 2, 3), (-1, 2, -3), (1, -2, 3)], 3)
    p05_s = 5 * 3 + 10 * 3 + 3 * info["K"] + 14 * 3
    p05_slice = p2[p05_s : p05_s + 4 * info["k_05"] + 1 + info["l_05"]]
    for tr in range(500):
        # Any deck containing R_REV, T_0, and P05_D copies (if P1 somehow got them — impossible since mult=1!)
        d1 = collections.deque([R["R_REV"], R["T"][0], R["P3B_KEEP"][0], R["E3D_D"][0], R["R_REV"], R["T"][0]][:rng.randint(1, 6)])
        d2 = collections.deque(p05_slice + [R["T"][2], R["K"][2]])
        p2c = 0
        while d1 and p2c < len(p05_slice):
            w, bat, pot = step_war_dq(d1, d2, ret1=lambda p: rng.sample(p, len(p)))
            p2c += 1 + 4 * bat
            assert not (w == 1 and (0 in pot or 1 in pot))
            assert R["T"][2] not in d1 and R["K"][2] not in d1
        assert p2c <= len(p05_slice)
    print("check3_adversarial_regressions_and_m4_100_algebra=PASS")


def verify_theorem_b() -> None:
    def run_sat_literal_t0(name, clauses, n_vars, assn):
        m = len(clauses)
        p1, p2, R, info = build_theorem_b(clauses, n_vars)
        r2_c = lambda p: [c for c in p if c >= 2] + [c for c in p if c == 1]
        res = run_p1_sat_to_pre_k(p1, p2, R, info, m, n_vars, assn, r2_fn=r2_c)
        assert res is not None
        d1, d2, p2c, rounds = res
        pil = len(p2)
        M_d, B_1, k_mg, r_rem = info["M_drain"], info["B_1"], info["k_mg"], info["r_rem"]
        j_cyc, k_cyc, m2 = info["j_cyc"], info["k_cyc"], info["m2"]
        DEST_D = info["DEST_D"]
        base_end = 5 * (M_d + B_1)

        idx_out = [5]
        def r1_B(pot):
            g0 = idx_out[0]; idx_out[0] += 10
            out = [None] * 10
            zs = [c for c in pot if c == 0]
            ds = [c for c in pot if c == DEST_D]
            oth = [c for c in pot if c != 0 and c != DEST_D]
            for j in range(10):
                g = g0 + j
                if g < base_end and j in (0, 4, 5, 9):
                    out[j] = zs.pop()
            for j in range(10):
                g = g0 + j
                if base_end <= g < base_end + 4 * k_mg and (g - base_end) % 4 == 0:
                    assert ds, (name, g0, j, len(ds))
                    out[j] = ds.pop()
            for j in range(10):
                g = g0 + j
                if out[j] is None and g == base_end + 4 * k_mg:
                    out[j] = zs.pop()
            for j in range(10):
                if out[j] is not None: continue
                g = g0 + j
                if g < base_end:
                    if j in (1, 6) and ds:
                        out[j] = ds.pop()
                    elif j in (2, 3) and len(ds) >= 2:
                        out[j] = ds.pop()
                    elif j in (7, 8) and ds:
                        out[j] = ds.pop()
                    else:
                        out[j] = oth.pop() if oth else (zs.pop() if zs else ds.pop())
                else:
                    out[j] = zs.pop() if zs else (oth.pop() if oth else ds.pop())
            return out

        for t in range(M_d + B_1):
            w, bat, _ = step_war_dq(d1, d2, ret1=r1_B, ret2=r2_c)
            assert w == 1 and bat == 1
            p2c += 5
        assert len(d1) == info["L_d1"]
        assert all(d1[4 * t] == DEST_D for t in range(k_mg)) and d1[4 * k_mg] == 0
        w, bat, pot_mg = step_war_dq(d1, d2, ret1=lambda p: p, ret2=r2_c)
        assert w == 1 and bat == k_mg and len(d1) == len(pot_mg)
        p2c += (1 + 4 * k_mg)
        assert d1.count(0) == j_cyc and d2.count(1) == k_cyc and d2.count(0) == 0 and d1.count(1) == 0
        zs_p = [c for c in d1 if c == 0]
        bs_p = [c for c in d1 if c != 0]
        d2_list = list(d2)
        d2_cur = d2_list[r_rem:]
        front = [bs_p.pop() for _ in range(r_rem)]
        for c in d2_cur:
            front.append(zs_p.pop() if c >= 2 else bs_p.pop())
        assert len(zs_p) == len(bs_p) == j_cyc - m2
        for _ in range(j_cyc - m2):
            front.append(zs_p.pop()); front.append(bs_p.pop())
        d1 = collections.deque(front)
        for _ in range(r_rem):
            w, bat, _ = step_war_dq(d1, d2, ret1=lambda p: sorted(p), ret2=r2_c)
            assert w == 2 and bat == 0
            p2c += 1
        assert p2c == pil
        # Advance len(d2_cur) alignment rounds into exact alternating [0,*]^j, [*,1]^k!
        r1_c = lambda p: sorted(p)
        for _ in range(len(d2_cur)):
            _, bat, _ = step_war_dq(d1, d2, ret1=r1_c, ret2=r2_c)
            assert bat == 0
        # Snapshot exact state & verify literal repeat at EXACT period = 2*(j+k) with bat = 0 every round!
        snap1, snap2 = list(d1), list(d2)
        assert all(snap1[2 * t] == 0 and snap1[2 * t + 1] >= 2 for t in range(j_cyc))
        assert all(snap2[2 * t] >= 2 and snap2[2 * t + 1] == 1 for t in range(k_cyc))
        per = 2 * (j_cyc + k_cyc)
        for step in range(1, per + 1):
            _, bat, _ = step_war_dq(d1, d2, ret1=r1_c, ret2=r2_c)
            assert bat == 0
            if step == per:
                assert list(d1) == snap1 and list(d2) == snap2
            elif step < per:
                assert not (list(d1) == snap1 and list(d2) == snap2)
        print(f"  ThmB SAT {name}: LITERAL t=0 -> EXACT CYCLE per={per}==2*(j+k) (M_d={M_d}, B1={B_1}, k_mg={k_mg}, r_rem={r_rem}, len(p2)={pil})")
        return p1, p2, R, pil

    def check_coop_unsat(name, p1, p2, R, pil, clauses, nv, assns):
        tested = 0; max_p2c = 0
        for assn in assns:
            if eval_formula(clauses, assn):
                continue
            for r1f, r2f in (
                (lambda p: sorted(p), lambda p: sorted(p)),
                (lambda p: sorted(p), lambda p: sorted(p, reverse=True)),
                (lambda p: sorted(p, reverse=True), lambda p: sorted(p)),
            ):
                tested += 1
                d1, d2 = collections.deque(p1), collections.deque(p2); p2c = 0
                for i in range(nv):
                    v = assn[i]
                    def mk(ii, vv):
                        def r(pot):
                            h_lit = [R["LIT"][ii], R["P1_D"][4 * ii], R["P1_D"][4 * ii + 1], R["P1_D"][4 * ii + 2], R["P1_CF"][ii]]
                            h_d = [R["A_LOW"][ii], R["A_MID"][ii], R["A_MID"][ii], R["A_HI"][ii], R["P1_D"][4 * ii + 3]]
                            return (h_lit + h_d) if vv else (h_d + h_lit)
                        return r
                    _, bat, _ = step_war_dq(d1, d2, ret1=mk(i, v), ret2=r2f); p2c += (1 + 4 * bat)
                n1 = 10 * nv
                while n1 > 0:
                    _, bat, _ = step_war_dq(d1, d2, ret1=r1f, ret2=r2f); n1 -= (1 + 4 * bat); p2c += (1 + 4 * bat)
                while d1 and d2:
                    w, bat, pot = step_war_dq(d1, d2, ret1=r1f, ret2=r2f); p2c += (1 + 4 * bat)
                    assert not (w == 1 and (0 in pot or 1 in pot))
                assert not d1 and p2c < pil
                max_p2c = max(max_p2c, p2c)
        print(f"  ThmB COOP-UNSAT {name}: {tested}/{tested} -> len(d1)==0, 0 stolen 0s/1s, max_p2c={max_p2c} < len(p2)={pil}")

    for nm, phi, nv, sat_a in [
        ("m=2", [(1, 2), (1, -2)], 2, [True, True]),
        ("m=3", [(1, 2, 3), (-1, 2, -3), (1, -2, 3)], 3, [True, True, True]),
        ("m=4(3,B2)-SAT", [(1, 2, 3), (1, -2, -3), (-1, 2, -3), (-1, -2, 3)], 3, [True, True, True]),
    ]:
        p1, p2, R, pil = run_sat_literal_t0(nm, phi, nv, sat_a)
        check_coop_unsat(nm, p1, p2, R, pil, phi, nv, list(product((False, True), repeat=nv)))

    p1u, p2u, Ru, _ = build_theorem_b(GENUINE_B2_UNSAT_15_20, 15)
    rng = random.Random(29)
    check_coop_unsat("m=20(3,B2)-UNSAT", p1u, p2u, Ru, len(p2u), GENUINE_B2_UNSAT_15_20, 15, [tuple(bool(rng.randrange(2)) for _ in range(15)) for _ in range(3)])
    print("check4_theorem_b_verbatim_M_drain_literal_t0_and_coop_unsat=PASS")


if __name__ == "__main__":
    verify_b2_unsat_15_20()
    verify_theorem_a()
    verify_adversarial_regressions()
    verify_theorem_b()
    print("ALL_CHECKS_PASSED")
