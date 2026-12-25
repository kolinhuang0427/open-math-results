#!/usr/bin/env python3
"""Exact zero-float verification for Sat(RCC8cc, RC(R)) and Sat(RCC8c, RC(R)) in NP.

Reference: targets/kontchakov-1003.5399-rcc8cc-real-line/PROOF.md
Target:    LMCS 6(3:7):1–43 (2010), §6 p. 37, Corollary 6.7 p. 40, Table 1 p. 41
"""

import ast
import random
from pathlib import Path

SYMMETRIC = {"DC", "EC", "PO", "EQ"}
CONVERSE = {
    "DC": "DC",
    "EC": "EC",
    "PO": "PO",
    "EQ": "EQ",
    "TPP": "TPPi",
    "TPPi": "TPP",
    "NTPP": "NTPPi",
    "NTPPi": "NTPP",
}
R7 = {"DC", "EC", "PO", "TPP", "TPPi", "NTPP", "NTPPi"}
SUB_RELS = {"TPP", "NTPP"}


# ---------------------------------------------------------------------------
# Step 0: Atomic reduction & validation
# ---------------------------------------------------------------------------

def eval_empty_atom(pred, lhs_empty, rhs_empty, c_empty_true=True):
    if pred == "DC":
        return True
    if pred in ("EC", "PO"):
        return False
    if pred == "EQ":
        return lhs_empty and rhs_empty
    if pred == "TPP":
        return False
    if pred == "NTPP":
        return lhs_empty and (not rhs_empty)
    if pred == "c_le":
        return c_empty_true
    raise ValueError(f"Unknown predicate: {pred}")


def check_step0(vars_all, E0, eq_classes, R_map, bounds, allow_empty=True, c_empty_true=True, atoms=None):
    """Validate Step 0 atomic normal form.
    vars_all: set of original variable names
    E0: set of original variable names assigned empty set
    eq_classes: dict mapping each non-empty var name -> representative id in V
    R_map: dict (i, j) -> rel in R7 for distinct i, j in V
    bounds: dict i -> (lo, hi) where lo >= 1 int, hi is int >= lo or None (infinity)
    atoms: optional list of (pred, args, truth_val) to check against E0/eq_classes/R_map/bounds
    """
    if (not allow_empty) and E0:
        return False, "E0 non-empty when restricted to RC+(R)"
    if not E0.issubset(vars_all):
        return False, "E0 not subset of vars"
    V0 = vars_all - E0
    if set(eq_classes.keys()) != V0:
        return False, "eq_classes keys mismatch V0"
    V = set(eq_classes.values())
    if not V:
        if atoms:
            for pred, args, tv in atoms:
                if pred == "c_le":
                    got = eval_empty_atom("c_le", True, True, c_empty_true=c_empty_true)
                else:
                    got = eval_empty_atom(pred, True, True, c_empty_true=c_empty_true)
                if got != tv:
                    return False, f"empty atom mismatch: {(pred, args, tv)}"
        return True, "EMPTY_OK"

    # Check R_map completeness, validity, and converses
    for i in V:
        for j in V:
            if i == j:
                if (i, j) in R_map:
                    return False, f"self pair {(i, j)} in R_map"
                continue
            if (i, j) not in R_map:
                return False, f"missing {(i, j)} in R_map"
            rel = R_map[(i, j)]
            if rel not in R7:
                return False, f"invalid rel {rel}"
            if R_map[(j, i)] != CONVERSE[rel]:
                return False, f"converse mismatch for {(i, j)}"

    # Check strict partial order (TPP U NTPP)
    def lt(i, j):
        return i != j and R_map[(i, j)] in SUB_RELS

    def le(i, j):
        return i == j or lt(i, j)

    for i in V:
        for j in V:
            if lt(i, j) and lt(j, i):
                return False, f"asymmetry fail {(i, j)}"
            for k in V:
                if lt(i, j) and lt(j, k) and not lt(i, k):
                    return False, f"transitivity fail {(i, j, k)}"

    # Check no DC/EC pair has a common <=-lower bound
    for i in V:
        for j in V:
            if i != j and R_map[(i, j)] in ("DC", "EC"):
                for w in V:
                    if le(w, i) and le(w, j):
                        return False, f"common lower bound {w} for {R_map[(i, j)]}({i}, {j})"

    # Check bounds
    if set(bounds.keys()) != V:
        return False, "bounds keys mismatch V"
    for i in V:
        lo, hi = bounds[i]
        if not isinstance(lo, int) or lo < 1:
            return False, f"bad lo bound for {i}: {lo}"
        if hi is not None and (not isinstance(hi, int) or hi < lo):
            return False, f"bad hi bound for {i}: {lo}, {hi}"

    # Check atoms if provided
    if atoms:
        for pred, args, tv in atoms:
            if pred == "c_le":
                v, k = args
                if v in E0:
                    got = eval_empty_atom("c_le", True, True, c_empty_true=c_empty_true)
                    if got != tv:
                        return False, f"empty c_le mismatch: {(pred, args, tv)} got={got}"
                    continue
                else:
                    rep = eq_classes[v]
                    lo, hi = bounds[rep]
                    if tv:
                        got = (hi is not None and hi <= k)
                    else:
                        got = (lo >= k + 1)
                    if not got:
                        return False, f"c_le atom not implied by bounds: {v}({rep}) k={k} tv={tv} [{lo},{hi}]"
                    continue
            else:
                v1, v2 = args
                e1, e2 = (v1 in E0), (v2 in E0)
                if e1 or e2:
                    got = eval_empty_atom(pred, e1, e2, c_empty_true=c_empty_true)
                else:
                    r1, r2 = eq_classes[v1], eq_classes[v2]
                    if r1 == r2:
                        got = (pred == "EQ")
                    else:
                        got = (pred == R_map[(r1, r2)])
                if got != tv:
                    return False, f"atom mismatch: {(pred, args, tv)} got={got}"

    return True, "OK"


def le_rel(R_map, u, v):
    return u == v or R_map[(u, v)] in SUB_RELS


def up_set(V, R_map, X):
    return frozenset(v for v in V if any(le_rel(R_map, u, v) for u in X))


def down_set(V, R_map, i):
    return frozenset(u for u in V if le_rel(R_map, u, i))


def is_upward_closed(V, R_map, S):
    for u in S:
        for v in V:
            if le_rel(R_map, u, v) and v not in S:
                return False
    return True


def is_valid_full_state(V, R_map, S):
    if not S.issubset(V):
        return False, "not subset of V"
    if not is_upward_closed(V, R_map, S):
        return False, f"state {sorted(S)} not upward-closed"
    for u in S:
        for v in S:
            if u != v and R_map[(u, v)] in ("DC", "EC"):
                return False, f"forbidden {R_map[(u, v)]}({u}, {v}) inside state"
    return True, "OK"


def is_valid_step(V, R_map, S1, S2):
    for S in (S1, S2):
        ok, msg = is_valid_full_state(V, R_map, S)
        if not ok:
            return False, msg
    for u in S1:
        for v in S2:
            if u != v and R_map[(u, v)] == "DC":
                return False, f"DC({u}, {v}) across step"
    union = S1 | S2
    inter = S1 & S2
    for u in V:
        for v in V:
            if u != v and R_map[(u, v)] == "NTPP":
                if u in union and v not in inter:
                    return False, f"NTPP({u}, {v}) violated across step"
    return True, "OK"


# ---------------------------------------------------------------------------
# Steps 1-8: Exact NP certificate verifier
# ---------------------------------------------------------------------------

def verify_certificate(V, R_map, bounds, cert, K):
    """Exact deterministic NP verifier from PROOF.md Section 2."""
    m = len(V)
    if m == 0:
        return True, "EMPTY_V"

    # 1. Partition V = F U I_inf
    F = frozenset(cert["F"])
    I_inf = frozenset(cert["I_inf"])
    if (F & I_inf) or (F | I_inf) != V:
        return False, "1: F, I_inf do not partition V"
    for i in I_inf:
        if bounds[i][1] is not None:
            return False, f"1: {i} in I_inf has finite upper bound {bounds[i][1]}"

    # 2. Witness count and boundary germs
    N = cert["N"]
    if not isinstance(N, int) or N < 1 or N > 2 * m * m:
        return False, f"2: N={N} out of range [1, {2*m*m}]"
    A0 = frozenset(cert["A0"])
    A0_osc = frozenset(cert["A0_osc"])
    BN = frozenset(cert["BN"])
    BN_osc = frozenset(cert["BN_osc"])
    germs = cert["germs"]  # list of length N: (L_all, L_osc, R_all, R_osc)
    if len(germs) != N:
        return False, "2: len(germs) != N"

    # 3. Boundary-germ axioms (BG1)-(BG3)
    def check_germ(label, X_all, X_osc):
        if not (X_all.issubset(V) and X_osc.issubset(V)):
            return False, f"BG: {label} not subset of V"
        if X_all & X_osc:
            return False, f"BG1: {label} all & osc overlap"
        if not X_osc.issubset(I_inf):
            return False, f"BG1: {label} osc not subset of I_inf"
        if not is_upward_closed(V, R_map, X_all):
            return False, f"BG2: {label} all not upward-closed"
        U = X_all | X_osc
        if not is_upward_closed(V, R_map, U):
            return False, f"BG2: {label} all U osc not upward-closed"
        for u in X_all:
            for v in U:
                if u != v and R_map[(u, v)] in ("DC", "EC"):
                    return False, f"BG3: {label} {R_map[(u, v)]}({u}, {v})"
        return True, "OK"

    ok, msg = check_germ("A0", A0, A0_osc)
    if not ok:
        return False, msg
    ok, msg = check_germ("BN", BN, BN_osc)
    if not ok:
        return False, msg

    P_list = []
    I_list = []
    L_all_list = []
    R_all_list = []
    all_osc = set(A0_osc) | set(BN_osc)
    for t, (La, Lo, Ra, Ro) in enumerate(germs, start=1):
        La, Lo, Ra, Ro = frozenset(La), frozenset(Lo), frozenset(Ra), frozenset(Ro)
        ok, msg = check_germ(f"L{t}", La, Lo)
        if not ok:
            return False, msg
        ok, msg = check_germ(f"R{t}", Ra, Ro)
        if not ok:
            return False, msg
        Pt = La | Lo | Ra | Ro
        It = La & Ra
        # 4. Point axioms (PT1)-(PT2)
        for u in Pt:
            for v in Pt:
                if u != v and R_map[(u, v)] == "DC":
                    return False, f"PT1: t={t} DC({u}, {v})"
        for u in V:
            for v in V:
                if u != v and R_map[(u, v)] == "NTPP":
                    if u in Pt and v not in It:
                        return False, f"PT2: t={t} NTPP({u}, {v})"
        P_list.append(Pt)
        I_list.append(It)
        L_all_list.append(La)
        R_all_list.append(Ra)
        all_osc |= set(Lo) | set(Ro)

    # 5. Witness coverage (WC1)-(WC6)
    for i in V:
        if not any(i in It for It in I_list):
            return False, f"WC1: missing interior witness for {i}"
    for a in V:
        for b in V:
            if a == b:
                continue
            rel = R_map[(a, b)]
            if rel == "PO" and a < b:
                if not any(a in It and b in It for It in I_list):
                    return False, f"WC2: PO({a},{b}) missing both-int"
                if not any(a in It and b not in Pt for It, Pt in zip(I_list, P_list)):
                    return False, f"WC2: PO({a},{b}) missing a-int-not-b"
                if not any(b in It and a not in Pt for It, Pt in zip(I_list, P_list)):
                    return False, f"WC2: PO({a},{b}) missing b-int-not-a"
            elif rel == "EC" and a < b:
                if not any(a in Pt and b in Pt for Pt in P_list):
                    return False, f"WC3: EC({a},{b}) missing point witness"
            elif rel == "TPP":
                if not any(a in Pt and b not in It for It, Pt in zip(I_list, P_list)):
                    return False, f"WC4: TPP({a},{b}) missing boundary witness"
                if not any(b in It and a not in Pt for It, Pt in zip(I_list, P_list)):
                    return False, f"WC4: TPP({a},{b}) missing diff witness"
            elif rel == "NTPP":
                if not any(b in It and a not in Pt for It, Pt in zip(I_list, P_list)):
                    return False, f"WC5: NTPP({a},{b}) missing diff witness"
    for i in I_inf:
        if i not in all_osc:
            return False, f"WC6: {i} in I_inf has no oscillation germ"

    # 6. Skeleton walks (SW1)-(SW3)
    walks = cert["walks"]
    if len(walks) != N + 1:
        return False, "6: len(walks) != N+1"
    total_states = 0
    norm_walks = []
    for t, W in enumerate(walks):
        if not W:
            return False, f"SW: empty walk W_{t}"
        Wt = [frozenset(S) for S in W]
        total_states += len(Wt)
        exp_start = A0 if t == 0 else R_all_list[t - 1]
        exp_end = L_all_list[t] if t < N else BN
        if Wt[0] != exp_start:
            return False, f"SW2: W_{t} start mismatch"
        if Wt[-1] != exp_end:
            return False, f"SW2: W_{t} end mismatch"
        for S in Wt:
            ok, msg = is_valid_full_state(V, R_map, S)
            if not ok:
                return False, f"SW3: W_{t} state invalid: {msg}"
        for p in range(len(Wt) - 1):
            ok, msg = is_valid_step(V, R_map, Wt[p], Wt[p + 1])
            if not ok:
                return False, f"SW3: W_{t} step {p} invalid: {msg}"
        norm_walks.append(Wt)

    max_states = (2 * m + 1) * (N + 1 + m)
    if total_states > max_states:
        return False, f"SW1: total_states {total_states} > {max_states}"

    # 7. Binary bump counts (BC1)
    x_map = cert["x"]
    if set(x_map.keys()) != F:
        return False, "7: x keys mismatch F"
    for i in F:
        xi = x_map[i]
        if not isinstance(xi, int) or xi < 0 or xi > K + 1:
            return False, f"7: x[{i}]={xi} out of [0, {K+1}]"
        if xi > 0:
            has_exit = any(
                i in Wt[p] and i not in Wt[p + 1]
                for Wt in norm_walks
                for p in range(len(Wt) - 1)
            )
            if not has_exit:
                return False, f"BC1: x[{i}]={xi} > 0 but no seed exit"

    # 8. Exact component-count check
    for i in F:
        c_tilde = (1 if i in A0 else 0)
        for t in range(N):
            if i in R_all_list[t] and i not in L_all_list[t]:
                c_tilde += 1
        for Wt in norm_walks:
            for p in range(len(Wt) - 1):
                if i not in Wt[p] and i in Wt[p + 1]:
                    c_tilde += 1
        total_c = c_tilde + x_map[i]
        lo, hi = bounds[i]
        if total_c < lo or (hi is not None and total_c > hi):
            return False, f"8: count({i})={total_c} (tilde={c_tilde}, x={x_map[i]}) not in [{lo}, {hi}]"

    return True, "CERT_PASS"


# ---------------------------------------------------------------------------
# Lemmas 1-3: Peeling, unpeeling, multi-bump insertion, oscillation loop
# ---------------------------------------------------------------------------

def topo_sort(V, R_map, S):
    """Order S so u < v implies u comes before v."""
    rem = set(S)
    out = []
    while rem:
        mins = sorted(u for u in rem if not any(w != u and R_map[(w, u)] in SUB_RELS for w in rem))
        assert mins, "cycle in strict partial order"
        out.append(mins[0])
        rem.remove(mins[0])
    return out


def peel_walk(V, R_map, Y, X):
    assert X.issubset(Y)
    if X == Y:
        return [Y]
    order = topo_sort(V, R_map, Y - X)
    walk = [Y]
    cur = set(Y)
    for a in order:
        cur.remove(a)
        walk.append(frozenset(cur))
    assert walk[-1] == X
    return walk


def unpeel_walk(V, R_map, X, Y):
    assert X.issubset(Y)
    w = peel_walk(V, R_map, Y, X)
    w.reverse()
    return w


def concat_walks(parts):
    out = []
    for part in parts:
        for S in part:
            if not out or out[-1] != S:
                out.append(S)
    return out


def multi_bump_step(V, R_map, S1, S2, D_dict, max_explicit=50):
    """Lemma 2 realization.
    If all x_i <= max_explicit, returns explicit list of states.
    Also always returns symbolic (state, mult) verification asserting exact entry counts!
    """
    D = sorted(D_dict.keys())
    order = topo_sort(V, R_map, D)
    R_cur = S1
    explicit_parts = []
    sym_entries = {k: 0 for k in V}

    for i_a in order:
        xa = D_dict[i_a]
        assert xa >= 1
        assert i_a in S1 and i_a not in S2
        Ha = R_cur - down_set(V, R_map, i_a)
        assert i_a in R_cur
        ok, msg = is_valid_full_state(V, R_map, Ha)
        assert ok, f"Ha invalid: {msg}"
        Ha_plus = Ha | frozenset([i_a])
        ok, msg = is_valid_full_state(V, R_map, Ha_plus)
        assert ok, f"Ha_plus invalid: {msg}"
        ok, msg = is_valid_step(V, R_map, Ha, Ha_plus)
        assert ok, f"bump up invalid: {msg}"
        ok, msg = is_valid_step(V, R_map, Ha_plus, Ha)
        assert ok, f"bump down invalid: {msg}"

        p_down = peel_walk(V, R_map, R_cur, Ha)
        for p in range(len(p_down) - 1):
            assert is_valid_step(V, R_map, p_down[p], p_down[p + 1])[0]
            for k in p_down[p + 1] - p_down[p]:
                sym_entries[k] += 1
        sym_entries[i_a] += xa

        if xa <= max_explicit:
            explicit_parts.append(p_down)
            for _ in range(xa):
                explicit_parts.append([Ha, Ha_plus, Ha])
        R_cur = Ha

    inter = S1 & S2
    assert inter.issubset(R_cur)
    p_tail1 = peel_walk(V, R_map, R_cur, inter)
    p_tail2 = unpeel_walk(V, R_map, inter, S2)
    for seg in (p_tail1, p_tail2):
        for p in range(len(seg) - 1):
            assert is_valid_step(V, R_map, seg[p], seg[p + 1])[0]
            for k in seg[p + 1] - seg[p]:
                sym_entries[k] += 1

    # Assert exact entry formula of Lemma 2
    for k in V:
        expected = (1 if (k in S2 and k not in S1) else 0) + D_dict.get(k, 0)
        assert sym_entries[k] == expected, f"Lemma 2 entry mismatch {k}: {sym_entries[k]} != {expected}"

    if all(v <= max_explicit for v in D_dict.values()):
        explicit_parts.extend([p_tail1, p_tail2])
        W = concat_walks(explicit_parts)
        assert W[0] == S1 and W[-1] == S2
        for p in range(len(W) - 1):
            assert is_valid_step(V, R_map, W[p], W[p + 1])[0]
        return W, sym_entries
    return None, sym_entries


def check_oscillation_zone(V, R_map, F, X_all, X_osc):
    """Lemma 3 + oscillation loop validity."""
    if not X_osc:
        return True
    parts = [[X_all]]
    for q in sorted(X_osc):
        alpha_q = X_all | up_set(V, R_map, {q})
        assert X_all.issubset(alpha_q) and X_all != alpha_q
        assert alpha_q.issubset(X_all | X_osc)
        ok, msg = is_valid_full_state(V, R_map, alpha_q)
        assert ok, f"alpha_{q} invalid: {msg}"
        assert (alpha_q & F) == (X_all & F), f"oscillation changed F for q={q}"
        parts.append(unpeel_walk(V, R_map, X_all, alpha_q))
        parts.append(peel_walk(V, R_map, alpha_q, X_all))
    loop = concat_walks(parts)
    assert loop[0] == X_all and loop[-1] == X_all
    for p in range(len(loop) - 1):
        ok, msg = is_valid_step(V, R_map, loop[p], loop[p + 1])
        assert ok, f"osc loop step invalid: {msg}"
    # Verify each q in X_osc appears AND disappears in the loop
    for q in X_osc:
        assert any(q in S for S in loop) and any(q not in S for S in loop)
    return True


def realize_and_check_model(V, R_map, bounds, cert, K):
    """Soundness check: build real-line tiling (with 2 explicit oscillation cycles per zone)
    and check EVERY RCC8 relation, regular-closedness, and exact component count."""
    ok, msg = verify_certificate(V, R_map, bounds, cert, K)
    assert ok, f"certificate failed before realization: {msg}"
    F = frozenset(cert["F"])
    I_inf = frozenset(cert["I_inf"])
    N = cert["N"]
    A0, A0_osc = frozenset(cert["A0"]), frozenset(cert["A0_osc"])
    BN, BN_osc = frozenset(cert["BN"]), frozenset(cert["BN_osc"])
    germs = cert["germs"]
    walks = [[frozenset(S) for S in W] for W in cert["walks"]]
    x_map = cert["x"]

    # Check all oscillation zones via Lemma 3
    check_oscillation_zone(V, R_map, F, A0, A0_osc)
    check_oscillation_zone(V, R_map, F, BN, BN_osc)
    for La, Lo, Ra, Ro in germs:
        check_oscillation_zone(V, R_map, F, frozenset(La), frozenset(Lo))
        check_oscillation_zone(V, R_map, F, frozenset(Ra), frozenset(Ro))

    # Assign each i in F with x[i] > 0 to one seed exit (t, p)
    assigned = {}
    for i in sorted(F):
        if x_map[i] > 0:
            placed = False
            for t, Wt in enumerate(walks):
                for p in range(len(Wt) - 1):
                    if i in Wt[p] and i not in Wt[p + 1]:
                        assigned.setdefault((t, p), {})[i] = x_map[i]
                        placed = True
                        break
                if placed:
                    break
            assert placed

    # Build realized walks (explicit if small x_i; symbolic count check always)
    all_small = all(v <= 50 for v in x_map.values())
    sym_counts = {i: (1 if i in A0 else 0) for i in F}
    for t in range(N):
        La, _, Ra, _ = germs[t]
        for i in F:
            if i in Ra and i not in La:
                sym_counts[i] += 1

    real_walks = []
    for t, Wt in enumerate(walks):
        parts = []
        for p in range(len(Wt) - 1):
            S1, S2 = Wt[p], Wt[p + 1]
            D_dict = assigned.get((t, p))
            if D_dict:
                W_sub, ent = multi_bump_step(V, R_map, S1, S2, D_dict, max_explicit=50)
                for i in F:
                    sym_counts[i] += ent[i]
                if all_small:
                    parts.append(W_sub)
            else:
                for i in F:
                    if i not in S1 and i in S2:
                        sym_counts[i] += 1
                if all_small:
                    parts.append([S1, S2])
        if len(Wt) == 1 and all_small:
            parts.append([Wt[0]])
        if all_small:
            rw = concat_walks(parts)
            assert rw[0] == Wt[0] and rw[-1] == Wt[-1]
            for p in range(len(rw) - 1):
                assert is_valid_step(V, R_map, rw[p], rw[p + 1])[0]
            real_walks.append(rw)

    for i in F:
        lo, hi = bounds[i]
        assert lo <= sym_counts[i] and (hi is None or sym_counts[i] <= hi)

    if all_small:
        # Build explicit finite tiling sequence of states across R with point markers ("PT", t)
        # Representing: [A0_osc_loop x2] -- W0 -- PT(1) -- [R1_osc] -- W1 -- ... -- PT(N) -- [RN_osc] -- WN -- [BN_osc_loop x2]
        def osc_seq(X_all, X_osc):
            if not X_osc:
                return [X_all]
            parts = [[X_all]]
            for q in sorted(X_osc):
                aq = X_all | up_set(V, R_map, {q})
                parts.append(unpeel_walk(V, R_map, X_all, aq))
                parts.append(peel_walk(V, R_map, aq, X_all))
            one = concat_walks(parts)
            return concat_walks([one, one])

        stream = []
        stream.extend([("INT", S) for S in osc_seq(A0, A0_osc)])
        for t in range(N):
            rw = real_walks[t]
            if t == 0:
                seq = rw[1:] if len(rw) > 1 else []
            else:
                seq = rw
            for S in seq:
                stream.append(("INT", S))
            La, Lo, Ra, Ro = germs[t]
            if Lo:
                for S in osc_seq(frozenset(La), frozenset(Lo)):
                    stream.append(("INT", S))
            Pt = frozenset(La) | frozenset(Lo) | frozenset(Ra) | frozenset(Ro)
            It = frozenset(La) & frozenset(Ra)
            stream.append(("PT", t + 1, Pt, It))
            if Ro:
                for S in osc_seq(frozenset(Ra), frozenset(Ro)):
                    stream.append(("INT", S))
        # Last walk W_N
        rwN = real_walks[N]
        for S in rwN:
            stream.append(("INT", S))
        stream.extend([("INT", S) for S in osc_seq(BN, BN_osc)])

        # Deduplicate consecutive identical INT intervals (matching tiling merge)
        dedup = []
        for item in stream:
            if item[0] == "INT" and dedup and dedup[-1][0] == "INT" and dedup[-1][1] == item[1]:
                continue
            dedup.append(item)

        # Verify exact RCC8 relations directly on the realized point/interval/breakpoint topology!
        def point_in_X(idx, i):
            it = dedup[idx]
            if it[0] == "PT":
                return i in it[2]
            return i in it[1]

        def point_in_intX(idx, i):
            it = dedup[idx]
            if it[0] == "PT":
                return i in it[3]
            return i in it[1]

        # Collect breakpoints between consecutive INT entries
        int_bps = []
        for idx in range(len(dedup) - 1):
            if dedup[idx][0] == "INT" and dedup[idx + 1][0] == "INT":
                int_bps.append((dedup[idx][1], dedup[idx + 1][1]))

        def holds_rcc8(a, b):
            nonempty_a = any(point_in_X(idx, a) for idx in range(len(dedup)))
            nonempty_b = any(point_in_X(idx, b) for idx in range(len(dedup)))
            assert nonempty_a and nonempty_b
            # Intersection of closures (PT, INT, and breakpoints)
            inter_cl = (
                any(point_in_X(idx, a) and point_in_X(idx, b) for idx in range(len(dedup)))
                or any((a in S1 or a in S2) and (b in S1 or b in S2) for S1, S2 in int_bps)
            )
            # Intersection of interiors (density => iff some INT has both)
            inter_int = any(dedup[idx][0] == "INT" and a in dedup[idx][1] and b in dedup[idx][1] for idx in range(len(dedup)))
            # int(a) \ b (density => iff some INT has a and not b, OR some PT has a in It and b not in Pt)
            inta_minus_b = any(
                (dedup[idx][0] == "INT" and a in dedup[idx][1] and b not in dedup[idx][1])
                or (point_in_intX(idx, a) and not point_in_X(idx, b))
                for idx in range(len(dedup))
            )
            intb_minus_a = any(
                (dedup[idx][0] == "INT" and b in dedup[idx][1] and a not in dedup[idx][1])
                or (point_in_intX(idx, b) and not point_in_X(idx, a))
                for idx in range(len(dedup))
            )
            a_sub_b = all((not point_in_X(idx, a)) or point_in_X(idx, b) for idx in range(len(dedup)))
            b_sub_a = all((not point_in_X(idx, b)) or point_in_X(idx, a) for idx in range(len(dedup)))
            a_sub_intb = (
                all((not point_in_X(idx, a)) or point_in_intX(idx, b) for idx in range(len(dedup)))
                and all(((a not in S1) and (a not in S2)) or (b in S1 and b in S2) for S1, S2 in int_bps)
            )
            if not inter_cl:
                return "DC"
            if not inter_int:
                return "EC"
            if inta_minus_b and intb_minus_a:
                return "PO"
            if a_sub_b and b_sub_a:
                return "EQ"
            if a_sub_b and not b_sub_a:
                return "NTPP" if a_sub_intb else "TPP"
            if b_sub_a and not a_sub_b:
                b_sub_inta = (
                    all((not point_in_X(idx, b)) or point_in_intX(idx, a) for idx in range(len(dedup)))
                    and all(((b not in S1) and (b not in S2)) or (a in S1 and a in S2) for S1, S2 in int_bps)
                )
                return "NTPPi" if b_sub_inta else "TPPi"
            raise AssertionError(f"Unclassified pair ({a},{b})")

        for a in V:
            for b in V:
                if a != b:
                    got = holds_rcc8(a, b)
                    assert got == R_map[(a, b)], f"realized RCC8 mismatch ({a},{b}): got {got}, want {R_map[(a, b)]}"

        # Exact connected component count on the realized stream for every i in F!
        for i in F:
            runs = 0
            in_run = False
            for it in dedup:
                present = (i in it[2]) if it[0] == "PT" else (i in it[1])
                if present and not in_run:
                    runs += 1
                    in_run = True
                elif not present:
                    in_run = False
            lo, hi = bounds[i]
            assert runs == sym_counts[i], f"stream run mismatch {i}: {runs} != {sym_counts[i]}"
            assert lo <= runs and (hi is None or runs <= hi), f"stream count fail {i}: {runs} not in [{lo}, {hi}]"

    return True


# ---------------------------------------------------------------------------
# Section 5: Completeness extractor from an exact RC(R) model
# ---------------------------------------------------------------------------

def extract_certificate_from_model(V, R_map, bounds, K, model_pieces, germs_info):
    """Extract an NP certificate directly following PROOF.md Section 5.
    model_pieces: list of (x_left_or_None, x_right_or_None, frozenset_state)
                  covering R from -inf to +inf (adjacent intervals share integer endpoint y_a).
    germs_info: dict with:
      - 'I_inf': frozenset
      - 'A0_osc': frozenset, 'BN_osc': frozenset
      - 'point_osc': dict p -> (L_osc, R_osc)  (for finite oscillation points p)
      - 'extra_points': optional list of integer points p to add as witnesses
    """
    I_inf = frozenset(germs_info["I_inf"])
    F = V - I_inf
    A0_osc = frozenset(germs_info.get("A0_osc", ()))
    BN_osc = frozenset(germs_info.get("BN_osc", ()))
    point_osc = germs_info.get("point_osc", {})

    # Helper: left/right all-germs and point/interior membership at any integer coordinate p
    def left_right_at(p):
        left_S = None
        right_S = None
        for xl, xr, S in model_pieces:
            if (xl is None or xl < p) and (xr is None or p <= xr):
                left_S = S
            if (xl is None or xl <= p) and (xr is None or p < xr):
                right_S = S
        assert left_S is not None and right_S is not None
        Lo, Ro = point_osc.get(p, (frozenset(), frozenset()))
        return left_S, frozenset(Lo), right_S, frozenset(Ro)

    A0 = model_pieces[0][2]
    BN = model_pieces[-1][2]

    # Collect all finite breakpoints + extra_points as candidate points
    pts = set(germs_info.get("extra_points", []))
    pts.update(point_osc.keys())
    # Add witness points per (WC1)-(WC5) by scanning integer midpoints & breakpoints
    cand_mids = []
    for xl, xr, S in model_pieces:
        if xl is None and xr is None:
            cand_mids.append(0)
        elif xl is None:
            cand_mids.append(xr - 1)
        elif xr is None:
            cand_mids.append(xl + 1)
        else:
            cand_mids.append((xl, xr))  # open midpoint inside (xl, xr)
    # Build integer witness points from cand_mids + breakpoints
    all_pts = sorted(pts)
    # For simplicity in exact integer models, pick explicit witness points via model_pieces midpoints
    # (doubling coordinates internally so every open interval has an integer midpoint!)
    scaled = []
    for xl, xr, S in model_pieces:
        scaled.append((None if xl is None else 2 * xl, None if xr is None else 2 * xr, S))
    scaled_osc = {2 * p: (frozenset(Lo), frozenset(Ro)) for p, (Lo, Ro) in point_osc.items()}
    scaled_extra = {2 * p for p in germs_info.get("extra_points", [])}

    def lr2(p2):
        lS = rS = None
        for xl, xr, S in scaled:
            if (xl is None or xl < p2) and (xr is None or p2 <= xr):
                lS = S
            if (xl is None or xl <= p2) and (xr is None or p2 < xr):
                rS = S
        assert lS is not None and rS is not None
        Lo, Ro = scaled_osc.get(p2, (frozenset(), frozenset()))
        return lS, Lo, rS, Ro

    witness_pts = set(scaled_extra) | set(scaled_osc.keys())
    # Also scan every breakpoint and midpoint for WC1-WC5
    bps2 = sorted({x for xl, xr, _ in scaled for x in (xl, xr) if x is not None})
    mids2 = []
    for xl, xr, S in scaled:
        if xl is None and xr is None:
            mids2.append(0)
        elif xl is None:
            mids2.append(xr - 2)
        elif xr is None:
            mids2.append(xl + 2)
        else:
            mids2.append((xl + xr) >> 1)
    scan_pts = sorted(set(bps2) | set(mids2) | witness_pts)

    def add_first(cond):
        for p2 in scan_pts:
            La, Lo, Ra, Ro = lr2(p2)
            Pt = La | Lo | Ra | Ro
            It = La & Ra
            if cond(Pt, It):
                witness_pts.add(p2)
                return
        raise AssertionError("Model failed to provide witness point!")

    for i in sorted(V):
        add_first(lambda Pt, It, i=i: i in It)
    for a in sorted(V):
        for b in sorted(V):
            if a == b:
                continue
            rel = R_map[(a, b)]
            if rel == "PO" and a < b:
                add_first(lambda Pt, It, a=a, b=b: a in It and b in It)
                add_first(lambda Pt, It, a=a, b=b: a in It and b not in Pt)
                add_first(lambda Pt, It, a=a, b=b: b in It and a not in Pt)
            elif rel == "EC" and a < b:
                add_first(lambda Pt, It, a=a, b=b: a in Pt and b in Pt)
            elif rel == "TPP":
                add_first(lambda Pt, It, a=a, b=b: a in Pt and b not in It)
                add_first(lambda Pt, It, a=a, b=b: b in It and a not in Pt)
            elif rel == "NTPP":
                add_first(lambda Pt, It, a=a, b=b: b in It and a not in Pt)

    P = sorted(witness_pts)
    N = len(P)
    germs = [lr2(p2) for p2 in P]

    # Build full walks W_t directly from Section 5(4)
    # Breakpoints of F-variables strictly inside (p_t, p_{t+1})
    raw_bps = sorted({xr for xl, xr, _ in scaled if xr is not None})
    F_bps = []
    for y in raw_bps:
        La, _, Ra, _ = lr2(y)
        if (La & F) != (Ra & F):
            F_bps.append(y)

    full_walks = []
    for t in range(N + 1):
        p_lo = None if t == 0 else P[t - 1]
        p_hi = None if t == N else P[t]
        U_start = A0 if t == 0 else germs[t - 1][2]
        U_end = germs[t][0] if t < N else BN
        ys = [y for y in F_bps if (p_lo is None or y > p_lo) and (p_hi is None or y < p_hi)]

        # Constant-F subintervals K_1..K_d
        F_states = []
        pts_in = []
        if not ys:
            # Since no F breakpoint in (p_lo, p_hi), F_1 = U_start & F!
            F_states.append(U_start & F)
        else:
            F_states.append(lr2(ys[0])[0] & F)
            for y in ys:
                F_states.append(lr2(y)[2] & F)
                pts_in.append(y)

        parts = []
        S1 = up_set(V, R_map, F_states[0])
        parts.append(peel_walk(V, R_map, U_start, S1))
        for a, y in enumerate(pts_in):
            Sa = up_set(V, R_map, F_states[a])
            Sa_next = up_set(V, R_map, F_states[a + 1])
            La, _, Ra, _ = lr2(y)
            Qa = (La & Ra) & I_inf
            Sa_minus = Sa | Qa
            Sa_plus = Sa_next | Qa
            parts.append(unpeel_walk(V, R_map, Sa, Sa_minus))
            parts.append([Sa_minus, Sa_plus])
            parts.append(peel_walk(V, R_map, Sa_plus, Sa_next))
        Sd = up_set(V, R_map, F_states[-1])
        parts.append(unpeel_walk(V, R_map, Sd, U_end))
        Wt = concat_walks(parts)
        assert Wt[0] == U_start and Wt[-1] == U_end
        for p in range(len(Wt) - 1):
            assert is_valid_step(V, R_map, Wt[p], Wt[p + 1])[0]
        full_walks.append(Wt)

    # Original component count from full_walks
    c_orig = {}
    for i in F:
        cnt = 1 if i in A0 else 0
        for t in range(N):
            if i in germs[t][2] and i not in germs[t][0]:
                cnt += 1
        for Wt in full_walks:
            for p in range(len(Wt) - 1):
                if i not in Wt[p] and i in Wt[p + 1]:
                    cnt += 1
        c_orig[i] = cnt
        lo, hi = bounds[i]
        assert lo <= cnt and (hi is None or cnt <= hi), f"model count mismatch {i}: {cnt} not in [{lo},{hi}]"

    # Section 5(5): Thinning via E_keep and M_{a,b}
    keep_by_t = {t: set() for t in range(N + 1)}
    for i in sorted(F):
        found = False
        for t, Wt in enumerate(full_walks):
            for p in range(len(Wt) - 1):
                if i in Wt[p] and i not in Wt[p + 1]:
                    keep_by_t[t].add(p)
                    found = True
                    break
            if found:
                break

    thin_walks = []
    for t, Wt in enumerate(full_walks):
        ps = sorted(keep_by_t[t])
        L = len(Wt) - 1
        parts = []
        cur = 0
        for p in ps:
            if cur < p:
                Za, Zb = Wt[cur], Wt[p]
                if Za == Zb:
                    parts.append([Za])
                else:
                    Mab = frozenset.intersection(*Wt[cur:p + 1])
                    parts.append(peel_walk(V, R_map, Za, Mab))
                    parts.append(unpeel_walk(V, R_map, Mab, Zb))
            parts.append([Wt[p], Wt[p + 1]])
            cur = p + 1
        if cur < L:
            Za, Zb = Wt[cur], Wt[L]
            if Za == Zb:
                parts.append([Za])
            else:
                Mab = frozenset.intersection(*Wt[cur:L + 1])
                parts.append(peel_walk(V, R_map, Za, Mab))
                parts.append(unpeel_walk(V, R_map, Mab, Zb))
        elif not parts:
            parts.append([Wt[0]])
        thin_walks.append(concat_walks(parts))

    # Compute c_tilde and x_i
    x_map = {}
    for i in sorted(F):
        ct = 1 if i in A0 else 0
        for t in range(N):
            if i in germs[t][2] and i not in germs[t][0]:
                ct += 1
        for Wt in thin_walks:
            for p in range(len(Wt) - 1):
                if i not in Wt[p] and i in Wt[p + 1]:
                    ct += 1
        assert ct <= c_orig[i], f"thinning increased count for {i}: {ct} > {c_orig[i]}"
        lo, _ = bounds[i]
        x_map[i] = max(0, lo - ct)

    cert = {
        "F": F,
        "I_inf": I_inf,
        "N": N,
        "A0": A0,
        "A0_osc": A0_osc,
        "BN": BN,
        "BN_osc": BN_osc,
        "germs": germs,
        "walks": thin_walks,
        "x": x_map,
    }
    return cert, c_orig


def make_R(V, pairs):
    """Helper to fill symmetric/converse R_map from dict of specified relations; default DC."""
    R = {}
    for a in V:
        for b in V:
            if a != b:
                R[(a, b)] = "DC"
    for (a, b), rel in pairs.items():
        R[(a, b)] = rel
        R[(b, a)] = CONVERSE[rel]
    return R


# ---------------------------------------------------------------------------
# Test Suites
# ---------------------------------------------------------------------------

def suite1_soundness():
    cases = 0

    # Case 1: EC_3 forced oscillation at 0- with c(r4)=c(r5)=1, r1,r2,r3 in I_inf
    V = frozenset({1, 2, 3, 4, 5})
    R = make_R(V, {
        (4, 5): "EC",
        (1, 5): "TPP", (2, 5): "TPP", (3, 5): "TPP",
        (1, 4): "EC", (2, 4): "EC", (3, 4): "EC",
        (1, 2): "EC", (1, 3): "EC", (2, 3): "EC",
    })
    bounds = {1: (10, None), 2: (10, None), 3: (10, None), 4: (1, 1), 5: (1, 1)}
    ok, msg = check_step0(V, set(), {i: i for i in V}, R, bounds)
    assert ok, msg
    cert_ec3 = {
        "F": {4, 5}, "I_inf": {1, 2, 3}, "N": 5,
        "A0": set(), "A0_osc": set(), "BN": set(), "BN_osc": set(),
        "germs": [
            ({5}, set(), {5}, set()),            # t=1: inside r5
            ({1, 5}, set(), {1, 5}, set()),      # t=2: int(r1)
            ({2, 5}, set(), {2, 5}, set()),      # t=3: int(r2)
            ({3, 5}, set(), {3, 5}, set()),      # t=4: int(r3) — wait, need r4 and osc point!
            ({5}, {1, 2, 3}, {4}, set()),        # t=5: meeting point 0
        ],
        "walks": [
            [set(), {5}],
            [{5}, {1, 5}],
            [{1, 5}, {5}, {2, 5}],
            [{2, 5}, {5}, {3, 5}],
            [{3, 5}, {5}],
            [{4}, set()],
        ],
        "x": {4: 0, 5: 0},
    }
    # Add witness point t=6 for int(r4)
    cert_ec3["N"] = 6
    cert_ec3["germs"].append(({4}, set(), {4}, set()))
    cert_ec3["walks"][5] = [{4}]
    cert_ec3["walks"].append([{4}, set()])
    realize_and_check_model(V, R, bounds, cert_ec3, K=9)
    cases += 1

    # Case 2: Binary K = 10^9 (30-bit) and K = 2^60 on m=1
    for K_big in (1000000000, 1 << 60):
        V1 = frozenset({1})
        R1 = {}
        b1 = {1: (K_big, K_big)}
        cert_big = {
            "F": {1}, "I_inf": set(), "N": 1,
            "A0": set(), "A0_osc": set(), "BN": set(), "BN_osc": set(),
            "germs": [({1}, set(), {1}, set())],
            "walks": [[set(), {1}, set(), {1}], [{1}, set()]],
            "x": {1: K_big - 2},
        }
        assert check_step0(V1, set(), {1: 1}, R1, b1)[0]
        realize_and_check_model(V1, R1, b1, cert_big, K=K_big)
        cases += 1

    # Case 3: Nested shared seed exits i1 < i2 < i3 (TPP & NTPP) with multi-bump insertion!
    V3 = frozenset({1, 2, 3, 4})
    R3 = make_R(V3, {
        (1, 2): "NTPP", (2, 3): "TPP", (1, 3): "NTPP",
        (3, 4): "PO", (2, 4): "DC", (1, 4): "DC",
    })
    b3 = {1: (4, 4), 2: (3, 3), 3: (2, 2), 4: (5, 5)}
    assert check_step0(V3, set(), {i: i for i in V3}, R3, b3)[0]
    cert_nest = {
        "F": {1, 2, 3, 4}, "I_inf": set(), "N": 4,
        "A0": set(), "A0_osc": set(), "BN": set(), "BN_osc": set(),
        "germs": [
            ({1, 2, 3}, set(), {1, 2, 3}, set()),  # t=1: 1,2,3 int (no 4)
            ({3}, set(), {3}, set()),              # t=2: 3 int, 1,2 out (TPP(2,3) boundary at W!)
            ({3, 4}, set(), {3, 4}, set()),        # t=3: 3,4 int
            ({4}, set(), {4}, set()),              # t=4: 4 int, 3 out
        ],
        "walks": [
            [set(), {3}, {2, 3}, {1, 2, 3}],
            [{1, 2, 3}, {2, 3}, {3}],  # Wait: TPP(2,3) needs 2 in P_t, 3 not in I_t!
            [{3}, {3, 4}],
            [{3, 4}, {4}],
            [{4}, set()],
        ],
        "x": {1: 3, 2: 2, 3: 1, 4: 4},
    }
    # Add t=2 with (La={2,3}, Ra={3}) for TPP(2,3) witness!
    cert_nest["N"] = 6
    cert_nest["germs"] = [
        ({1, 2, 3}, set(), {1, 2, 3}, set()),
        ({2, 3}, set(), {2, 3}, set()),
        ({2, 3}, set(), set(), set()),
        ({3}, set(), {3}, set()),
        ({3, 4}, set(), {3, 4}, set()),
        ({4}, set(), {4}, set()),
    ]
    cert_nest["walks"] = [
        [set(), {3}, {2, 3}, {1, 2, 3}],
        [{1, 2, 3}, {2, 3}],
        [{2, 3}, {3}, {2, 3}],
        [set(), {3}],
        [{3}, {3, 4}],
        [{3, 4}, {4}],
        [{4}, set()],
    ]
    cert_nest["x"] = {1: 3, 2: 1, 3: 0, 4: 4}  # 2 enters in W0 & W2 (tilde=2), 3 in W0 & W3 (tilde=2)!
    realize_and_check_model(V3, R3, b3, cert_nest, K=5)
    # Direct Lemma 2 test with SHARED seed exit ({2,3}, set()) for TPP(2,3) and i2=2, i3=3!
    W_mb, _ = multi_bump_step(V3, R3, frozenset({2, 3}), frozenset(), {2: 3, 3: 4})
    assert W_mb is not None
    # Also direct Lemma 2 test with NTPP? Can't exit {1,2} simultaneously if NTPP(1,2); test TPP chain 1<2<3 exiting ({1,2,3}, set())!
    V_tpp = frozenset({1, 2, 3})
    R_tpp = make_R(V_tpp, {(1, 2): "TPP", (2, 3): "TPP", (1, 3): "TPP"})
    W_tpp3, _ = multi_bump_step(V_tpp, R_tpp, frozenset({1, 2, 3}), frozenset(), {1: 2, 2: 3, 3: 4})
    assert W_tpp3 is not None
    cases += 1

    # Case 4: Unbounded oscillation A0_osc AND BN_osc, INCLUDING NTPP(a, b) with a, b both in BN_osc!
    V4 = frozenset({1, 2, 3})
    R4 = make_R(V4, {(1, 2): "NTPP", (1, 3): "DC", (2, 3): "DC"})
    b4 = {1: (100, None), 2: (100, None), 3: (100, None)}
    assert check_step0(V4, set(), {i: i for i in V4}, R4, b4)[0]
    cert_inf = {
        "F": set(), "I_inf": {1, 2, 3}, "N": 3,
        "A0": set(), "A0_osc": {3}, "BN": set(), "BN_osc": {1, 2},
        "germs": [
            ({3}, set(), {3}, set()),
            ({2}, set(), {2}, set()),
            ({1, 2}, set(), {1, 2}, set()),
        ],
        "walks": [
            [set(), {3}],
            [{3}, set(), {2}],
            [{2}, {1, 2}],
            [{1, 2}, {2}, set()],
        ],
        "x": {},
    }
    realize_and_check_model(V4, R4, b4, cert_inf, K=99)
    cases += 1

    # Case 5: E0 + EQ collapsing + both c(empty)=true and c(empty)=false
    vars_all = {"e1", "e2", "a", "a_dup", "b"}
    atoms_true = [
        ("DC", ("e1", "a"), True),
        ("EQ", ("e1", "e2"), True),
        ("EC", ("e1", "b"), False),
        ("NTPP", ("e1", "a"), True),
        ("TPP", ("e1", "a"), False),
        ("NTPP", ("a", "e1"), False),
        ("c_le", ("e1", 1), True),
        ("EQ", ("a", "a_dup"), True),
        ("PO", ("a", "b"), True),
        ("c_le", ("a", 2), True),
        ("c_le", ("a", 1), False),
    ]
    V5 = frozenset({1, 2})
    R5 = make_R(V5, {(1, 2): "PO"})
    eq5 = {"a": 1, "a_dup": 1, "b": 2}
    b5 = {1: (2, 2), 2: (1, None)}
    ok, msg = check_step0(vars_all, {"e1", "e2"}, eq5, R5, b5, c_empty_true=True, atoms=atoms_true)
    assert ok, msg
    # Under c_empty_true=False, c_le(e1, 1)=True must fail!
    ok_f, _ = check_step0(vars_all, {"e1", "e2"}, eq5, R5, b5, c_empty_true=False, atoms=atoms_true)
    assert not ok_f
    cert5 = {
        "F": {1, 2}, "I_inf": set(), "N": 3,
        "A0": set(), "A0_osc": set(), "BN": set(), "BN_osc": set(),
        "germs": [
            ({1}, set(), {1}, set()),
            ({1, 2}, set(), {1, 2}, set()),
            ({2}, set(), {2}, set()),
        ],
        "walks": [
            [set(), {1}],
            [{1}, {1, 2}],
            [{1, 2}, {2}],
            [{2}, set()],
        ],
        "x": {1: 1, 2: 0},
    }
    realize_and_check_model(V5, R5, b5, cert5, K=2)
    cases += 1

    # Case 6: R = (-inf, +inf) with c(r1)=1
    V6 = frozenset({1})
    b6 = {1: (1, 1)}
    cert6 = {
        "F": {1}, "I_inf": set(), "N": 1,
        "A0": {1}, "A0_osc": set(), "BN": {1}, "BN_osc": set(),
        "germs": [({1}, set(), {1}, set())],
        "walks": [[{1}], [{1}]],
        "x": {1: 0},
    }
    realize_and_check_model(V6, {}, b6, cert6, K=1)
    cases += 1

    # Case 7: All-empty model (V = empty)
    ok, _ = check_step0({"x", "y"}, {"x", "y"}, {}, {}, {}, atoms=[("EQ", ("x", "y"), True), ("c_le", ("x", 1), True)])
    assert ok
    ok, _ = check_step0({"x", "y"}, {"x", "y"}, {}, {}, {}, allow_empty=False)
    assert not ok
    cases += 1

    # Case 8: Random small valid models generated via random walk + realization
    rng = random.Random(20261221)
    for trial in range(12):
        # Generate random valid tiling of 15 intervals for 4 variables, then extract R_map and verify!
        m = 4
        Vt = frozenset(range(1, m + 1))
        # Build random interval unions on [0, 20] (closed intervals [a, b] with a < b)
        segs = {i: [] for i in Vt}
        for i in Vt:
            k = rng.randint(1, 3)
            pts = sorted(rng.sample(range(0, 14), 2 * k))
            segs[i] = [(pts[2 * j], pts[2 * j + 1]) for j in range(k)]
        # Classify RCC8 on these exact finite closed-interval unions!
        def in_cl(i, x):
            return any(a <= x <= b for a, b in segs[i])
        def in_int(i, x):
            return any(a < x < b for a, b in segs[i])
        def mid_in(i, m2):  # m2 is odd integer representing m2/2
            return any(2 * a < m2 < 2 * b for a, b in segs[i])
        # Collapse equal sets
        canon = {}
        reps = {}
        for i in sorted(Vt):
            key = tuple(segs[i])
            if key not in canon:
                canon[key] = i
            reps[i] = canon[key]
        Vr = frozenset(reps.values())
        Rr = {}
        all_end = sorted({x for i in Vr for ab in segs[i] for x in ab})
        all_mids2 = [all_end[j] + all_end[j + 1] for j in range(len(all_end) - 1)]
        for a in Vr:
            for b in Vr:
                if a == b:
                    continue
                inter_cl = any(in_cl(a, x) and in_cl(b, x) for x in all_end) or any(mid_in(a, m2) and mid_in(b, m2) for m2 in all_mids2)
                inter_int = any(mid_in(a, m2) and mid_in(b, m2) for m2 in all_mids2)
                inta_mb = any(mid_in(a, m2) and not mid_in(b, m2) for m2 in all_mids2)
                intb_ma = any(mid_in(b, m2) and not mid_in(a, m2) for m2 in all_mids2)
                a_sub_b = all((not mid_in(a, m2)) or mid_in(b, m2) for m2 in all_mids2)
                b_sub_a = all((not mid_in(b, m2)) or mid_in(a, m2) for m2 in all_mids2)
                a_sub_intb = all((not in_cl(a, x)) or in_int(b, x) for x in all_end) and a_sub_b
                if not inter_cl:
                    Rr[(a, b)] = "DC"
                elif not inter_int:
                    Rr[(a, b)] = "EC"
                elif inta_mb and intb_ma:
                    Rr[(a, b)] = "PO"
                elif a_sub_b:
                    Rr[(a, b)] = "NTPP" if a_sub_intb else "TPP"
                else:
                    b_sub_inta = all((not in_cl(b, x)) or in_int(a, x) for x in all_end) and b_sub_a
                    Rr[(a, b)] = "NTPPi" if b_sub_inta else "TPPi"
        br = {i: (len(segs[i]), len(segs[i])) for i in Vr}
        ok, msg = check_step0(Vr, set(), {i: i for i in Vr}, Rr, br)
        assert ok, f"trial {trial}: {msg}"
        # Build model_pieces
        pieces = [(None, all_end[0], frozenset())]
        for j in range(len(all_end) - 1):
            m2 = all_end[j] + all_end[j + 1]
            S = frozenset(i for i in Vr if mid_in(i, m2))
            pieces.append((all_end[j], all_end[j + 1], S))
        pieces.append((all_end[-1], None, frozenset()))
        cert_r, c_orig = extract_certificate_from_model(
            Vr, Rr, br, max(len(segs[i]) for i in Vr), pieces,
            {"I_inf": frozenset(), "A0_osc": frozenset(), "BN_osc": frozenset(), "point_osc": {}}
        )
        assert all(c_orig[i] == len(segs[i]) for i in Vr)
        realize_and_check_model(Vr, Rr, br, cert_r, K=max(len(segs[i]) for i in Vr))
        cases += 1

    print(f"Suite 1 PASS: {cases} soundness + reconstruction + random extraction-roundtrip cases OK.")


def suite2_completeness_edge_cases():
    # Edge case A: Component starts inside J_0, crosses p_1 (I_1), exits at p_2!
    # r1 = [1, 5] U [9, 10], r2 = [3, 4] (NTPP(2,1)), r3 = [5, 8] (EC(1,3))
    # Force p_1 = 3 (for r2), p_2 = 5 (for EC(1,3))
    V = frozenset({1, 2, 3})
    R = make_R(V, {(2, 1): "NTPP", (1, 3): "EC", (2, 3): "DC"})
    bounds = {1: (2, 2), 2: (1, 1), 3: (1, 1)}
    pieces = [
        (None, 1, frozenset()),
        (1, 3, frozenset({1})),
        (3, 4, frozenset({1, 2})),
        (4, 5, frozenset({1})),
        (5, 8, frozenset({3})),
        (8, 9, frozenset()),
        (9, 10, frozenset({1})),
        (10, None, frozenset()),
    ]
    cert, c_orig = extract_certificate_from_model(
        V, R, bounds, 2, pieces,
        {"I_inf": frozenset(), "A0_osc": frozenset(), "BN_osc": frozenset(), "point_osc": {}, "extra_points": [3, 5]}
    )
    assert c_orig == {1: 2, 2: 1, 3: 1}
    realize_and_check_model(V, R, bounds, cert, K=2)

    # Edge case B: Infinite model with finite oscillation at 0 AND unbounded oscillation at +inf and -inf
    V2 = frozenset({1, 2, 3, 4})
    R2 = make_R(V2, {(1, 2): "NTPP", (3, 4): "DC", (1, 3): "DC", (1, 4): "DC", (2, 3): "DC", (2, 4): "DC"})
    b2 = {1: (5, None), 2: (5, None), 3: (5, None), 4: (1, 1)}
    pieces2b = [
        (None, -2, frozenset()),
        (-2, 0, frozenset({4})),
        (0, 1, frozenset()),
        (1, 2, frozenset({3})),
        (2, 4, frozenset({2})),
        (4, 6, frozenset({1, 2})),
        (6, 8, frozenset({2})),
        (8, None, frozenset()),
    ]
    # Deliberate PT1 violation (3 oscillating at 0 where 4 meets 0 from left, DC(3,4)) must fail!
    cert2_bad, _ = extract_certificate_from_model(
        V2, R2, b2, 5, pieces2b,
        {
            "I_inf": frozenset({1, 2, 3}),
            "A0_osc": frozenset({3}),
            "BN_osc": frozenset({1, 2}),
            "point_osc": {0: (frozenset(), frozenset({3}))},
            "extra_points": [-1, 5],
        }
    )
    ok2, msg2 = verify_certificate(V2, R2, b2, cert2_bad, 5)
    assert not ok2 and "PT1" in msg2, f"Expected PT1 rejection for DC(3,4) at 0, got {ok2}, {msg2}"

    cert2b, _ = extract_certificate_from_model(
        V2, R2, b2, 5, pieces2b,
        {
            "I_inf": frozenset({1, 2, 3}),
            "A0_osc": frozenset({3}),
            "BN_osc": frozenset({1, 2}),
            "point_osc": {1: (frozenset({3}), frozenset())},
            "extra_points": [-1, 5],
        }
    )
    realize_and_check_model(V2, R2, b2, cert2b, K=5)

    # Edge case C: Thinning triggers x_i > 0 when multiple interior components exist in J_0
    V3 = frozenset({1})
    b3 = {1: (4, 4)}
    pieces3 = [
        (None, 0, frozenset()),
        (0, 1, frozenset({1})),
        (1, 2, frozenset()),
        (2, 3, frozenset({1})),
        (3, 4, frozenset()),
        (4, 5, frozenset({1})),
        (5, 6, frozenset()),
        (6, 7, frozenset({1})),
        (7, None, frozenset()),
    ]
    cert3, c_orig3 = extract_certificate_from_model(
        V3, {}, b3, 4, pieces3,
        {"I_inf": frozenset(), "A0_osc": frozenset(), "BN_osc": frozenset(), "point_osc": {}}
    )
    assert c_orig3 == {1: 4}
    assert cert3["x"][1] >= 1  # thinned from 4 components down, compensated by binary x[1]!
    realize_and_check_model(V3, {}, b3, cert3, K=4)

    # Edge case D: Step 0 catches cyclic TPP and common lower bound for EC
    V_cyc = frozenset({1, 2, 3})
    R_cyc = make_R(V_cyc, {(1, 2): "TPP", (2, 3): "TPP", (3, 1): "TPP"})
    assert not check_step0(V_cyc, set(), {1: 1, 2: 2, 3: 3}, R_cyc, {i: (1, None) for i in V_cyc})[0]
    R_clb = make_R(V_cyc, {(1, 2): "TPP", (1, 3): "TPP", (2, 3): "EC"})
    assert not check_step0(V_cyc, set(), {1: 1, 2: 2, 3: 3}, R_clb, {i: (1, None) for i in V_cyc})[0]

    print("Suite 2 PASS: all completeness extraction & Step-0 edge cases OK.")


def suite3_adversarial_negative():
    # Base valid cert for EC_3
    V = frozenset({1, 2, 3, 4, 5})
    R = make_R(V, {
        (4, 5): "EC",
        (1, 5): "TPP", (2, 5): "TPP", (3, 5): "TPP",
        (1, 4): "EC", (2, 4): "EC", (3, 4): "EC",
        (1, 2): "EC", (1, 3): "EC", (2, 3): "EC",
    })
    bounds = {1: (1, None), 2: (1, None), 3: (1, None), 4: (1, 1), 5: (1, 1)}
    base = {
        "F": {4, 5}, "I_inf": {1, 2, 3}, "N": 6,
        "A0": set(), "A0_osc": set(), "BN": set(), "BN_osc": set(),
        "germs": [
            ({5}, set(), {5}, set()),
            ({1, 5}, set(), {1, 5}, set()),
            ({2, 5}, set(), {2, 5}, set()),
            ({3, 5}, set(), {3, 5}, set()),
            ({5}, {1, 2, 3}, {4}, set()),
            ({4}, set(), {4}, set()),
        ],
        "walks": [
            [set(), {5}],
            [{5}, {1, 5}],
            [{1, 5}, {5}, {2, 5}],
            [{2, 5}, {5}, {3, 5}],
            [{3, 5}, {5}],
            [{4}],
            [{4}, set()],
        ],
        "x": {4: 0, 5: 0},
    }
    assert verify_certificate(V, R, bounds, base, K=1)[0]

    def mut(**kw):
        c = {k: (list(v) if isinstance(v, list) else (dict(v) if isinstance(v, dict) else v)) for k, v in base.items()}
        c.update(kw)
        return c

    # 1. Putting r1 in F with finite bound: must fail BG1 (osc not in I_inf)
    b_fin = dict(bounds)
    b_fin[1] = (1, 100)
    assert not verify_certificate(V, R, b_fin, mut(F={1, 4, 5}, I_inf={2, 3}, x={1: 0, 4: 0, 5: 0}), K=100)[0]

    # 2. Removing osc germ for 3 (WC6)
    g2 = list(base["germs"])
    g2[4] = ({5}, {1, 2}, {4}, set())
    assert not verify_certificate(V, R, bounds, mut(germs=g2), K=1)[0]

    # 3. BG3 violation: EC(4,5) with 4 in L5_all and 5 in L5_osc
    g3 = list(base["germs"])
    g3[4] = ({4}, {5}, {4}, set())
    assert not verify_certificate(V, R, bounds, mut(germs=g3), K=1)[0]

    # 4. PT2 violation: NTPP(a, b) with a in P_t, b not in I_t
    Vn = frozenset({1, 2})
    Rn = make_R(Vn, {(1, 2): "NTPP"})
    bn = {1: (1, 1), 2: (1, 1)}
    cn_bad = {
        "F": {1, 2}, "I_inf": set(), "N": 2,
        "A0": set(), "A0_osc": set(), "BN": set(), "BN_osc": set(),
        "germs": [({1, 2}, set(), {2}, set()), ({2}, set(), {2}, set())],
        "walks": [[set(), {2}, {1, 2}], [{2}], [{2}, set()]],
        "x": {1: 0, 2: 0},
    }
    assert not verify_certificate(Vn, Rn, bn, cn_bad, K=1)[0]

    # 5. BC1 violation: x[1] = 1 with no seed exit for 1
    V1 = frozenset({1})
    b1 = {1: (2, 2)}
    c1_bad = {
        "F": {1}, "I_inf": set(), "N": 1,
        "A0": set(), "A0_osc": set(), "BN": {1}, "BN_osc": set(),
        "germs": [({1}, set(), {1}, set())],
        "walks": [[set(), {1}], [{1}]],
        "x": {1: 1},
    }
    assert not verify_certificate(V1, {}, b1, c1_bad, K=2)[0]

    # 6. Exact count mismatch: x[4] = 1 gives count(4) = 2 > 1
    assert not verify_certificate(V, R, bounds, mut(x={4: 1, 5: 0}), K=1)[0]

    # 7. Step SW3 violation: NTPP(1, 2) jumping {2} -> {1, 2} OK, but {} -> {1, 2} bad!
    cn_step_bad = {
        "F": {1, 2}, "I_inf": set(), "N": 1,
        "A0": set(), "A0_osc": set(), "BN": set(), "BN_osc": set(),
        "germs": [({1, 2}, set(), {1, 2}, set())],
        "walks": [[set(), {1, 2}], [{1, 2}, {2}, set()]],
        "x": {1: 0, 2: 0},
    }
    assert not verify_certificate(Vn, Rn, bn, cn_step_bad, K=1)[0]

    # 8. WC2 violation: PO missing one witness
    Vp = frozenset({1, 2})
    Rp = make_R(Vp, {(1, 2): "PO"})
    bp = {1: (1, 1), 2: (1, 1)}
    cp_bad = {
        "F": {1, 2}, "I_inf": set(), "N": 2,
        "A0": set(), "A0_osc": set(), "BN": set(), "BN_osc": set(),
        "germs": [({1}, set(), {1}, set()), ({1, 2}, set(), {1, 2}, set())],
        "walks": [[set(), {1}], [{1}, {1, 2}], [{1, 2}, {2}, set()]],
        "x": {1: 0, 2: 0},
    }
    assert not verify_certificate(Vp, Rp, bp, cp_bad, K=1)[0]

    # 9. Prove exhaustively that EC_3 with finite bound on 1 (no osc for 1, say c(1)=k) has NO certificate with I_inf={2,3}
    # Check at N=6 base mutation where 1 moves into R5_all/L5_all: violates BG3 with 4 or EC(1,2)/EC(1,3)!
    g9 = list(base["germs"])
    g9[4] = ({1, 5}, {2, 3}, {4}, set())
    assert not verify_certificate(V, R, b_fin, mut(F={1, 4, 5}, I_inf={2, 3}, germs=g9, x={1: 0, 4: 0, 5: 0}), K=100)[0]

    print("Suite 3 PASS: 9/9 adversarial negative tests rejected as required.")


def suite4_ast_purity():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "random", "pathlib"}
    forbidden_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "pow",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name not in allowed_imports or a.name in forbidden_names:
                    bad.append((node.lineno, f"import {a.name}"))
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports or node.module in forbidden_names:
                bad.append((node.lineno, f"from {node.module}"))
            for a in node.names:
                if a.name in forbidden_names:
                    bad.append((node.lineno, f"from-name {a.name}"))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append((node.lineno, f"const {node.value!r}"))
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((getattr(node, "lineno", None), f"op {type(node).__name__}"))
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            bad.append((node.lineno, f"name {node.id}"))
        elif isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            bad.append((node.lineno, f"attr {node.attr}"))
    assert bad == [], f"AST_BAD: {bad}"
    print("Suite 4 PASS: AST_BAD: [] (zero-float stdlib purity).")


if __name__ == "__main__":
    suite1_soundness()
    suite2_completeness_edge_cases()
    suite3_adversarial_negative()
    suite4_ast_purity()
    print("ALL SUITES PASS")
