#!/usr/bin/env python3
"""
Exact pure-integer verifier for targets/hunter-1404.4856-interval-mpg-npconp.

Checks:
1. Self-AST hygiene (pure stdlib: ast/itertools/math/pathlib/random;
   zero binary-FP, zero rational-class imports, zero division AST ops,
   zero dynamic code execution).
2. Lemma 1: canonical interval normalization & transition count c(I) identities
   (c(I) <= 2r, c(R\\I) = c(I), c(I') = c(I)-1, c(I_tail) = c(I)-1).
3. Lemma 2 + Theorem 4 + Lemma 5: independent polynomial-time certificate verifier
   ((U, T_E)-closure including at I = R, plus exact integer Bellman-Ford) and
   certificate constructor tested against exact Algorithm 1 / brute-force
   positional solver on:
   - Fig. 1 (VoR p. 370) with exact objective I = {1} U {2} and I = (0,1] U [2,inf),
   - open, closed, singleton, punctured, unbounded, and tight-gap intervals,
   - parity-game reductions (VoR Thm. 7 & Fig. 2, pp. 371-372), incl. explicit
     verified Adam certificate on pg_2v_mix and Eve certificate on pg_2v_eve,
   - 300 randomized interval MPGs (both Eve certs on W_eve and Adam certs on W_adam).
4. Lemma 3: exact integer-scaled simulation of the switching strategy verifying
   S_k / k >= t - (n+1)M / k against adversarial Adam strategies for 600 steps.
5. 7 adversarial certificate corruption tests (must all be rejected by verifier).
"""

import ast
import itertools
import math
import pathlib
import random


def self_check():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed = {"ast", "itertools", "math", "pathlib", "random"}
    banned_mods = {"frac" + "tions", "deci" + "mal", "cm" + "ath"}
    banned_syms = banned_mods | {
        "fl" + "oat",
        "comp" + "lex",
        "Deci" + "mal",
        "Frac" + "tion",
        "true" + "div",
        "floor" + "div",
        "ev" + "al",
        "ex" + "ec",
        "comp" + "ile",
        "__im" + "port__",
    }
    banned_const_types = {"fl" + "oat", "comp" + "lex"}
    imports = set()
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                mod = a.name.split(".")[0]
                imports.add(mod)
                if mod in banned_mods or a.name in banned_syms:
                    bad.append(("Import", a.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                mod = node.module.split(".")[0]
                imports.add(mod)
                if mod in banned_mods or node.module in banned_syms:
                    bad.append(("ImportFrom", node.module))
            for a in node.names:
                if a.name in banned_syms:
                    bad.append(("ImportFromName", a.name))
        elif isinstance(node, ast.Constant):
            tn = type(node.value).__name__
            if tn in banned_const_types:
                bad.append(("Constant", node.value))
        elif isinstance(node, ast.Name):
            if node.id in banned_syms:
                bad.append(("Name", node.id))
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_syms:
                bad.append(("Attribute", node.attr))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(("DivOp", type(node).__name__))
    assert imports <= allowed, f"Unexpected imports: {imports - allowed}"
    assert not bad, f"AST violations found: {bad}"
    print(f"IMPORTS: {sorted(imports)}")
    print(f"AST_BAD: {bad}")


# ---- Pure-integer reduced rationals (p, q) with q >= 1 ----

def mk_rat(p, q=1):
    assert isinstance(p, int) and isinstance(q, int) and q != 0
    if q < 0:
        p, q = -p, -q
    if p == 0:
        return (0, 1)
    g = math.gcd(p, q)
    if g > 1:
        p, _ = divmod(p, g)
        q, _ = divmod(q, g)
    return (p, q)


def rat_lt(x, y):
    return x[0] * y[1] < y[0] * x[1]


def rat_le(x, y):
    return x[0] * y[1] <= y[0] * x[1]


def rat_gt(x, y):
    return x[0] * y[1] > y[0] * x[1]


def rat_eq(x, y):
    return x[0] * y[1] == y[0] * x[1]


def rat_add(x, y):
    return mk_rat(x[0] * y[1] + y[0] * x[1], x[1] * y[1])


def rat_sub(x, y):
    return mk_rat(x[0] * y[1] - y[0] * x[1], x[1] * y[1])


def rat_mid(x, y):
    return mk_rat(x[0] * y[1] + y[0] * x[1], 2 * x[1] * y[1])


def rat_str(x):
    return f"{x[0]}" if x[1] == 1 else f"{x[0]}/{x[1]}"


def sort_rats(rats):
    uniq = list(set(rats))
    if not uniq:
        return []
    lcm_d = 1
    for _, q in uniq:
        g = math.gcd(lcm_d, q)
        q_step, _ = divmod(q, g)
        lcm_d *= q_step
    uniq.sort(key=lambda r: r[0] * divmod(lcm_d, r[1])[0])
    return uniq


# ---- Canonical interval representation ----
# Tuple of disjoint sorted nonempty segments (a, a_closed, b, b_closed)
# where a, b are reduced integer pairs (p, q) or None (-inf / +inf).

ALL_R = ((None, False, None, False),)
EMPTY_I = ()
ONE_R = (1, 1)


def mem_point(I, x):
    for a, ac, b, bc in I:
        ok_lo = (a is None) or rat_gt(x, a) or (ac and rat_eq(x, a))
        ok_hi = (b is None) or rat_lt(x, b) or (bc and rat_eq(x, b))
        if ok_lo and ok_hi:
            return True
    return False


def _merge_seg(segs, a, ac, b, bc):
    if (
        segs
        and segs[-1][2] is not None
        and a is not None
        and rat_eq(segs[-1][2], a)
        and (segs[-1][3] or ac)
    ):
        segs[-1] = (segs[-1][0], segs[-1][1], b, bc)
        return
    segs.append((a, ac, b, bc))


def normalize_I(raw_ints):
    pts = sort_rats([p for a, _, b, _ in raw_ints for p in (a, b) if p is not None])
    if not pts:
        for a, ac, b, bc in raw_ints:
            if a is None and b is None:
                return ALL_R
        return EMPTY_I
    segs = []
    if mem_point(raw_ints, rat_sub(pts[0], ONE_R)):
        _merge_seg(segs, None, False, pts[0], False)
    for i, p in enumerate(pts):
        if mem_point(raw_ints, p):
            _merge_seg(segs, p, True, p, True)
        if i + 1 < len(pts) and mem_point(raw_ints, rat_mid(pts[i], pts[i + 1])):
            _merge_seg(segs, pts[i], False, pts[i + 1], False)
    if mem_point(raw_ints, rat_add(pts[-1], ONE_R)):
        _merge_seg(segs, pts[-1], False, None, False)
    return tuple(segs)


def complement_I(I):
    if not I:
        return ALL_R
    pts = sort_rats([p for a, _, b, _ in I for p in (a, b) if p is not None])
    if not pts:
        return EMPTY_I
    segs = []
    if not mem_point(I, rat_sub(pts[0], ONE_R)):
        _merge_seg(segs, None, False, pts[0], False)
    for i, p in enumerate(pts):
        if not mem_point(I, p):
            _merge_seg(segs, p, True, p, True)
        if i + 1 < len(pts) and not mem_point(I, rat_mid(pts[i], pts[i + 1])):
            _merge_seg(segs, pts[i], False, pts[i + 1], False)
    if not mem_point(I, rat_add(pts[-1], ONE_R)):
        _merge_seg(segs, pts[-1], False, None, False)
    return tuple(segs)


def indicator_seq(I):
    pts = sort_rats([p for a, _, b, _ in I for p in (a, b) if p is not None])
    if not pts:
        return [1 if I else 0], pts
    s = [1 if mem_point(I, rat_sub(pts[0], ONE_R)) else 0]
    for i, p in enumerate(pts):
        s.append(1 if mem_point(I, p) else 0)
        if i + 1 < len(pts):
            s.append(1 if mem_point(I, rat_mid(pts[i], pts[i + 1])) else 0)
    s.append(1 if mem_point(I, rat_add(pts[-1], ONE_R)) else 0)
    return s, pts


def trans_count(I):
    s, _ = indicator_seq(I)
    return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])


def union_with_le(a, I):
    rem = []
    for x, xc, y, yc in complement_I(I):
        if y is not None and rat_le(y, a):
            continue
        if x is None or rat_lt(x, a) or (rat_eq(x, a) and xc):
            rem.append((a, False, y, yc))
        else:
            rem.append((x, xc, y, yc))
    return complement_I(tuple(rem))


# ---- Closure helpers (subgame (U, I, T_E) := (U, I, T_E, V \ (U U T_E))) ----

def is_closed_subset(U_set, eve_verts, E, T_E):
    allowed = U_set | T_E
    for u in U_set:
        if u in eve_verts:
            if not any(v in allowed for v in E[u]):
                return False
        else:
            if any(v not in allowed for v in E[u]):
                return False
    return True


def max_closed_subset(V, eve_verts, E, T_E):
    cur = set(V)
    while cur:
        allowed = cur | T_E
        bad = set()
        for u in cur:
            if u in eve_verts:
                if not any(v in allowed for v in E[u]):
                    bad.add(u)
            else:
                if any(v not in allowed for v in E[u]):
                    bad.add(u)
        if not bad:
            break
        cur -= bad
    return cur


# ---- Exact Bellman-Ford threshold checker (Lemma 2) ----

def bellman_ford_no_bad_cycle(U, eve_verts, E, w, sigma, op, nu):
    """Return True iff H_sigma restricted to U has NO cycle violating (op, nu)."""
    if not U:
        return True
    p, q = nu
    assert q >= 1
    n = len(U)
    idx = {u: i for i, u in enumerate(U)}
    edges = []
    for u in U:
        nxts = [sigma[u]] if u in eve_verts else E[u]
        for v in nxts:
            if v in idx:
                val = q * w[(u, v)] - p
                if op == ">=":
                    cost = val
                elif op == ">":
                    cost = n * val - 1
                elif op == "<=":
                    cost = -val
                elif op == "<":
                    cost = n * (-val) - 1
                else:
                    raise ValueError(op)
                edges.append((idx[u], idx[v], cost))
    dist = [0] * n
    for _ in range(n):
        updated = False
        for u, v, c in edges:
            if dist[u] + c < dist[v]:
                dist[v] = dist[u] + c
                updated = True
        if not updated:
            return True
    return False


# ---- Independent polynomial-time certificate verifier (Section 4 & Lemma 5) ----
# Scoped to I != EMPTY_I (or top-level I == EMPTY_I with T_E == set()).
# Certificate representation:
#   ("EMPTY",)
#   ("THRESH", sigma_dict)          # sigma_dict: {u: target} for u in U & eve_verts
#   ("AND", sigma_dict, sub_cert)   # s_0 == 0
#   ("LAYERS", [(L_tuple, kind, sub_cert), ...])  # s_0 == 1, kind in ("A", "B")

def verify_cert(U, eve_verts, E, w, T_E, I, cert):
    """Return (valid_bool, size_count). Pure polynomial-time deterministic checker."""
    U_set = set(U)
    if U_set & T_E:
        return False, 0
    c = trans_count(I)
    if c == 0:
        if cert != ("EMPTY",):
            return False, 0
        if I == ALL_R:
            return is_closed_subset(U_set, eve_verts, E, T_E), 0
        return len(U_set) == 0, 0

    s_seq, _ = indicator_seq(I)
    if s_seq[0] == 0:
        if cert[0] != "AND" or len(cert) != 3:
            return False, 0
        _, sigma, sub_cert = cert
        a, ac = I[0][0], I[0][1]
        op_a = ">=" if ac else ">"
        if not check_threshold_cert(U_set, eve_verts, E, w, T_E, op_a, a, sigma):
            return False, 0
        I_prime = union_with_le(a, I)
        ok, sub_sz = verify_cert(U, eve_verts, E, w, T_E, I_prime, sub_cert)
        if not ok:
            return False, 0
        eve_cnt = sum(1 for u in U_set if u in eve_verts)
        return True, eve_cnt + sub_sz
    else:
        if cert[0] != "LAYERS" or len(cert) != 2:
            return False, 0
        _, layers = cert
        J = complement_I(I)
        b, bc = J[0][0], J[0][1]
        op_b = "<=" if not bc else "<"
        I_tail = complement_I(union_with_le(b, J))

        seen = set()
        W = set(T_E)
        total_sz = 0
        for item in layers:
            if len(item) != 3:
                return False, 0
            L_tup, kind, sub_cert = item
            L_set = set(L_tup)
            if not L_set or len(L_set) != len(L_tup):
                return False, 0
            if not (L_set <= U_set) or (L_set & seen):
                return False, 0
            if kind == "A":
                if sub_cert[0] != "THRESH" or len(sub_cert) != 2:
                    return False, 0
                sigma = sub_cert[1]
                if not check_threshold_cert(L_set, eve_verts, E, w, W, op_b, b, sigma):
                    return False, 0
                sub_sz = sum(1 for u in L_set if u in eve_verts)
            elif kind == "B":
                if I_tail == EMPTY_I:
                    return False, 0
                ok, sub_sz = verify_cert(list(L_set), eve_verts, E, w, W, I_tail, sub_cert)
                if not ok:
                    return False, 0
            else:
                return False, 0
            total_sz += len(L_set) + sub_sz
            seen |= L_set
            W |= L_set
        if seen != U_set:
            return False, 0
        return True, total_sz


def check_threshold_cert(U_set, eve_verts, E, w, T_E, op, nu, sigma):
    if not isinstance(sigma, dict):
        return False
    allowed_targets = U_set | T_E
    for u in U_set:
        if u in eve_verts:
            if u not in sigma:
                return False
            v = sigma[u]
            if v not in E[u] or v not in allowed_targets:
                return False
        else:
            for v in E[u]:
                if v not in allowed_targets:
                    return False
    return bellman_ford_no_bad_cycle(list(U_set), eve_verts, E, w, sigma, op, nu)


# ---- Exact reference solver (Algorithm 1 + brute-force positional MP) ----

def mp_threshold_win_and_sigma(V, eve_verts, E, w, T_E, op, nu):
    if not V:
        return set(), {}
    V_set = set(V)
    bad = {u for u in V if u not in eve_verts and any(v not in V_set and v not in T_E for v in E[u])}
    eve_in_V = [u for u in V if u in eve_verts]
    choices = [[v for v in E[u] if v in V_set or v in T_E] for u in eve_in_V]
    for u, ch in zip(eve_in_V, choices):
        if not ch:
            bad.add(u)
    if bad:
        return mp_threshold_win_and_sigma([u for u in V if u not in bad], eve_verts, E, w, T_E, op, nu)

    def eval_sigma(sigma):
        adj = {u: [v for v in ([sigma[u]] if u in eve_verts else E[u]) if v in V_set] for u in V}
        reach = {u: {u} for u in V}
        for u in V:
            for v in adj[u]:
                reach[u].add(v)
        for k in V:
            for i in V:
                if k in reach[i]:
                    reach[i] |= reach[k]
        bad_v = set()
        seen = set()
        for u in V:
            if u in seen:
                continue
            scc = [v for v in V if v in reach[u] and u in reach[v]]
            seen.update(scc)
            if not bellman_ford_no_bad_cycle(scc, eve_verts, E, w, sigma, op, nu):
                bad_v.update(scc)
        return {u for u in V if not (reach[u] & bad_v)}

    win = set()
    best_sigma = {}
    for ch in itertools.product(*choices):
        sigma = dict(zip(eve_in_V, ch))
        ws = eval_sigma(sigma)
        if ws - win:
            for u in (ws - win):
                if u in eve_verts:
                    best_sigma[u] = sigma[u]
            win |= ws
    out_sigma = {u: best_sigma[u] for u in win if u in eve_verts}
    return win, out_sigma


def solve_and_build_cert(V, eve_verts, E, w, T_E, I):
    """Exact solver returning (W_eve, cert_for_W_eve)."""
    c = trans_count(I)
    if c == 0:
        if I == ALL_R:
            return max_closed_subset(V, eve_verts, E, T_E), ("EMPTY",)
        return set(), ("EMPTY",)
    s_seq, _ = indicator_seq(I)
    if s_seq[0] == 0:
        a, ac = I[0][0], I[0][1]
        op_a = ">=" if ac else ">"
        I_prime = union_with_le(a, I)
        cur = list(V)
        while cur:
            A_win, A_sig = mp_threshold_win_and_sigma(cur, eve_verts, E, w, T_E, op_a, a)
            B_win, B_cert = solve_and_build_cert(cur, eve_verts, E, w, T_E, I_prime)
            keep = A_win & B_win
            if len(keep) == len(cur):
                return set(cur), ("AND", A_sig, B_cert)
            cur = [u for u in cur if u in keep]
        return set(), None
    else:
        J = complement_I(I)
        b, bc = J[0][0], J[0][1]
        op_b = "<=" if not bc else "<"
        I_tail = complement_I(union_with_le(b, J))
        cur = list(V)
        W = set(T_E)
        layers = []
        while cur:
            A_win, A_sig = mp_threshold_win_and_sigma(cur, eve_verts, E, w, W, op_b, b)
            if A_win:
                layers.append((tuple(sorted(A_win)), "A", ("THRESH", A_sig)))
                W |= A_win
                cur = [u for u in cur if u not in A_win]
                continue
            if I_tail != EMPTY_I:
                B_win, B_cert = solve_and_build_cert(cur, eve_verts, E, w, W, I_tail)
                if B_win:
                    layers.append((tuple(sorted(B_win)), "B", B_cert))
                    W |= B_win
                    cur = [u for u in cur if u not in B_win]
                    continue
            break
        return set(V) - set(cur), ("LAYERS", layers)


def suite1_transition_count():
    print("\n[Suite 1] Lemma 1: Canonical normalization and transition count c(I)")
    cases = [
        ("empty", (), 0, 0),
        ("all_R", ((None, False, None, False),), 1, 0),
        ("ray_ge_0", ((mk_rat(0), True, None, False),), 1, 1),
        ("ray_lt_1", ((None, False, mk_rat(1), False),), 1, 1),
        ("singleton_0", ((mk_rat(0), True, mk_rat(0), True),), 1, 2),
        ("open_0_1", ((mk_rat(0), False, mk_rat(1), False),), 1, 2),
        ("Fig1_(0,1]U[2,inf)", ((mk_rat(0), False, mk_rat(1), True), (mk_rat(2), True, None, False)), 2, 3),
        ("Fig1_{1}U{2}", ((mk_rat(1), True, mk_rat(1), True), (mk_rat(2), True, mk_rat(2), True)), 2, 4),
        ("punctured_0_1_2", ((mk_rat(0), False, mk_rat(1), False), (mk_rat(1), False, mk_rat(2), False)), 2, 4),
        ("adjacent_merge", ((mk_rat(0), True, mk_rat(1), False), (mk_rat(1), True, mk_rat(2), True)), 2, 2),
        ("two_singletons", ((mk_rat(0), True, mk_rat(0), True), (mk_rat(2), True, mk_rat(2), True)), 2, 4),
        ("three_ints", ((mk_rat(-1), False, mk_rat(0), False), (mk_rat(1), True, mk_rat(2), False), (mk_rat(3), True, mk_rat(4), True)), 3, 6),
    ]
    for name, raw, r_in, exp_c in cases:
        I = normalize_I(raw)
        c = trans_count(I)
        cI = complement_I(I)
        assert c == exp_c, f"{name}: c={c}!={exp_c}"
        assert c <= 2 * r_in
        assert trans_count(cI) == c
        assert complement_I(cI) == I
        if c >= 1:
            s_seq, _ = indicator_seq(I)
            if s_seq[0] == 0:
                Ip = union_with_le(I[0][0], I)
                assert trans_count(Ip) == c - 1 and indicator_seq(Ip)[0][0] == 1
            else:
                J = complement_I(I)
                It = complement_I(union_with_le(J[0][0], J))
                assert trans_count(It) == c - 1 and indicator_seq(It)[0][0] == 0
        print(f"  {name}: c={c} (<= {2*r_in}) PASS")


def parity_to_interval_mpg(V, eve, E, omega):
    """Exact parity-game reduction (VoR Thm. 7 & Fig. 2, pp. 371-372)."""
    n = len(V)
    top = n if divmod(n, 2)[1] == 0 else n + 1
    I = normalize_I([(mk_rat(k), True, mk_rat(k + 1), False) for k in range(0, top + 1, 2)])
    Vp = []
    eve_p = set()
    Ep = {}
    wp = {}
    for v in V:
        p = omega[v]
        v0, vplus, vminus, vmain = (v, "0"), (v, "+"), (v, "-"), (v, "m")
        Vp.extend([v0, vplus, vminus, vmain])
        if divmod(p, 2)[1] == 0:
            eve_p.update([v0, vplus, vminus])
        if v in eve:
            eve_p.add(vmain)
        Ep[v0] = [vplus, vminus]
        wp[(v0, vplus)] = p
        wp[(v0, vminus)] = p
        Ep[vplus] = [vplus, vmain]
        wp[(vplus, vplus)] = p + 1
        wp[(vplus, vmain)] = p
        Ep[vminus] = [vminus, vmain]
        wp[(vminus, vminus)] = p - 1
        wp[(vminus, vmain)] = p
        Ep[vmain] = [(u, "0") for u in E[v]]
        for u in E[v]:
            wp[(vmain, (u, "0"))] = p
    return Vp, eve_p, Ep, wp, I


def solve_parity_exact(V, eve, E, omega):
    """Exact Zielonka parity-game solver."""
    def attr(sub, target, player_is_eve):
        A = set(target)
        changed = True
        while changed:
            changed = False
            for u in sub:
                if u in A:
                    continue
                nxts = [v for v in E[u] if v in sub]
                if not nxts:
                    continue
                is_p = (u in eve) == player_is_eve
                if (is_p and any(v in A for v in nxts)) or ((not is_p) and all(v in A for v in nxts)):
                    A.add(u)
                    changed = True
        return A

    def zielonka(sub):
        if not sub:
            return set(), set()
        d = min(omega[u] for u in sub)
        p_eve = (divmod(d, 2)[1] == 0)
        U = {u for u in sub if omega[u] == d}
        A = attr(sub, U, p_eve)
        w_e1, w_a1 = zielonka(sub - A)
        w_opp = w_a1 if p_eve else w_e1
        if not w_opp:
            return (sub, set()) if p_eve else (set(), sub)
        B = attr(sub, w_opp, not p_eve)
        w_e2, w_a2 = zielonka(sub - B)
        if p_eve:
            return w_e2, w_a2 | B
        return w_e2 | B, w_a2

    return zielonka(set(V))[0]


def suite2_certs_and_games():
    print("\n[Suite 2] Exact certificate construction, verification & size bounds")
    # 2a. Fig. 1 (VoR p. 370): q0 (Eve) loops 0 or goes 1 -> q1; q1 (Adam) loops 2 or goes 1 -> q0
    V1 = [0, 1]
    eve1 = {0}
    E1 = {0: [0, 1], 1: [0, 1]}
    w1 = {(0, 0): 0, (0, 1): 1, (1, 1): 2, (1, 0): 1}
    named = [
        ("Fig1_{1}U{2}", V1, eve1, E1, w1, normalize_I([(mk_rat(1), True, mk_rat(1), True), (mk_rat(2), True, mk_rat(2), True)]), {0, 1}),
        ("Fig1_(0,1]U[2,inf)", V1, eve1, E1, w1, normalize_I([(mk_rat(0), False, mk_rat(1), True), (mk_rat(2), True, None, False)]), {0, 1}),
        ("Fig1_[0,1)U[2,3)", V1, eve1, E1, w1, normalize_I([(mk_rat(0), True, mk_rat(1), False), (mk_rat(2), True, mk_rat(3), False)]), {0, 1}),
        ("Fig1_(0,1)U(2,3)", V1, eve1, E1, w1, normalize_I([(mk_rat(0), False, mk_rat(1), False), (mk_rat(2), False, mk_rat(3), False)]), set()),
        ("single_0_2_in_[0,0]U[2,2]", [0], {0}, {0: [0]}, {(0, 0): 0}, normalize_I([(mk_rat(0), True, mk_rat(0), True), (mk_rat(2), True, mk_rat(2), True)]), {0}),
        ("punctured_(0,1)U(1,2)", [0, 1], {0}, {0: [0, 1], 1: [0]}, {(0, 0): 0, (0, 1): 2, (1, 0): 2}, normalize_I([(mk_rat(0), False, mk_rat(1), False), (mk_rat(1), False, mk_rat(2), False)]), {0, 1}),
        ("tight_gap_(0,1/10)", [0], {0}, {0: [0, 0]}, {(0, 0): 0}, normalize_I([(mk_rat(0), False, mk_rat(1, 10), False)]), set()),
    ]
    Vt, evet, Et, wt = [0, 1], {0}, {0: [0, 1], 1: [0]}, {(0, 0): 0, (0, 1): 1, (1, 0): 1}
    named.append(("tight_gap_2v_(0,1/10)", Vt, evet, Et, wt, normalize_I([(mk_rat(0), False, mk_rat(1, 10), False)]), {0, 1}))
    Vk, evek, Ek, wk = [0, 1], {0}, {0: [0, 1], 1: [0, 1]}, {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 2}
    named.append(("killer_[0,1)U[2,3)", Vk, evek, Ek, wk, normalize_I([(mk_rat(0), True, mk_rat(1), False), (mk_rat(2), True, mk_rat(3), False)]), {0, 1}))
    wk3 = dict(wk)
    wk3[(1, 1)] = 3
    named.append(("killer_q1_loses_[0,1)U[2,3)", Vk, evek, Ek, wk3, normalize_I([(mk_rat(0), True, mk_rat(1), False), (mk_rat(2), True, mk_rat(3), False)]), {0}))

    for name, V, eve, E, w, I, exp_win in named:
        W_e, cert_e = solve_and_build_cert(V, eve, E, w, set(), I)
        assert W_e == exp_win, f"{name}: got {W_e}, expected {exp_win}"
        if W_e:
            ok, sz = verify_cert(list(W_e), eve, E, w, set(), I, cert_e)
            assert ok, f"{name}: Eve cert rejected!"
            assert sz <= 2 * trans_count(I) * len(W_e)
        W_a = set(V) - W_e
        if W_a:
            cI = complement_I(I)
            W_a2, cert_a = solve_and_build_cert(list(W_a), set(V) - eve, E, w, set(), cI)
            assert W_a2 == W_a, f"{name}: determinacy failed!"
            ok, sz = verify_cert(list(W_a), set(V) - eve, E, w, set(), cI, cert_a)
            assert ok, f"{name}: Adam cert rejected!"
            assert sz <= 2 * trans_count(cI) * len(W_a)
        print(f"  {name}: W_eve={sorted(W_e)} PASS")

    # 2b. Small parity-game reduction checks (VoR Thm. 7 & Fig. 2, pp. 371-372)
    pg_cases = [
        ("pg_2v_mix", [0, 1], {0}, {0: [0, 1], 1: [0, 1]}, {0: 1, 1: 2}),
        ("pg_2v_eve", [0, 1], {0}, {0: [0, 1], 1: [1]}, {0: 0, 1: 2}),
    ]
    for name, Vp0, eve0, E0, om0 in pg_cases:
        w_pg = solve_parity_exact(Vp0, eve0, E0, om0)
        Vp, eve_p, Ep, wp, I = parity_to_interval_mpg(Vp0, eve0, E0, om0)
        if name == "pg_2v_eve":
            W_e, cert_e = solve_and_build_cert(Vp, eve_p, Ep, wp, set(), I)
            assert {(v, "m") for v in w_pg} <= W_e
            ok, sz = verify_cert(list(W_e), eve_p, Ep, wp, set(), I, cert_e)
            assert ok and sz <= 2 * trans_count(I) * len(W_e)
            print(f"  {name}: parity win={sorted(w_pg)}, |W_e|={len(W_e)}, cert_sz={sz} PASS")
        else:
            assert w_pg == set()
            adam_p = set(Vp) - eve_p
            cI = complement_I(I)
            W_e, _ = solve_and_build_cert(Vp, eve_p, Ep, wp, set(), I)
            assert W_e == set()
            W_a, cert_a = solve_and_build_cert(Vp, adam_p, Ep, wp, set(), cI)
            assert W_a == set(Vp)
            ok, sz = verify_cert(list(W_a), adam_p, Ep, wp, set(), cI, cert_a)
            assert ok and sz <= 2 * trans_count(cI) * len(W_a)
            print(f"  {name}: parity win={sorted(w_pg)}, |W_a|={len(W_a)}, cert_sz={sz} PASS")

    # 2c. 300 randomized interval MPGs (verifying both Eve certs and Adam certs + bounds)
    rng = random.Random(14044856)

    def rand_I():
        k = rng.choice([2, 3, 4, 5, 6])
        pts = sort_rats(rng.sample([mk_rat(x, 2) for x in range(-4, 7)], k))
        segs = []
        i = 0
        if rng.randrange(10) < 3:
            segs.append((None, False, pts[0], rng.choice([True, False])))
            i = 1
        while i < len(pts):
            if i + 1 < len(pts) and rng.randrange(10) < 8:
                segs.append((pts[i], rng.choice([True, False]), pts[i + 1], rng.choice([True, False])))
                i += 2
            elif rng.randrange(10) < 3:
                segs.append((pts[i], True, pts[i], True))
                i += 1
            else:
                segs.append((pts[i], rng.choice([True, False]), None, False))
                break
        return normalize_I(tuple(segs))

    wins = losses = mixed = 0
    max_sz = 0
    for trial in range(300):
        n = rng.randint(2, 4)
        V = list(range(n))
        eve = {u for u in V if rng.randrange(2) == 0}
        E = {}
        w = {}
        for u in V:
            deg = rng.randint(1, min(3, n))
            nxts = rng.sample(V, deg)
            E[u] = nxts
            for v in nxts:
                w[(u, v)] = rng.randint(-2, 3)
        I = rand_I()
        W_e, cert_e = solve_and_build_cert(V, eve, E, w, set(), I)
        W_a = set(V) - W_e
        if W_e and W_a:
            mixed += 1
        elif W_e:
            wins += 1
        else:
            losses += 1
        if W_e:
            ok, sz = verify_cert(list(W_e), eve, E, w, set(), I, cert_e)
            assert ok, f"Trial {trial} Eve cert invalid!"
            assert sz <= 2 * trans_count(I) * len(W_e)
            if sz > max_sz:
                max_sz = sz
        if W_a:
            cI = complement_I(I)
            W_a2, cert_a = solve_and_build_cert(list(W_a), set(V) - eve, E, w, set(), cI)
            assert W_a2 == W_a, f"Trial {trial} determinacy mismatch!"
            ok, sz = verify_cert(list(W_a), set(V) - eve, E, w, set(), cI, cert_a)
            assert ok, f"Trial {trial} Adam cert invalid!"
            assert sz <= 2 * trans_count(cI) * len(W_a)
    print(f"  300/300 randomized interval MPGs exact (wins={wins}, losses={losses}, mixed={mixed}, max_sz={max_sz})")


def suite3_switching_simulation():
    print("\n[Suite 3] Lemma 3 exact integer-scaled switching-strategy simulation")
    # Simulate Fig. 1 (VoR p. 370) with I = (0, 1] U [2, inf) against Adam looping (1,1)
    # a = 0 not in I, n = 2, q = 1, eps = 1/2, b = 1, t = min((0+1)/2, 0 + 1/4) = 1/4
    V = [0, 1]
    W = 2
    tp, tq = mk_rat(1, 4)
    bound_c_sc = (len(V) + 1) * (W * tq + abs(tp))
    for adam_period in [1, 3, 10, 50]:
        v = 0
        S_sc = 0
        mode = "HIGH"
        adam_cnt = 0
        min_margin_sc = None
        switches = 0
        for k in range(1, 601):
            if v == 0:
                if mode == "HIGH":
                    nv = 0
                    wt = 0
                else:
                    nv = 1
                    wt = 1
            else:
                if adam_cnt < adam_period:
                    nv = 1
                    wt = 2
                    adam_cnt += 1
                else:
                    nv = 0
                    wt = 1
                    adam_cnt = 0
            S_sc += wt * tq
            v = nv
            # Lemma 3 bound scaled by tq: S * tq >= tp * k - (n+1) * (W * tq + |tp|)
            margin_sc = S_sc - (tp * k - bound_c_sc)
            assert margin_sc >= 0, f"Bound violated at period={adam_period}, k={k}: margin_sc={margin_sc}"
            if min_margin_sc is None or margin_sc < min_margin_sc:
                min_margin_sc = margin_sc
            if mode == "HIGH" and S_sc < tp * k:
                mode = "LOW"
                switches += 1
            elif mode == "LOW" and S_sc >= tp * k:
                mode = "HIGH"
                switches += 1
        final_avg = mk_rat(S_sc, 600 * tq)
        min_margin = mk_rat(min_margin_sc, tq)
        print(f"  Fig1 period={adam_period}: 600 steps OK, final S/k={rat_str(final_avg)}, switches={switches}, min_margin={rat_str(min_margin)}")

    # Tight gap 2v game with I = (0, 1/10): eps = 1/2, b = 1/10, t = min(1/20, 1/4) = 1/20
    tp2, tq2 = mk_rat(1, 20)
    bound_c2_sc = 3 * (1 * tq2 + abs(tp2))
    v, S_sc, mode, switches = 0, 0, "HIGH", 0
    for k in range(1, 601):
        if v == 0:
            if mode == "HIGH":
                nv, wt = 0, 0
            else:
                nv, wt = 1, 1
        else:
            nv, wt = 0, 1
        S_sc += wt * tq2
        v = nv
        assert S_sc >= tp2 * k - bound_c2_sc
        if mode == "HIGH" and S_sc < tp2 * k:
            mode = "LOW"
            switches += 1
        elif mode == "LOW" and S_sc >= tp2 * k:
            mode = "HIGH"
            switches += 1
    avg2 = mk_rat(S_sc, 600 * tq2)
    assert rat_le(mk_rat(1, 30), avg2) and rat_le(avg2, mk_rat(1, 15))
    print(f"  tight_gap (0, 1/10): 600 steps OK, final S/k={rat_str(avg2)} in (0, 1/10), switches={switches}")


def suite4_corruption_tests():
    print("\n[Suite 4] Adversarial certificate corruption rejection tests")
    # Game: Fig. 1 (VoR p. 370) with I = (0, 1] U [2, inf)
    V = [0, 1]
    eve = {0}
    E = {0: [0, 1], 1: [0, 1]}
    w = {(0, 0): 0, (0, 1): 1, (1, 1): 2, (1, 0): 1}
    I_fig1 = normalize_I([(mk_rat(0), False, mk_rat(1), True), (mk_rat(2), True, None, False)])
    good = ("AND", {0: 1}, ("LAYERS", [((0,), "A", ("THRESH", {0: 0})), ((1,), "B", ("AND", {}, ("EMPTY",)))]))
    ok, _ = verify_cert(V, eve, E, w, set(), I_fig1, good)
    assert ok, "Valid Fig. 1 cert was rejected!"

    # 1. Tamper outer sigma_1 to 0 -> 0 (weight 0 fails strict > 0!)
    bad1 = ("AND", {0: 0}, good[2])
    assert not verify_cert(V, eve, E, w, set(), I_fig1, bad1)[0]
    # 2. Reverse layer order (put {1} before {0}: Adam edge 1 -> 0 leaves {1}!)
    bad2 = ("AND", {0: 1}, ("LAYERS", [((1,), "B", ("AND", {}, ("EMPTY",))), ((0,), "A", ("THRESH", {0: 0}))]))
    assert not verify_cert(V, eve, E, w, set(), I_fig1, bad2)[0]
    # 3. Omit vertex 1 from layer partition
    bad3 = ("AND", {0: 1}, ("LAYERS", [((0,), "A", ("THRESH", {0: 0}))]))
    assert not verify_cert(V, eve, E, w, set(), I_fig1, bad3)[0]
    # 4. Label {0} as kind B (for [2, inf), weight 0 fails!)
    bad4 = ("AND", {0: 1}, ("LAYERS", [((0,), "B", ("AND", {0: 0}, ("EMPTY",))), ((1,), "B", ("AND", {}, ("EMPTY",)))]))
    assert not verify_cert(V, eve, E, w, set(), I_fig1, bad4)[0]
    # 5. Tamper killer_q1_loses where w(1,1)=3 fails < 3!
    wk3 = {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 3}
    I_k = normalize_I([(mk_rat(0), True, mk_rat(1), False), (mk_rat(2), True, mk_rat(3), False)])
    bad5 = ("AND", {0: 0}, ("LAYERS", [((0,), "A", ("THRESH", {0: 0})), ((1,), "B", ("AND", {}, ("LAYERS", [((1,), "A", ("THRESH", {}))])))]))
    assert not verify_cert(V, eve, E, wk3, set(), I_k, bad5)[0]
    # 6. Duplicate vertex across layers
    bad6 = ("AND", {0: 1}, ("LAYERS", [((0,), "A", ("THRESH", {0: 0})), ((0, 1), "B", ("AND", {0: 1}, ("EMPTY",)))]))
    assert not verify_cert(V, eve, E, w, set(), I_fig1, bad6)[0]
    # 7. Non-closed U = {0} on I = R (Adam edge 0 -> 1 leaves U U T_E!)
    E_nc = {0: [1], 1: [1]}
    w_nc = {(0, 1): 0, (1, 1): 0}
    assert solve_and_build_cert([0], set(), E_nc, w_nc, set(), ALL_R)[0] == set()
    assert not verify_cert([0], set(), E_nc, w_nc, set(), ALL_R, ("EMPTY",))[0]
    print("  7/7 adversarial certificate corruptions rejected: PASS")


if __name__ == "__main__":
    print("=== Verifying hunter-1404.4856-interval-mpg-npconp ===")
    self_check()
    suite1_transition_count()
    suite2_certs_and_games()
    suite3_switching_simulation()
    suite4_corruption_tests()
    print("\nALL SUITES PASS")
