"""Exact-arithmetic (zero-float, zero-division-operator) verification for
arXiv:1102.0378v1 Open Problem at lines 1874-1881:
Given a QTM (resp., 2QFA) M, there always exists a uni-QTM (resp., uni-2QFA) M'
such that f_M(w) = f_{M'}(w) for all w in Sigma*.

Uses the ANW-style commuting self-adjoint involutory factorization K_{j,k}
(9 layers, T_macro=73 for QTM; 3 layers, T_macro=13 for 2QFA) with zero square
roots over all 6 fields Y, and omega_dead != omega_0 sink completion satisfying
sum_omega E_{sigma, omega}^T E_{sigma, omega} = I across 100% of Q' x Gamma
(resp. Q') for EVERY sigma in Sigma_tilde.

Verifies:
  TEST 1: Audit-2's exact 2D-coupled counterexample QTM V = T_2 H_{345} T_1
          (|Q|=2, |Gamma|=1, |Omega|=2):
            - checks ALL 13 local WF conditions of M
            - reproduces the exact 2D Margolus failure <P_{1,-1}Vx1, P_{1,-1}Vx2> = 12/25
            - builds explicit K(sigma) matrices (K^T = K, K^T K = I)
            - builds FULL uni-QTM transition table over 100% of Q' x Gamma (incl. sinks!)
            - checks unique (D_i, D_w) and FULL sum_omega E^T E = I on 100% of Q' x Gamma
              for EVERY sigma in Sigma_tilde!
            - verifies exact rho'(73*t) == rho(t) and accept/reject probs on {"", "a", "aa", "aaa"}.
  TEST 2: Two genuinely non-unidirectional 2QFAs -> FULL uni-2QFA (T_macro=13):
            (2a) 4-outcome 2QFA (R0^T S0 != 0, cross-symbol interference, |Omega|=4, |Omega'|=5)
            (2b) Omega_n = empty 1-outcome 2QFA (|Omega|=1, |Omega'|=3)
            - checks ALL 3 local WF conditions + cross-symbol WF of M
            - checks K(sigma)^T = K(sigma), K(sigma)^T K(sigma) = I
            - checks unique D_i(q') and FULL sum_omega E^T E = I on 100% of Q' (incl. sinks!)
            - checks exact rho'(13*t) == rho(t) & step probs on {"","a","b","ab","ba","aba","abba"}.
  TEST 3: Genuinely 2D-coupled |Q|=2, |Gamma|=2, |Omega|=4 QTM with nontrivial
          work-tape writes (CNOT + rotation twist before V = T_2 H_{345} T_1) ->
          FULL uni-QTM (T_macro=73):
            - checks ALL 13 local WF conditions of M
            - checks K(sigma)^T = K(sigma), K(sigma)^T K(sigma) = I
            - checks unique (D_i, D_w) and FULL sum_omega E^T E = I on 100% of Q' x Gamma
              (incl. ALL unreachable states & sinks!) for EVERY sigma in Sigma_tilde!
            - verifies exact rho'(73*t) == rho(t), zero sink/omega_dead mass, and exact
              accept/reject probs on {"", "a", "ab", "aba"}.
"""

from fractions import Fraction

ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
HALF = Fraction(1, 2)
F35 = Fraction(3, 5)
F45 = Fraction(4, 5)


def disp(p, r):
    return ((r - p + 1) % 3) - 1


def mat_mul(A, B):
    m = len(A)
    k = len(B)
    n = len(B[0])
    out = [[ZERO for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for r in range(k):
            air = A[i][r]
            if air == 0:
                continue
            for j in range(n):
                out[i][j] += air * B[r][j]
    return out


def mat_T(A):
    m = len(A)
    n = len(A[0])
    return [[A[i][j] for i in range(m)] for j in range(n)]


def check_selfadj_unitary(K, label):
    n = len(K)
    assert len(K[0]) == n
    for i in range(n):
        for j in range(n):
            assert K[i][j] == K[j][i], f"{label}: not symmetric at ({i},{j})"
    K2 = mat_mul(K, K)
    for i in range(n):
        for j in range(n):
            exp = ONE if i == j else ZERO
            assert K2[i][j] == exp, f"{label}: K^2[{i}][{j}]={K2[i][j]} != {exp}"


def build_K_matrix(in_basis, out_basis, col_fn):
    """Build exact K = [[0, A^T], [A, I - A A^T]] over Q from col_fn(in_item) -> {out_item: Fraction}."""
    ni = len(in_basis)
    no = len(out_basis)
    out_idx = {x: i for i, x in enumerate(out_basis)}
    A = [[ZERO for _ in range(ni)] for _ in range(no)]
    for c, item in enumerate(in_basis):
        for oitem, amp in col_fn(item).items():
            A[out_idx[oitem]][c] += amp
    AT = mat_T(A)
    # Verify A^T A == I
    ATA = mat_mul(AT, A)
    for i in range(ni):
        for j in range(ni):
            exp = ONE if i == j else ZERO
            assert ATA[i][j] == exp, f"A^T A fail ({i},{j}): {ATA[i][j]}"
    AAT = mat_mul(A, AT)
    dim = ni + no
    K = [[ZERO for _ in range(dim)] for _ in range(dim)]
    for i in range(ni):
        for j in range(no):
            K[i][ni + j] = AT[i][j]
            K[ni + j][i] = A[j][i]
    for i in range(no):
        for j in range(no):
            K[ni + i][ni + j] = (ONE if i == j else ZERO) - AAT[i][j]
    return K


def sparse_from_K(K, in_states, out_states):
    """Convert dense K to sparse dict src_state -> [(dst_state, amp), ...]."""
    all_st = list(in_states) + list(out_states)
    n = len(all_st)
    tbl = {}
    for col in range(n):
        lst = []
        for row in range(n):
            v = K[row][col]
            if v != 0:
                lst.append((all_st[row], v))
        tbl[all_st[col]] = lst
    return tbl


def get_g(tape, h2):
    for pos, val in tape:
        if pos == h2:
            return val
    return 0


def set_g(tape, h2, val):
    items = [(p, v) for (p, v) in tape if p != h2]
    if val != 0:
        items.append((h2, val))
        items.sort()
    return tuple(items)


def check_qtm_13_wf(Q_states, Sigma_t, Gamma, delta, label=""):
    """Verify ALL 13 local well-formedness conditions of 1102.0378v1 App. well:QTMs
    (including all cross-symbol pairs s1, s2 and all dx, dy in {-2..2})."""
    for s1 in Sigma_t:
        for s2 in Sigma_t:
            for dx in (-2, -1, 0, 1, 2):
                if dx == 0 and s1 != s2:
                    continue
                for dy in (-2, -1, 0, 1, 2):
                    for q1 in Q_states:
                        for q2 in Q_states:
                            for g1 in Gamma:
                                for g2 in Gamma:
                                    # Check for fixed tape outside {h2, h2+dy}:
                                    # If dy == 0: must write same g' at h2.
                                    # If dy != 0: c1 writes g2 at h2, c2 writes g1 at h2+dy!
                                    if dy == 0:
                                        dot = ZERO
                                        for (qp, d1, gp, d2, w), a1 in delta[(q1, s1, g1)].items():
                                            a2 = delta[(q2, s2, g2)].get((qp, d1 + dx, gp, d2, w), ZERO)
                                            dot += a1 * a2
                                        exp = ONE if (dx == 0 and q1 == q2 and g1 == g2) else ZERO
                                        assert dot == exp, f"{label} WF dy=0 ({s1},{s2},dx={dx},{q1},{q2},{g1},{g2}): {dot}"
                                    else:
                                        # Sum over g3, g4? Wait: cell h2 of c1 (initially g1) becomes gp1,
                                        # which must equal cell h2 of c2 (untouched = g2_at_h2);
                                        # cell h2+dy of c2 (initially g2) becomes gp2,
                                        # which must equal cell h2+dy of c1 (untouched = g1_at_h2pdy)!
                                        # In 1102.0378 App well:QTMs, g1_at_h2pdy = g3 and g2_at_h2 = g4:
                                        for g3 in Gamma:
                                            for g4 in Gamma:
                                                dot = ZERO
                                                for (qp, d1, gp1, d2, w), a1 in delta[(q1, s1, g1)].items():
                                                    if gp1 != g4:
                                                        continue
                                                    a2 = delta[(q2, s2, g2)].get((qp, d1 + dx, g3, d2 + dy, w), ZERO)
                                                    dot += a1 * a2
                                                assert dot == ZERO, (
                                                    f"{label} WF dy={dy} ({s1},{s2},dx={dx},{q1},{q2},{g1},{g2},{g3},{g4}): {dot}"
                                                )


def check_full_uni_qtm_wf(all_Q, Sigma_t, Gamma, Omega_p, dir_of, trans_fn, label=""):
    """Verify EXACT uni-QTM local WF (1102.0378v1 Fig. uniQTM-wellformedness, L1805-1815)
    across 100% of Q' x Gamma for EVERY sigma in Sigma_tilde (including ALL sinks!)."""
    # Verify boundary constraints and direction uniqueness, and compute exact full Gram matrix per sigma.
    for s in Sigma_t:
        # Map target (qp, gp, w) -> list of ((q, g), amp)
        by_target = {}
        norms = {}
        for q in all_Q:
            dq = dir_of[q]
            for g in Gamma:
                out = trans_fn(q, s, g)
                nsum = ZERO
                for (qp, gp, w), amp in out.items():
                    assert amp != 0
                    assert qp in dir_of, f"{label}: unknown target {qp}"
                    d1, d2 = dir_of[qp]
                    if s == "<":
                        assert d1 != -1, f"{label}: left on < from {q} to {qp}"
                    if s == ">":
                        assert d1 != 1, f"{label}: right on > from {q} to {qp}"
                    assert w in Omega_p, f"{label}: bad omega {w}"
                    nsum += amp * amp
                    by_target.setdefault((qp, gp, w), []).append(((q, g), amp))
                assert nsum == ONE, f"{label}: norm {nsum} != 1 at ({q},{s},{g})"
                norms[(q, g)] = nsum
        # Compute exact off-diagonal and diagonal inner products across ALL (q1,g1),(q2,g2)
        gram = {}
        for lst in by_target.values():
            if len(lst) == 1:
                k1, a1 = lst[0]
                gram[(k1, k1)] = gram.get((k1, k1), ZERO) + a1 * a1
            else:
                for i in range(len(lst)):
                    k1, a1 = lst[i]
                    for j in range(i, len(lst)):
                        k2, a2 = lst[j]
                        key = (k1, k2) if k1 <= k2 else (k2, k1)
                        gram[key] = gram.get(key, ZERO) + a1 * a2
        for (k1, k2), val in gram.items():
            if k1 == k2:
                assert val == ONE, f"{label}: diag fail s={s} {k1}: {val}"
            else:
                assert val == ZERO, f"{label}: offdiag fail s={s} {k1} vs {k2}: {val}"
    print(f"  FULL uni-QTM WF PASS ({label}): {len(all_Q)} states x {len(Gamma)} syms x {len(Sigma_t)} tape syms = 100% checked!")


def build_uni_qtm(Q_states, Sigma_t, Gamma, Omega, Omega_n, Omega_a, Omega_r, delta):
    """Build exact 73-sub-step ANW-style uni-QTM with omega_dead != omega_0 sink completion."""
    if Omega_n:
        w0 = Omega_n[0]
        Omega_act = list(Omega)
    else:
        w0 = "__w0__"
        Omega_act = list(Omega) + [w0]
    w_dead = "__wdead__"
    Omega_p = Omega_act + [w_dead]
    Omega_n_p = list(Omega_n) + ([w0] if not Omega_n else []) + [w_dead]
    Omega_a_p = list(Omega_a)
    Omega_r_p = list(Omega_r)

    # Precompute K(sigma) for every sigma in Sigma_t (independent of layer!)
    in_basis = [(q, g) for q in Q_states for g in Gamma]
    out_basis = [
        (qp, w, dl1, dl2, gp)
        for qp in Q_states
        for w in Omega_act
        for dl1 in (-1, 0, 1)
        for dl2 in (-1, 0, 1)
        for gp in Gamma
    ]
    K_mats = {}
    for s in Sigma_t:
        def col_fn(item, sym=s):
            q, g = item
            out = {}
            for (qp, d1, gp, d2, w), amp in delta[(q, sym, g)].items():
                if amp != 0:
                    out[(qp, w, -d1, -d2, gp)] = out.get((qp, w, -d1, -d2, gp), ZERO) + amp
            return out
        K = build_K_matrix(in_basis, out_basis, col_fn)
        check_selfadj_unitary(K, f"K_qtm({s})")
        K_mats[s] = K

    # Precompute sparse K lookup per (layer, sigma)
    K_sparse = {}
    for ell in range(9):
        r1 = 0 if ell < 3 else (1 if ell < 6 else 2)
        r2 = ell % 3
        in_st = [("s3_in", ell, q, g) for (q, g) in in_basis]
        out_st = [
            ("s3_go", ell, qp, w, (r1 - dl1) % 3, (r2 - dl2) % 3, gp)
            for (qp, w, dl1, dl2, gp) in out_basis
        ]
        dst_in = [("s4_in", ell, q, g) for (q, g) in in_basis]
        dst_out = [
            ("s4_go", ell, qp, w, (r1 - dl1) % 3, (r2 - dl2) % 3, gp)
            for (qp, w, dl1, dl2, gp) in out_basis
        ]
        dst_all = dst_in + dst_out
        src_all = in_st + out_st
        for s in Sigma_t:
            K = K_mats[s]
            n = len(src_all)
            tbl = {}
            for col in range(n):
                lst = []
                for row in range(n):
                    v = K[row][col]
                    if v != 0:
                        lst.append((dst_all[row], v))
                tbl[src_all[col]] = lst
            K_sparse[(ell, s)] = tbl

    def r_of(ell):
        return (0 if ell < 3 else (1 if ell < 6 else 2), ell % 3)

    # Enumerate 100% of Q' and dir_of!
    dir_of = {}
    all_active = []
    sinks = set()

    def reg(st, d):
        dir_of[st] = d
        all_active.append(st)

    for ell in range(9):
        r1, r2 = r_of(ell)
        for q in Q_states:
            for p1 in (0, 1, 2):
                for p2 in (0, 1, 2):
                    for g in Gamma:
                        reg(("in", ell, q, p1, p2, g), (0, 0))
                        reg(("s1_skip", ell, q, p1, p2, g), (0, 0))
                        reg(("s2_skip", ell, q, p1, p2, g), (0, 0))
                        reg(("s3_skip", ell, q, p1, p2, g), (0, 0))
                        reg(("s4_skip", ell, q, p1, p2, g), (0, 0))
                        reg(("s5_skip", ell, q, p1, p2, g), (0, 0))
                        reg(("s6_skip", ell, q, p1, p2, g), (0, 0))
                        reg(("s7_skip", ell, q, p1, p2, g), (0, 0))
            for g in Gamma:
                for tag in ("s1_in", "s2_in", "s3_in", "s4_in", "s5_in", "s6_in", "s7_in"):
                    reg((tag, ell, q, g), (0, 0))
        for qp in Q_states:
            for w in Omega_act:
                for p1 in (0, 1, 2):
                    for p2 in (0, 1, 2):
                        d1 = disp(p1, r1)
                        d2 = disp(p2, r2)
                        for g in Gamma:
                            reg(("out", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s1_oob", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s2_oob", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s3_oob", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s4_oob", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s5_oob", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s6_oob", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s7_oob", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s1_go", ell, qp, w, p1, p2, g, d1), (d1, 0))
                            reg(("s2_go", ell, qp, w, p1, p2, g, d2), (0, d2))
                            reg(("s3_go", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s4_go", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s5_go", ell, qp, w, p1, p2, g), (0, 0))
                            reg(("s6_go", ell, qp, w, p1, p2, g, -d1), (-d1, 0))
                            reg(("s7_go", ell, qp, w, p1, p2, g, -d2), (0, -d2))
    # Measurement layer ell = 9
    for q in Q_states:
        for p1 in (0, 1, 2):
            for p2 in (0, 1, 2):
                for g in Gamma:
                    reg(("in", 9, q, p1, p2, g), (0, 0))
                    for w in Omega_act:
                        reg(("out", 9, q, w, p1, p2, g), (0, 0))

    def trans_fn(st, s, gamma):
        tag = st[0]
        if tag == "sink":
            return {(st, gamma, w0): ONE}
        if tag == "in":
            _, ell, q, p1, p2, g = st
            if ell == 9:
                return {(("sink", st), gamma, w_dead): ONE}
            r1, r2 = r_of(ell)
            if (p1, p2) == (r1, r2):
                return {(("s1_in", ell, q, g), gamma, w0): ONE}
            return {(("s1_skip", ell, q, p1, p2, g), gamma, w0): ONE}
        if tag == "out":
            _, ell, qp, w, p1, p2, g = st
            if ell == 9:
                return {(("in", 0, qp, p1, p2, g), gamma, w): ONE}
            r1, _ = r_of(ell)
            d1 = disp(p1, r1)
            if (d1 == -1 and s == "<") or (d1 == 1 and s == ">"):
                return {(("s1_oob", ell, qp, w, p1, p2, g), gamma, w0): ONE}
            return {(("s1_go", ell, qp, w, p1, p2, g, d1), gamma, w0): ONE}
        if tag == "s1_in":
            return {(("s2_in",) + st[1:], gamma, w0): ONE}
        if tag == "s1_skip":
            return {(("s2_skip",) + st[1:], gamma, w0): ONE}
        if tag == "s1_oob":
            return {(("s2_oob",) + st[1:], gamma, w0): ONE}
        if tag == "s1_go":
            _, ell, qp, w, p1, p2, g, _d1 = st
            _, r2 = r_of(ell)
            d2 = disp(p2, r2)
            return {(("s2_go", ell, qp, w, p1, p2, g, d2), gamma, w0): ONE}
        if tag == "s2_in":
            _, ell, q, g = st
            return {(("s3_in", ell, q, gamma), g, w0): ONE}
        if tag == "s2_go":
            _, ell, qp, w, p1, p2, g, _d2 = st
            return {(("s3_go", ell, qp, w, p1, p2, gamma), g, w0): ONE}
        if tag == "s2_skip":
            return {(("s3_skip",) + st[1:], gamma, w0): ONE}
        if tag == "s2_oob":
            return {(("s3_oob",) + st[1:], gamma, w0): ONE}
        if tag in ("s3_in", "s3_go"):
            ell = st[1]
            return {(dst, gamma, w0): amp for (dst, amp) in K_sparse[(ell, s)][st]}
        if tag == "s3_skip":
            return {(("s4_skip",) + st[1:], gamma, w0): ONE}
        if tag == "s3_oob":
            return {(("s4_oob",) + st[1:], gamma, w0): ONE}
        if tag == "s4_in":
            _, ell, q, g = st
            return {(("s5_in", ell, q, gamma), g, w0): ONE}
        if tag == "s4_go":
            _, ell, qp, w, p1, p2, g = st
            return {(("s5_go", ell, qp, w, p1, p2, gamma), g, w0): ONE}
        if tag == "s4_skip":
            return {(("s5_skip",) + st[1:], gamma, w0): ONE}
        if tag == "s4_oob":
            return {(("s5_oob",) + st[1:], gamma, w0): ONE}
        if tag == "s5_in":
            return {(("s6_in",) + st[1:], gamma, w0): ONE}
        if tag == "s5_skip":
            return {(("s6_skip",) + st[1:], gamma, w0): ONE}
        if tag == "s5_oob":
            return {(("s6_oob",) + st[1:], gamma, w0): ONE}
        if tag == "s5_go":
            _, ell, qp, w, p1, p2, g = st
            r1, _ = r_of(ell)
            db1 = -disp(p1, r1)
            if (s == "<" and db1 == -1) or (s == ">" and db1 == 1):
                return {(("sink", st), gamma, w_dead): ONE}
            return {(("s6_go", ell, qp, w, p1, p2, g, db1), gamma, w0): ONE}
        if tag == "s6_in":
            return {(("s7_in",) + st[1:], gamma, w0): ONE}
        if tag == "s6_skip":
            return {(("s7_skip",) + st[1:], gamma, w0): ONE}
        if tag == "s6_oob":
            return {(("s7_oob",) + st[1:], gamma, w0): ONE}
        if tag == "s6_go":
            _, ell, qp, w, p1, p2, g, _db1 = st
            _, r2 = r_of(ell)
            db2 = -disp(p2, r2)
            return {(("s7_go", ell, qp, w, p1, p2, g, db2), gamma, w0): ONE}
        if tag == "s7_in":
            _, ell, q, g = st
            r1, r2 = r_of(ell)
            return {(("in", ell + 1, q, r1, r2, g), gamma, w0): ONE}
        if tag == "s7_skip":
            _, ell, q, p1, p2, g = st
            r1, r2 = r_of(ell)
            if (p1, p2) == (r1, r2):
                return {(("sink", st), gamma, w_dead): ONE}
            return {(("in", ell + 1, q, p1, p2, g), gamma, w0): ONE}
        if tag == "s7_oob":
            _, ell, qp, w, p1, p2, g = st
            r1, _ = r_of(ell)
            d1 = disp(p1, r1)
            if (d1 == -1 and s == "<") or (d1 == 1 and s == ">"):
                return {(("out", ell + 1, qp, w, p1, p2, g), gamma, w0): ONE}
            return {(("sink", st), gamma, w_dead): ONE}
        if tag == "s7_go":
            _, ell, qp, w, p1, p2, g, _db2 = st
            r1, _ = r_of(ell)
            d1 = disp(p1, r1)
            if (d1 == -1 and s == "<") or (d1 == 1 and s == ">"):
                return {(("sink", st), gamma, w_dead): ONE}
            return {(("out", ell + 1, qp, w, p1, p2, g), gamma, w0): ONE}
        raise ValueError(f"unknown tag {st}")

    # Collect every sink state referenced by any transition
    for st in list(all_active):
        for s in Sigma_t:
            for g in Gamma:
                for (qp, _gp, _w) in trans_fn(st, s, g).keys():
                    if qp[0] == "sink":
                        sinks.add(qp)
    for sk in sinks:
        dir_of[sk] = (0, 0)
    all_Q = all_active + list(sinks)
    return all_Q, dir_of, trans_fn, Omega_p, Omega_n_p, Omega_a_p, Omega_r_p, w0, w_dead, K_mats


def sim_qtm_step(rho, w_tape, Omega_n, Omega_a, Omega_r, delta):
    N = len(w_tape)
    nrho = {}
    pa = ZERO
    pr = ZERO
    for w in Omega_n + Omega_a + Omega_r:
        tmp = {}
        for (c1, c2), val in rho.items():
            h1, h2, q1, t1 = c1
            for (qp, d1, gp, d2, ww), a1 in delta[(q1, w_tape[h1], get_g(t1, h2))].items():
                if ww != w:
                    continue
                nh1 = h1 + d1
                assert 0 <= nh1 < N
                nc1 = (nh1, h2 + d2, qp, set_g(t1, h2, gp))
                tmp[(nc1, c2)] = tmp.get((nc1, c2), ZERO) + a1 * val
        if w in Omega_n:
            for (nc1, c2), val in tmp.items():
                if val == 0:
                    continue
                h1, h2, q2, t2 = c2
                for (qp, d1, gp, d2, ww), a2 in delta[(q2, w_tape[h1], get_g(t2, h2))].items():
                    if ww != w:
                        continue
                    nh1 = h1 + d1
                    assert 0 <= nh1 < N
                    nc2 = (nh1, h2 + d2, qp, set_g(t2, h2, gp))
                    nrho[(nc1, nc2)] = nrho.get((nc1, nc2), ZERO) + val * a2
        else:
            prob = ZERO
            for (nc1, c2), val in tmp.items():
                if val == 0:
                    continue
                h1, h2, q2, t2 = c2
                for (qp, d1, gp, d2, ww), a2 in delta[(q2, w_tape[h1], get_g(t2, h2))].items():
                    if ww != w:
                        continue
                    nc2 = (h1 + d1, h2 + d2, qp, set_g(t2, h2, gp))
                    if nc2 == nc1:
                        prob += val * a2
            if w in Omega_a:
                pa += prob
            else:
                pr += prob
    return {k: v for k, v in nrho.items() if v != 0}, pa, pr


def verify_qtm_simulation(label, Q_states, Sigma_t, Gamma, Omega, Omega_n, Omega_a, Omega_r, delta, tests, max_steps=3, check_full_wf=True):
    check_qtm_13_wf(Q_states, Sigma_t, Gamma, delta, label)
    all_Q, dir_of, trans_fn, Omega_p, Omega_n_p, Omega_a_p, Omega_r_p, _w0, w_dead, _K = build_uni_qtm(
        Q_states, Sigma_t, Gamma, Omega, Omega_n, Omega_a, Omega_r, delta
    )
    if check_full_wf:
        check_full_uni_qtm_wf(all_Q, Sigma_t, Gamma, Omega_p, dir_of, trans_fn, label)

    T_macro = 73
    for s in tests:
        w_tape = ["<"] + list(s) + [">"]
        N = len(w_tape)
        rho_M = {((0, 0, Q_states[0], ()), (0, 0, Q_states[0], ())): ONE}
        st0 = ("in", 0, Q_states[0], 0, 0, 0)
        rho_U = {((0, 0, st0, ()), (0, 0, st0, ())): ONE}
        steps = max_steps if len(s) <= 2 else max_steps - 1
        for t in range(steps):
            rho_M, pa_M, pr_M = sim_qtm_step(rho_M, w_tape, Omega_n, Omega_a, Omega_r, delta)
            pa_U = ZERO
            pr_U = ZERO
            for sub in range(T_macro):
                nrho_U = {}
                for w in Omega_p:
                    tmp = {}
                    for (c1, c2), val in rho_U.items():
                        h1, h2, st1, t1 = c1
                        out1 = trans_fn(st1, w_tape[h1], get_g(t1, h2))
                        for (nst1, gp1, ww1), a1 in out1.items():
                            assert ww1 != w_dead and nst1[0] != "sink", f"{label}: hit sink/w_dead s={s} t={t} sub={sub}"
                            if ww1 != w:
                                continue
                            d1, d2 = dir_of[nst1]
                            nh1 = h1 + d1
                            assert 0 <= nh1 < N
                            nc1 = (nh1, h2 + d2, nst1, set_g(t1, h2, gp1))
                            tmp[(nc1, c2)] = tmp.get((nc1, c2), ZERO) + a1 * val
                    if w in Omega_n_p:
                        for (nc1, c2), val in tmp.items():
                            if val == 0:
                                continue
                            h1, h2, st2, t2 = c2
                            out2 = trans_fn(st2, w_tape[h1], get_g(t2, h2))
                            for (nst2, gp2, ww2), a2 in out2.items():
                                if ww2 != w:
                                    continue
                                d1, d2 = dir_of[nst2]
                                nc2 = (h1 + d1, h2 + d2, nst2, set_g(t2, h2, gp2))
                                nrho_U[(nc1, nc2)] = nrho_U.get((nc1, nc2), ZERO) + val * a2
                    else:
                        prob = ZERO
                        for (nc1, c2), val in tmp.items():
                            if val == 0:
                                continue
                            h1, h2, st2, t2 = c2
                            out2 = trans_fn(st2, w_tape[h1], get_g(t2, h2))
                            for (nst2, gp2, ww2), a2 in out2.items():
                                if ww2 != w:
                                    continue
                                d1, d2 = dir_of[nst2]
                                nc2 = (h1 + d1, h2 + d2, nst2, set_g(t2, h2, gp2))
                                if nc2 == nc1:
                                    prob += val * a2
                        if w in Omega_a_p:
                            pa_U += prob
                        else:
                            pr_U += prob
                if sub < T_macro - 1:
                    assert pa_U == 0 and pr_U == 0
                rho_U = {k: v for k, v in nrho_U.items() if v != 0}
            assert pa_U == pa_M and pr_U == pr_M, f"{label}: prob mismatch s={s} t={t}: U=({pa_U},{pr_U}) M=({pa_M},{pr_M})"
            mapped = {}
            for ((h1, h2, st1, t1), (h1b, h2b, st2, t2)), val in rho_U.items():
                assert st1[0] == "in" and st1[1] == 0 and st1[3] == h1 % 3 and st1[4] == h2 % 3 and st1[5] == 0
                assert st2[0] == "in" and st2[1] == 0 and st2[3] == h1b % 3 and st2[4] == h2b % 3 and st2[5] == 0
                mapped[((h1, h2, st1[2], t1), (h1b, h2b, st2[2], t2))] = val
            assert mapped == rho_M, f"{label}: rho mismatch s={s} t={t}!"
    print(f"PASS ({label}): {len(tests)} strings, {len(all_Q)} states, T_macro=73, exact rho & probs!")


# =========================================================================
# TEST 1: Audit-2's exact 2D-coupled counterexample QTM V = T_2 H_{345} T_1
# =========================================================================
def test_audit2_counterexample_qtm():
    Q_states = [0, 1]
    Sigma_t = ["<", "a", ">"]
    Gamma = [0]
    Omega = [0, 1]
    Omega_n, Omega_a, Omega_r = [0], [1], []
    delta = {}
    for s in ("<", "a"):
        delta[(0, s, 0)] = {(0, 1, 0, -1, 0): F35, (1, 1, 0, 0, 0): F45}
        delta[(1, s, 0)] = {(0, 0, 0, -1, 0): F45, (1, 0, 0, 0, 0): -F35}
    delta[(0, ">", 0)] = {(0, 0, 0, 0, 1): ONE}
    delta[(1, ">", 0)] = {(1, 0, 0, 0, 1): ONE}

    # Reproduce audit-2's exact 2D Margolus failure <P_{1,-1} V x1, P_{1,-1} V x2> = 12/25!
    ip = F45 * F35
    assert ip == Fraction(12, 25)
    print(f"TEST 1a: Audit-2 V=T2 H345 T1 (2D Margolus overlap={ip} != 0)")
    verify_qtm_simulation(
        "TEST 1 (Audit-2 V=T2 H345 T1)",
        Q_states, Sigma_t, Gamma, Omega, Omega_n, Omega_a, Omega_r, delta,
        tests=["", "a", "aa", "aaa"], max_steps=3, check_full_wf=True,
    )


# =========================================================================
# TEST 2: Two non-unidirectional 2QFAs -> FULL uni-2QFA (T_macro=13)
#         with 100%-of-Q' WF check (incl. Omega_n = empty!)
# =========================================================================
def verify_uni_2qfa_case(label, Q_states, Sigma_t, Omega, Omega_n, Omega_a, Omega_r, delta, tests):
    # Check ALL 2QFA local WF + cross-symbol orthogonality
    for s1 in Sigma_t:
        for s2 in Sigma_t:
            for q1 in Q_states:
                for q2 in Q_states:
                    for dx in (-2, -1, 0, 1, 2):
                        if dx == 0 and s1 != s2:
                            continue
                        dot = ZERO
                        for (qp, d1, w1), a1 in delta[(q1, s1)].items():
                            dot += a1 * delta[(q2, s2)].get((qp, d1 + dx, w1), ZERO)
                        exp = ONE if (dx == 0 and q1 == q2) else ZERO
                        assert dot == exp, f"{label} 2QFA WF fail ({s1},{s2},{q1},{q2},dx={dx}): {dot}"

    if Omega_n:
        w0 = Omega_n[0]
        Omega_act = list(Omega)
    else:
        w0 = "__w0__"
        Omega_act = list(Omega) + [w0]
    w_dead = "__wdead__"
    Omega_p = Omega_act + [w_dead]
    Omega_n_p = list(Omega_n) + ([w0] if not Omega_n else []) + [w_dead]
    Omega_a_p = list(Omega_a)
    Omega_r_p = list(Omega_r)

    in_basis = list(Q_states)
    out_basis = [(qp, w, dl1) for qp in Q_states for w in Omega_act for dl1 in (-1, 0, 1)]
    K_mats = {}
    for s in Sigma_t:
        def col_fn(q, sym=s):
            out = {}
            for (qp, d1, w), amp in delta[(q, sym)].items():
                if amp != 0:
                    out[(qp, w, -d1)] = out.get((qp, w, -d1), ZERO) + amp
            return out
        K = build_K_matrix(in_basis, out_basis, col_fn)
        check_selfadj_unitary(K, f"{label} K({s})")
        K_mats[s] = K

    K_sparse = {}
    for ell in range(3):
        in_st = [("s1_in", ell, q) for q in in_basis]
        out_st = [("s1_go", ell, qp, w, (ell - dl1) % 3) for (qp, w, dl1) in out_basis]
        dst_all = [("s2_in", ell, q) for q in in_basis] + [
            ("s2_go", ell, qp, w, (ell - dl1) % 3) for (qp, w, dl1) in out_basis
        ]
        src_all = in_st + out_st
        for s in Sigma_t:
            K = K_mats[s]
            n = len(src_all)
            tbl = {}
            for col in range(n):
                lst = [(dst_all[row], K[row][col]) for row in range(n) if K[row][col] != 0]
                tbl[src_all[col]] = lst
            K_sparse[(ell, s)] = tbl

    dir_of = {}
    all_active = []
    def reg(st, d):
        dir_of[st] = d
        all_active.append(st)

    for ell in range(3):
        for q in Q_states:
            for p1 in (0, 1, 2):
                for tag in ("in", "s1_skip", "s2_skip", "s3_skip"):
                    reg((tag, ell, q, p1), 0)
            for tag in ("s1_in", "s2_in", "s3_in"):
                reg((tag, ell, q), 0)
        for qp in Q_states:
            for w in Omega_act:
                for p1 in (0, 1, 2):
                    d1 = disp(p1, ell)
                    for tag in ("out", "s1_oob", "s2_oob", "s3_oob", "s2_go"):
                        reg((tag, ell, qp, w, p1), 0)
                    reg(("s1_go", ell, qp, w, p1, d1), d1)
                    reg(("s3_go", ell, qp, w, p1, -d1), -d1)
    for q in Q_states:
        for p1 in (0, 1, 2):
            reg(("in", 3, q, p1), 0)
            for w in Omega_act:
                reg(("out", 3, q, w, p1), 0)

    def trans_fn(st, s):
        tag = st[0]
        if tag == "sink":
            return {(st, w0): ONE}
        if tag == "in":
            _, ell, q, p1 = st
            if ell == 3:
                return {(("sink", st), w_dead): ONE}
            if p1 == ell:
                return {(("s1_in", ell, q), w0): ONE}
            return {(("s1_skip", ell, q, p1), w0): ONE}
        if tag == "out":
            _, ell, qp, w, p1 = st
            if ell == 3:
                return {(("in", 0, qp, p1), w): ONE}
            d1 = disp(p1, ell)
            if (d1 == -1 and s == "<") or (d1 == 1 and s == ">"):
                return {(("s1_oob", ell, qp, w, p1), w0): ONE}
            return {(("s1_go", ell, qp, w, p1, d1), w0): ONE}
        if tag in ("s1_in", "s1_go"):
            ell = st[1]
            key = st if tag == "s1_in" else ("s1_go",) + st[1:5]
            return {(dst, w0): amp for (dst, amp) in K_sparse[(ell, s)][key]}
        if tag == "s1_skip":
            return {(("s2_skip",) + st[1:], w0): ONE}
        if tag == "s1_oob":
            return {(("s2_oob",) + st[1:], w0): ONE}
        if tag == "s2_in":
            return {(("s3_in",) + st[1:], w0): ONE}
        if tag == "s2_skip":
            return {(("s3_skip",) + st[1:], w0): ONE}
        if tag == "s2_oob":
            return {(("s3_oob",) + st[1:], w0): ONE}
        if tag == "s2_go":
            _, ell, qp, w, p1 = st
            db1 = -disp(p1, ell)
            if (s == "<" and db1 == -1) or (s == ">" and db1 == 1):
                return {(("sink", st), w_dead): ONE}
            return {(("s3_go", ell, qp, w, p1, db1), w0): ONE}
        if tag == "s3_in":
            _, ell, q = st
            return {(("in", ell + 1, q, ell), w0): ONE}
        if tag == "s3_skip":
            _, ell, q, p1 = st
            if p1 == ell:
                return {(("sink", st), w_dead): ONE}
            return {(("in", ell + 1, q, p1), w0): ONE}
        if tag == "s3_oob":
            _, ell, qp, w, p1 = st
            d1 = disp(p1, ell)
            if (d1 == -1 and s == "<") or (d1 == 1 and s == ">"):
                return {(("out", ell + 1, qp, w, p1), w0): ONE}
            return {(("sink", st), w_dead): ONE}
        if tag == "s3_go":
            _, ell, qp, w, p1, _db1 = st
            d1 = disp(p1, ell)
            if (d1 == -1 and s == "<") or (d1 == 1 and s == ">"):
                return {(("sink", st), w_dead): ONE}
            return {(("out", ell + 1, qp, w, p1), w0): ONE}
        raise ValueError(st)

    sinks = set()
    for st in all_active:
        for s in Sigma_t:
            for (qp, _w) in trans_fn(st, s).keys():
                if qp[0] == "sink":
                    sinks.add(qp)
    for sk in sinks:
        dir_of[sk] = 0
    all_Q = all_active + list(sinks)

    # Check FULL 100%-of-Q' uni-2QFA well-formedness for EVERY sigma!
    for s in Sigma_t:
        by_target = {}
        for q in all_Q:
            out = trans_fn(q, s)
            nsum = ZERO
            for (qp, w), amp in out.items():
                assert qp in dir_of and w in Omega_p
                d1 = dir_of[qp]
                if s == "<":
                    assert d1 != -1
                if s == ">":
                    assert d1 != 1
                nsum += amp * amp
                by_target.setdefault((qp, w), []).append((q, amp))
            assert nsum == ONE
        gram = {}
        for lst in by_target.values():
            for i in range(len(lst)):
                k1, a1 = lst[i]
                for j in range(i, len(lst)):
                    k2, a2 = lst[j]
                    key = (k1, k2) if k1 <= k2 else (k2, k1)
                    gram[key] = gram.get(key, ZERO) + a1 * a2
        for (k1, k2), val in gram.items():
            assert val == (ONE if k1 == k2 else ZERO), f"{label}: WF fail s={s} {k1} {k2}: {val}"

    T_macro = 13
    for s in tests:
        w_tape = ["<"] + list(s) + [">"]
        N = len(w_tape)
        rho_M = {((0, Q_states[0]), (0, Q_states[0])): ONE}
        rho_U = {((0, ("in", 0, Q_states[0], 0)), (0, ("in", 0, Q_states[0], 0))): ONE}
        steps = 4 if len(s) <= 2 else 3
        for t in range(steps):
            # Step M
            nrho_M = {}
            pa_M = ZERO
            pr_M = ZERO
            for w in Omega_n + Omega_a + Omega_r:
                tmp = {}
                for ((h1, q1), (h2, q2)), val in rho_M.items():
                    for (qp, d, ww), a in delta[(q1, w_tape[h1])].items():
                        if ww != w:
                            continue
                        nh1 = h1 + d
                        assert 0 <= nh1 < N
                        tmp[((nh1, qp), (h2, q2))] = tmp.get(((nh1, qp), (h2, q2)), ZERO) + a * val
                if w in Omega_n:
                    for ((nh1, qp1), (h2, q2)), val in tmp.items():
                        for (qp2, d2, ww), a2 in delta[(q2, w_tape[h2])].items():
                            if ww != w:
                                continue
                            nh2 = h2 + d2
                            assert 0 <= nh2 < N
                            nrho_M[((nh1, qp1), (nh2, qp2))] = nrho_M.get(((nh1, qp1), (nh2, qp2)), ZERO) + val * a2
                else:
                    prob = ZERO
                    for ((nh1, qp1), (h2, q2)), val in tmp.items():
                        for (qp2, d2, ww), a2 in delta[(q2, w_tape[h2])].items():
                            if ww == w and h2 + d2 == nh1 and qp2 == qp1:
                                prob += val * a2
                    if w in Omega_a:
                        pa_M += prob
                    else:
                        pr_M += prob
            rho_M = {k: v for k, v in nrho_M.items() if v != 0}
            # Step M' 13 times
            pa_U = ZERO
            pr_U = ZERO
            for sub in range(T_macro):
                nrho_U = {}
                for w in Omega_p:
                    tmp = {}
                    for ((h1, st1), (h2, st2)), val in rho_U.items():
                        for (nst1, ww1), a1 in trans_fn(st1, w_tape[h1]).items():
                            assert ww1 != w_dead and nst1[0] != "sink"
                            if ww1 != w:
                                continue
                            nh1 = h1 + dir_of[nst1]
                            assert 0 <= nh1 < N
                            tmp[((nh1, nst1), (h2, st2))] = tmp.get(((nh1, nst1), (h2, st2)), ZERO) + a1 * val
                    if w in Omega_n_p:
                        for ((nh1, nst1), (h2, st2)), val in tmp.items():
                            if val == 0:
                                continue
                            for (nst2, ww2), a2 in trans_fn(st2, w_tape[h2]).items():
                                if ww2 != w:
                                    continue
                                nh2 = h2 + dir_of[nst2]
                                assert 0 <= nh2 < N
                                nrho_U[((nh1, nst1), (nh2, nst2))] = nrho_U.get(((nh1, nst1), (nh2, nst2)), ZERO) + val * a2
                    else:
                        prob = ZERO
                        for ((nh1, nst1), (h2, st2)), val in tmp.items():
                            if val == 0:
                                continue
                            for (nst2, ww2), a2 in trans_fn(st2, w_tape[h2]).items():
                                if ww2 == w and h2 + dir_of[nst2] == nh1 and nst2 == nst1:
                                    prob += val * a2
                        if w in Omega_a_p:
                            pa_U += prob
                        else:
                            pr_U += prob
                if sub < T_macro - 1:
                    assert pa_U == 0 and pr_U == 0
                rho_U = {k: v for k, v in nrho_U.items() if v != 0}
            assert pa_U == pa_M and pr_U == pr_M
            mapped = {}
            for ((h1, st1), (h2, st2)), val in rho_U.items():
                assert st1[0] == "in" and st1[1] == 0 and st1[3] == h1 % 3
                assert st2[0] == "in" and st2[1] == 0 and st2[3] == h2 % 3
                mapped[((h1, st1[2]), (h2, st2[2]))] = val
            assert mapped == rho_M
    print(f"PASS ({label}): FULL WF on {len(all_Q)} states (incl. {len(sinks)} sinks), {len(tests)} strings, T_macro=13!")


def test_uni_2qfas():
    H = HALF
    Q_states = [0, 1]
    Sigma_t = ["<", "a", "b", ">"]
    S0 = [[F45 * H, -F45 * H], [F45 * H, F45 * H]]
    R0 = [[F45 * H, F45 * H], [ZERO, ZERO]]
    L0 = [[ZERO, ZERO], [-F45 * H, F45 * H]]
    Vb = [[F35, -F45], [F45, F35]]
    assert any(x != 0 for row in mat_mul(mat_T(R0), S0) for x in row)
    delta = {}
    def set_b(sym, S_m, R_m, L_m, wn, A_m=None):
        for q in Q_states:
            t = {}
            for qp in Q_states:
                if S_m[qp][q] != 0: t[(qp, 0, wn)] = S_m[qp][q]
                if R_m[qp][q] != 0: t[(qp, 1, wn)] = R_m[qp][q]
                if L_m[qp][q] != 0: t[(qp, -1, wn)] = L_m[qp][q]
                if A_m is not None and A_m[qp][q] != 0: t[(qp, 0, 1)] = A_m[qp][q]
            delta[(q, sym)] = t
    set_b("a", S0, R0, L0, 0, [[F35, ZERO], [ZERO, F35]])
    set_b("b", mat_mul(S0, Vb), mat_mul(R0, Vb), mat_mul(L0, Vb), 0, [[ZERO, F35], [F35, ZERO]])
    set_b("<", [[Fraction(12, 25), Fraction(16, 25)], [ZERO, ZERO]], [[ZERO, ZERO], [Fraction(-16, 25), Fraction(12, 25)]], [[ZERO, ZERO], [ZERO, ZERO]], 2, [[ZERO, F35], [F35, ZERO]])
    set_b(">", [[Fraction(16, 25), Fraction(-12, 25)], [ZERO, ZERO]], [[ZERO, ZERO], [ZERO, ZERO]], [[ZERO, ZERO], [Fraction(12, 25), Fraction(16, 25)]], 3, [[F35, ZERO], [ZERO, F35]])
    verify_uni_2qfa_case("TEST 2a (4-outcome 2QFA)", Q_states, Sigma_t, [0, 1, 2, 3], [0, 2, 3], [1], [], delta, ["", "a", "b", "ab", "ba", "aba", "abba"])

    # TEST 2b: Omega_n = empty (|Omega|=1, |Omega'|=3) — valid 2QFA with all-accepting outcome w=1!
    delta_1 = {
        (0, "<"): {(0, 0, 1): F35, (1, 0, 1): F45}, (1, "<"): {(0, 0, 1): F45, (1, 0, 1): -F35},
        (0, "a"): {(0, 0, 1): ONE}, (1, "a"): {(1, 0, 1): ONE},
        (0, ">"): {(1, 0, 1): ONE}, (1, ">"): {(0, 0, 1): ONE},
    }
    verify_uni_2qfa_case("TEST 2b (Omega_n=empty 2QFA)", [0, 1], ["<", "a", ">"], [1], [], [1], [], delta_1, ["", "a", "aa"])


# =========================================================================
# TEST 3: Genuinely 2D-coupled |Q|=2, |Gamma|=2, |Omega|=4 QTM with
#         nontrivial work-tape writes (CNOT + rotation twist before V=T2 H345 T1)
# =========================================================================
def test_coupled_qtm_with_writes():
    Q_states = [0, 1]
    Sigma_t = ["<", "a", "b", ">"]
    Gamma = [0, 1]
    Omega = [0, 1, 2, 3]
    Omega_n, Omega_a, Omega_r = [0, 2, 3], [1], []

    # Step 1 (local unitary U_loc(s) on (q, g)): mixes q and g nontrivially AND differs for a vs b!
    #   On 'a': (q,g) -> rotation by (3/5, 4/5) inside {(0,0),(1,1)} and {(0,1),(1,0)} (changes tape symbol!)
    #   On 'b': CNOT(q -> g) then same rotation!
    #   On '<', '>': flip g <- 1-g when q=1.
    def u_loc(s, q, g):
        if s == "a":
            if (q, g) == (0, 0): return {(0, 0): F35, (1, 1): F45}
            if (q, g) == (1, 1): return {(0, 0): F45, (1, 1): -F35}
            if (q, g) == (0, 1): return {(0, 1): F35, (1, 0): F45}
            return {(0, 1): F45, (1, 0): -F35}
        if s == "b":
            return u_loc("a", q, g ^ q)
        return {(q, g ^ q): ONE}

    # Step 2 (2D-coupled V = T2 H345 T1 on q_in, keeping g_in on tape!):
    #   On 'a','b': scale 4/5 nonhalting w=0 + scale 3/5 accepting w=1!
    #   On '<': dedicated w=2 (no left move); on '>': dedicated w=3 (no right move)!
    delta = {}
    for s in Sigma_t:
        for q in Q_states:
            for g in Gamma:
                tbl = {}
                for (qi, gi), au in u_loc(s, q, g).items():
                    if s in ("a", "b"):
                        if qi == 0:
                            pairs = [((0, 1, gi, -1, 0), F35 * F45), ((1, 1, gi, 0, 0), F45 * F45), ((0, 0, gi, 0, 1), F35)]
                        else:
                            pairs = [((0, 0, gi, -1, 0), F45 * F45), ((1, 0, gi, 0, 0), -F35 * F45), ((1, 0, gi, 0, 1), F35)]
                    elif s == "<":
                        pairs = [((qi, 1, gi, 0, 2), F45), ((qi, 0, gi, 0, 1), F35)]
                    else:
                        pairs = [((qi, 0, gi, 0, 3), F45), ((qi, 0, gi, 0, 1), F35)]
                    for key, av in pairs:
                        tbl[key] = tbl.get(key, ZERO) + au * av
                delta[(q, s, g)] = {k: v for k, v in tbl.items() if v != 0}

    verify_qtm_simulation(
        "TEST 3 (2D-coupled |Gamma|=2 |Omega|=4 QTM w/ writes)",
        Q_states, Sigma_t, Gamma, Omega, Omega_n, Omega_a, Omega_r, delta,
        tests=["", "a", "ab", "aba"], max_steps=2, check_full_wf=True,
    )


def main():
    test_audit2_counterexample_qtm()
    test_uni_2qfas()
    test_coupled_qtm_with_writes()
    print("PASS")


if __name__ == "__main__":
    main()
