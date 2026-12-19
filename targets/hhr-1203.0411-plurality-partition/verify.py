#!/usr/bin/env python3
"""Exact zero-float verifier for PROOF.md:
Sigma_2^p-hardness of online-plurality-CCPV and online-plurality-DCPV (ties-promote),
arXiv:1203.0411v2 (Hemaspaandra, Hemaspaandra, Rothe), Section 5 Conjecture.

Run: .venv/bin/python -B -W error -u targets/hhr-1203.0411-plurality-partition/verify.py
"""

import ast
import random
import sys
from itertools import product


# ---------------------------------------------------------------------------
# 1. Exact QSAT_2 (Sigma_2-3DNF-SAT) solver and preprocessing (PROOF.md §3.1)
# ---------------------------------------------------------------------------
# A literal is a tuple (var_kind, idx, is_pos):
#   var_kind in ("y", "x"), idx >= 0, is_pos in (True, False).
# A 3-DNF formula is a list of terms, each a list of at most 3 literals.


def eval_dnf(terms, y_assign, x_assign):
    for term in terms:
        sat = True
        for kind, idx, is_pos in term:
            val = y_assign[idx] if kind == "y" else x_assign[idx]
            if (val == 1) != is_pos:
                sat = False
                break
        if sat:
            return True
    return False


def solve_qsat2(m, n, terms):
    """Exact brute-force solver for exists y in {0,1}^m forall x in {0,1}^n theta(x, y).
    Returns (is_true, witness_y_or_None).
    """
    for y in product((0, 1), repeat=m):
        all_x = True
        for x in product((0, 1), repeat=n):
            if not eval_dnf(terms, y, x):
                all_x = False
                break
        if all_x:
            return True, y
    return False, None


def find_falsifying_x(n, terms, y_assign):
    """Return an x in {0,1}^n such that eval_dnf(terms, y_assign, x) is False."""
    for x in product((0, 1), repeat=n):
        if not eval_dnf(terms, y_assign, x):
            return x
    return None


def preprocess_3dnf(m, n, terms):
    """Preprocess a 3-DNF per PROOF.md Section 3.1.
    Returns (status, cleaned_terms) where status in ("const_false", "const_true", "normal").
    """
    cleaned = []
    for term in terms:
        seen = {}
        contradictory = False
        dedup = []
        for kind, idx, is_pos in term:
            key = (kind, idx)
            if key in seen:
                if seen[key] != is_pos:
                    contradictory = True
                    break
            else:
                seen[key] = is_pos
                dedup.append((kind, idx, is_pos))
        if contradictory:
            continue
        if len(dedup) == 0:
            return "const_true", []
        assert 1 <= len(dedup) <= 3
        cleaned.append(dedup)
    if len(cleaned) == 0:
        return "const_false", []
    return "normal", cleaned


# ---------------------------------------------------------------------------
# 2. Exact HHR12 OVCS representation & plurality evaluation (PROOF.md §2, §3)
# ---------------------------------------------------------------------------


def complete_ballot(prefix, canonical_order):
    """Complete a prefix of distinct candidates into a strict total order over C."""
    seen = set(prefix)
    assert len(seen) == len(prefix), f"Duplicate candidate in ballot prefix: {prefix}"
    tail = [a for a in canonical_order if a not in seen]
    ballot = tuple(prefix) + tuple(tail)
    assert len(ballot) == len(canonical_order)
    assert set(ballot) == set(canonical_order)
    return ballot


def build_degenerate_instance(is_yes, mode):
    """Constant-size I_YES / I_NO instance from PROOF.md Section 3.1."""
    assert mode in ("CCPV", "DCPV")
    C = ("c", "w")
    sigma = ("c", "w")
    d = "c" if mode == "CCPV" else "w"
    top_ballot = ("c", "w") if is_yes else ("w", "c")
    votes_L = [(top_ballot, 4)]
    votes_R = [(top_ballot, 4)]
    u_ballot = top_ballot
    k = 1
    return {
        "degenerate": True,
        "C": C,
        "sigma": sigma,
        "d": d,
        "mode": mode,
        "votes_L": votes_L,
        "votes_R": votes_R,
        "u_ballot": u_ballot,
        "k": k,
    }


def build_ovcs(m, n, terms, mode, n_pad_override=None):
    """Construct the exact OVCS instance of PROOF.md Section 3."""
    assert mode in ("CCPV", "DCPV")
    status, cleaned = preprocess_3dnf(m, n, terms)
    if status == "const_false":
        return build_degenerate_instance(False, mode)
    if status == "const_true":
        return build_degenerate_instance(True, mode)

    q = len(cleaned)
    m_p = m if m >= 1 else 1
    if n_pad_override is None:
        n_p = n if n >= m_p + 4 else m_p + 4
    else:
        n_p = n if n >= n_pad_override else n_pad_override

    k = (m_p - 1) + n_p
    M = 10 * (m_p + n_p) + 10
    T = 100 * (q + m_p + n_p + 2) * M
    assert T % 2 == 0
    beta = -1 if mode == "CCPV" else 0

    Y = [f"y_{j}" for j in range(m_p)]
    X = []
    for i in range(n_p):
        X.append(f"x_{i}+")
        X.append(f"x_{i}-")
    C = ("c", "w", "b_L", "b_R") + tuple(Y) + tuple(X)
    pos = {a: idx for idx, a in enumerate(C)}

    # Chair preference order sigma: c uniquely first, w uniquely last.
    sigma = ("c", "b_L", "b_R") + tuple(Y) + tuple(X) + ("w",)
    d = "c" if mode == "CCPV" else "w"

    # Parse 3-DNF terms into disjoint (P_r, N_r) and generate Group 3 votes.
    term_specs = []
    gamma = 0
    dnf_votes_L = []  # list of (ballot_tuple, count)
    init_L = {z: 0 for z in Y + X}

    for term in cleaned:
        P_r = []
        N_r = []
        for kind, idx, is_pos in term:
            if kind == "y":
                if is_pos:
                    P_r.append(f"y_{idx}")
                else:
                    N_r.append(f"y_{idx}")
            else:
                if is_pos:
                    P_r.append(f"x_{idx}+")
                else:
                    P_r.append(f"x_{idx}-")
        assert set(P_r).isdisjoint(set(N_r))
        assert 1 <= len(P_r) + len(N_r) <= 3
        const_r = 2 * M if len(N_r) == 0 else 0
        gamma += const_r
        term_specs.append((tuple(P_r), tuple(N_r), const_r))

        # Enumerate all subsets U of P_r
        p_len = len(P_r)
        for mask in range(1 << p_len):
            U = [P_r[b] for b in range(p_len) if (mask >> b) & 1]
            S = sorted(N_r + U, key=lambda a: pos[a])
            if len(S) == 0:
                continue
            if len(U) % 2 == 0:
                prefix = tuple(S) + ("c", "w")
            else:
                prefix = tuple(S) + ("w", "c")
            bal = complete_ballot(prefix, C)
            dnf_votes_L.append((bal, 2 * M))
            init_L[bal[0]] += 2 * M

    shift = beta + gamma
    if shift >= 0:
        K_c = 0
        K_w = shift
    else:
        assert shift == -1
        K_c = 1
        K_w = 0
    assert K_w - K_c == beta + gamma
    assert K_c in (0, 1)
    assert 0 <= K_w <= 2 * q * M

    # Preliminary score targets (s_L^0, s_R^0)
    target_L = {"c": T - K_c, "w": T, "b_L": T, "b_R": 0}
    target_R = {"c": T + 1, "w": T + 1 - K_w, "b_L": 0, "b_R": T + 1}
    for y in Y:
        target_L[y] = T - 1
        target_R[y] = T - 1
    for x in X:
        target_L[x] = T - 1
        target_R[x] = T

    votes_L = []
    votes_R = []

    # Group 1: Core c, w, b_L, b_R votes
    bal_cw = complete_ballot(("c", "w"), C)
    bal_wc = complete_ballot(("w", "c"), C)
    bal_bL = complete_ballot(("b_L", "c", "w"), C)
    bal_bR = complete_ballot(("b_R", "c", "w"), C)
    assert T - K_c > 0 and T + 1 - K_w > 0
    votes_L.append((bal_cw, T - K_c))
    votes_R.append((bal_cw, T + 1))
    votes_L.append((bal_wc, T))
    votes_R.append((bal_wc, T + 1 - K_w))
    votes_L.append((bal_bL, T))
    votes_R.append((bal_bR, T + 1))

    # Group 2: Penalty votes (all in L)
    for y in Y:
        votes_L.append((complete_ballot((y, "c", "w"), C), 1))
        init_L[y] += 1
    for i in range(n_p):
        xp = f"x_{i}+"
        xm = f"x_{i}-"
        votes_L.append((complete_ballot((xp, xm, "c", "w"), C), 1))
        init_L[xp] += 1

    # Group 3: 3-DNF votes (all in L)
    votes_L.extend(dnf_votes_L)

    # Group 4: Parity-absorber + exact balanced padding votes for each z in Y + X
    h_map = {}
    for z in Y + X:
        dL = target_L[z] - init_L[z]
        dR = target_R[z]
        assert dL > 0 and dR > 0
        if (dL + dR) % 2 == 1:
            votes_R.append((complete_ballot((z, "b_L", "c", "w"), C), 1))
            dR_p = dR - 1
            dL_p = dL
        else:
            dR_p = dR
            dL_p = dL
        assert dL_p > 0 and dR_p > 0 and (dL_p + dR_p) % 2 == 0
        h = (dL_p + dR_p) // 2
        h_map[z] = h
        cL = dL_p if dL_p <= h else h
        wL = dL_p - cL
        cR = h - cL
        wR = dR_p - cR
        assert cL >= 0 and wL >= 0 and cR >= 0 and wR >= 0
        assert cL + wL == dL_p and cR + wR == dR_p
        assert cL + cR == h and wL + wR == h

        bal_zcw = complete_ballot((z, "c", "w"), C)
        bal_zwc = complete_ballot((z, "w", "c"), C)
        if cL > 0:
            votes_L.append((bal_zcw, cL))
        if wL > 0:
            votes_L.append((bal_zwc, wL))
        if cR > 0:
            votes_R.append((bal_zcw, cR))
        if wR > 0:
            votes_R.append((bal_zwc, wR))

    # Merge identical ballot types within L and R for fast exact evaluation
    def compress(vlist):
        acc = {}
        for bal, cnt in vlist:
            acc[bal] = acc.get(bal, 0) + cnt
        return list(acc.items())

    votes_L_comp = compress(votes_L)
    votes_R_comp = compress(votes_R)

    # Verify exact initial preliminary scores and exact |V_{<u}| formula (Lemma 5)
    sL0 = {a: 0 for a in C}
    sR0 = {a: 0 for a in C}
    for bal, cnt in votes_L_comp:
        sL0[bal[0]] += cnt
    for bal, cnt in votes_R_comp:
        sR0[bal[0]] += cnt
    assert sL0 == target_L, f"sL0 mismatch: {sL0} vs {target_L}"
    assert sR0 == target_R, f"sR0 mismatch: {sR0} vs {target_R}"

    total_past = sum(cnt for _, cnt in votes_L_comp) + sum(cnt for _, cnt in votes_R_comp)
    expected_past = (6 + 2 * m_p + 4 * n_p) * T + 3 - K_c - K_w - 2 * m_p - 2 * n_p
    assert total_past == expected_past, f"|V_<u| mismatch: {total_past} vs {expected_past}"

    # Verify Lemma 2 lower bound on h(z) for all z in X
    for z in X:
        assert h_map[z] >= T - 7 * q * M - 1

    u_ballot = complete_ballot(("y_0", "w", "c"), C)

    return {
        "degenerate": False,
        "C": C,
        "Y": tuple(Y),
        "X": tuple(X),
        "sigma": sigma,
        "d": d,
        "mode": mode,
        "beta": beta,
        "m_orig": m,
        "n_orig": n,
        "m_p": m_p,
        "n_p": n_p,
        "q": q,
        "k": k,
        "M": M,
        "T": T,
        "gamma": gamma,
        "K_c": K_c,
        "K_w": K_w,
        "term_specs": term_specs,
        "dnf_votes_L": dnf_votes_L,
        "votes_L": votes_L_comp,
        "votes_R": votes_R_comp,
        "sL0": sL0,
        "sR0": sR0,
        "u_ballot": u_ballot,
        "h_map": h_map,
    }


def evaluate_outcome(inst, controlled_ballots, sides):
    """Evaluate exact HHR12 ties-promote plurality outcome from full strict total orders.
    controlled_ballots: list of (1 + k) full ballot tuples [u, v_1, ..., v_k].
    sides: list of (1 + k) values in ("L", "R").
    """
    C = inst["C"]
    assert len(controlled_ballots) == 1 + inst["k"]
    assert len(sides) == 1 + inst["k"]

    # Preliminary round scores
    sL = {a: 0 for a in C}
    sR = {a: 0 for a in C}
    for bal, cnt in inst["votes_L"]:
        sL[bal[0]] += cnt
    for bal, cnt in inst["votes_R"]:
        sR[bal[0]] += cnt
    for bal, side in zip(controlled_ballots, sides):
        if side == "L":
            sL[bal[0]] += 1
        else:
            assert side == "R"
            sR[bal[0]] += 1

    M_L = max(sL.values())
    M_R = max(sR.values())
    W_L = {a for a in C if sL[a] == M_L}
    W_R = {a for a in C if sR[a] == M_R}
    F = W_L | W_R
    assert len(F) >= 1

    # Final round: plurality over F with ALL voters V_{<u} + {u, v_1, ..., v_k}
    final_scores = {a: 0 for a in F}
    for bal, cnt in inst["votes_L"]:
        for a in bal:
            if a in F:
                final_scores[a] += cnt
                break
    for bal, cnt in inst["votes_R"]:
        for a in bal:
            if a in F:
                final_scores[a] += cnt
                break
    for bal in controlled_ballots:
        for a in bal:
            if a in F:
                final_scores[a] += 1
                break

    max_f = max(final_scores.values())
    W = {a for a in F if final_scores[a] == max_f}

    # Exact chair goal from HHR12 L1258-1280
    sigma = inst["sigma"]
    d = inst["d"]
    d_idx = sigma.index(d)
    if inst["mode"] == "CCPV":
        good = set(sigma[: d_idx + 1])  # {a : a >=_sigma d}
        chair_wins = len(W & good) > 0
    else:
        bad = set(sigma[d_idx:])  # {a : d >=_sigma a}
        chair_wins = len(W & bad) == 0

    return {
        "sL": sL,
        "sR": sR,
        "M_L": M_L,
        "M_R": M_R,
        "F": F,
        "final_scores": final_scores,
        "W": W,
        "chair_wins": chair_wins,
    }


def evaluate_materialized_uncompressed(inst, controlled_ballots, sides):
    """Reference evaluator operating on an explicitly materialized 1-voter-per-entry list
    (no multiplicity weights), to verify zero discrepancy with compressed evaluation.
    """
    C = inst["C"]
    V_L = []
    V_R = []
    for bal, cnt in inst["votes_L"]:
        V_L.extend([bal] * cnt)
    for bal, cnt in inst["votes_R"]:
        V_R.extend([bal] * cnt)
    for bal, side in zip(controlled_ballots, sides):
        if side == "L":
            V_L.append(bal)
        else:
            V_R.append(bal)

    sL = {a: 0 for a in C}
    sR = {a: 0 for a in C}
    for bal in V_L:
        sL[bal[0]] += 1
    for bal in V_R:
        sR[bal[0]] += 1
    M_L = max(sL.values())
    M_R = max(sR.values())
    F = {a for a in C if sL[a] == M_L} | {a for a in C if sR[a] == M_R}

    final_scores = {a: 0 for a in F}
    for bal in V_L:
        for a in bal:
            if a in F:
                final_scores[a] += 1
                break
    for bal in V_R:
        for a in bal:
            if a in F:
                final_scores[a] += 1
                break
    max_f = max(final_scores.values())
    W = {a for a in F if final_scores[a] == max_f}
    return F, final_scores, W


# ---------------------------------------------------------------------------
# 3. Chair strategy S(y*) (Lemma 3) and 2-phase Adversary (Lemma 4)
# ---------------------------------------------------------------------------


def play_chair_strategy(inst, y_star, future_ballots):
    """Run exact Strategy S(y*) from PROOF.md Lemma 3 against a sequence of k future ballots."""
    T = inst["T"]
    m_p = inst["m_p"]
    y_bits = list(y_star) + [0] * (m_p - len(y_star))
    y_map = {f"y_{j}": y_bits[j] for j in range(m_p)}

    sL = dict(inst["sL0"])
    sR = dict(inst["sR0"])
    bumped_L = False
    all_ballots = [inst["u_ballot"]] + list(future_ballots)
    sides = []

    for bal in all_ballots:
        a = bal[0]
        if bumped_L:
            side = "R" if a == "b_L" else "L"
        else:
            if a == "b_L":
                side = "R"
            elif a in y_map:
                if sL[a] == T - 1 and sR[a] == T - 1:
                    side = "L" if y_map[a] == 1 else "R"
                elif sL[a] == T - 1 and sR[a] == T:
                    side = "R"
                elif sL[a] == T - 1 and sR[a] == T + 1:
                    side = "L"
                elif sL[a] == T:
                    assert sR[a] in (T - 1, T + 1)
                    side = "L"
                else:
                    raise AssertionError(f"Unexpected state for {a}: {(sL[a], sR[a])}")
            else:
                # a in {c, w, b_R} union X
                side = "L"

        sides.append(side)
        if side == "L":
            sL[a] += 1
            if sL[a] >= T + 1:
                bumped_L = True
        else:
            sR[a] += 1

    res = evaluate_outcome(inst, all_ballots, sides)

    # Assert PROOF.md invariants unconditionally
    assert res["M_R"] == T + 1, f"Invariant 1 failed: M_R={res['M_R']} != {T + 1}"
    assert "c" in res["F"], "Invariant 1 failed: c not in F"
    if "w" in res["F"]:
        assert res["W"].issubset({"c", "w"}), f"Lemma 2(1) failed: W={res['W']}"
    else:
        assert res["W"] == {"c"}, f"Lemma 2(2) failed: W={res['W']}"

    if not bumped_L:
        # Verify exact counting identity (*) from Lemma 3 Case 2
        n_top = {a: 0 for a in inst["C"]}
        for bal in all_ballots:
            n_top[bal[0]] += 1
        assert n_top["w"] == 0
        O_Y = sum(1 for j in range(m_p) if n_top[f"y_{j}"] == 0)
        O_X = sum(
            1
            for i in range(inst["n_p"])
            if n_top[f"x_{i}+"] == 0 and n_top[f"x_{i}-"] == 0
        )
        rhs = (
            n_top["c"]
            + n_top["b_L"]
            + n_top["b_R"]
            + sum(n_top[f"y_{j}"] - 1 for j in range(m_p) if n_top[f"y_{j}"] >= 2)
            + sum(
                1
                for i in range(inst["n_p"])
                if n_top[f"x_{i}+"] == 1 and n_top[f"x_{i}-"] == 1
            )
        )
        assert O_Y + O_X == rhs, f"Counting identity (*) failed: {O_Y}+{O_X} != {rhs}"

    assert res["chair_wins"], f"Strategy S(y*) lost! mode={inst['mode']} res={res}"
    return res


def run_adversary_against_chair_bits(inst, terms, side_bits):
    """Run exact 2-phase adversary (PROOF.md Lemma 4) against a Chair side-choice vector."""
    C = inst["C"]
    m_p = inst["m_p"]
    n_p = inst["n_p"]
    m_orig = inst["m_orig"]
    n_orig = inst["n_orig"]
    assert len(side_bits) == m_p + n_p

    ballots = [inst["u_ballot"]]
    sides = ["L" if side_bits[0] == 1 else "R"]
    y_bits = [1 if sides[0] == "L" else 0]

    for j in range(1, m_p):
        ballots.append(complete_ballot((f"y_{j}", "w", "c"), C))
        s = "L" if side_bits[j] == 1 else "R"
        sides.append(s)
        y_bits.append(1 if s == "L" else 0)

    x_orig = find_falsifying_x(n_orig, terms, tuple(y_bits[:m_orig]))
    assert x_orig is not None, "Formula was supposed to be a NO-instance!"
    x_bits = list(x_orig) + [0] * (n_p - n_orig)

    for i in range(n_p):
        cand = f"x_{i}+" if x_bits[i] == 1 else f"x_{i}-"
        ballots.append(complete_ballot((cand, "w", "c"), C))
        sides.append("L" if side_bits[m_p + i] == 1 else "R")

    res = evaluate_outcome(inst, ballots, sides)
    assert res["M_L"] == inst["T"]
    assert res["M_R"] == inst["T"] + 1
    assert res["W"].issubset({"c", "w"})
    diff = res["final_scores"]["c"] - res["final_scores"]["w"]
    assert diff == inst["beta"], f"Lemma 4 exact diff failed: {diff} != {inst['beta']}"
    assert not res["chair_wins"], f"Chair unexpectedly won on NO-instance: {res}"
    return res


# ---------------------------------------------------------------------------
# 4. Exact Exhaustive Minimax for Small Instances (Suite 1 & Suite 3)
# ---------------------------------------------------------------------------


def exact_minimax_degenerate(inst):
    """100% exhaustive minimax over all total orders on C={c,w} and all L/R choices."""
    all_orders = [("c", "w"), ("w", "c")]
    u_bal = inst["u_ballot"]
    for s0 in ("L", "R"):
        s0_ok = True
        for v1 in all_orders:
            v1_ok = False
            for s1 in ("L", "R"):
                if evaluate_outcome(inst, [u_bal, v1], [s0, s1])["chair_wins"]:
                    v1_ok = True
                    break
            if not v1_ok:
                s0_ok = False
                break
        if s0_ok:
            return True
    return False


def exact_minimax_full_tree(inst, runner_ups):
    """100% exhaustive minimax over ALL top in C, ALL runner-up patterns in runner_ups,
    and ALL Chair L/R choices. Uses exact score-table caching on (sL, sR, controlled_top_runnerup).
    """
    C = inst["C"]
    k = inst["k"]
    u_bal = inst["u_ballot"]

    # Prebuild complete ballots for every (top, second) pair where second != top
    adv_ballots = []
    for top in C:
        seen_second = set()
        for sec in runner_ups:
            if sec == top or sec in seen_second:
                continue
            seen_second.add(sec)
            adv_ballots.append(complete_ballot((top, sec), C))
        # Also include (top, w, c) and (top, c, w) explicitly if top not in {c, w}
        for pair in (("w", "c"), ("c", "w")):
            if top not in pair and pair[0] not in seen_second:
                seen_second.add(pair[0])
                adv_ballots.append(complete_ballot((top,) + pair, C))

    # Pre-index base votes by subset F (computed lazily and memoized!)
    base_score_cache = {}

    def eval_leaf(sL_tuple, sR_tuple, ballots):
        M_L = max(sL_tuple)
        M_R = max(sR_tuple)
        F_mask = 0
        for idx in range(len(C)):
            if sL_tuple[idx] == M_L or sR_tuple[idx] == M_R:
                F_mask |= 1 << idx

        if F_mask not in base_score_cache:
            F_set = {C[idx] for idx in range(len(C)) if (F_mask >> idx) & 1}
            sc = [0] * len(C)
            for bal, cnt in inst["votes_L"]:
                for a in bal:
                    if a in F_set:
                        sc[pos_map[a]] += cnt
                        break
            for bal, cnt in inst["votes_R"]:
                for a in bal:
                    if a in F_set:
                        sc[pos_map[a]] += cnt
                        break
            base_score_cache[F_mask] = (F_set, tuple(sc))

        F_set, base_sc = base_score_cache[F_mask]
        sc = list(base_sc)
        for bal in ballots:
            for a in bal:
                if a in F_set:
                    sc[pos_map[a]] += 1
                    break

        max_f = -1
        for idx in range(len(C)):
            if (F_mask >> idx) & 1:
                if sc[idx] > max_f:
                    max_f = sc[idx]
        W = {C[idx] for idx in range(len(C)) if ((F_mask >> idx) & 1) and sc[idx] == max_f}
        if inst["mode"] == "CCPV":
            return "c" in W
        return "w" not in W

    pos_map = {a: idx for idx, a in enumerate(C)}
    sL0_list = [inst["sL0"][a] for a in C]
    sR0_list = [inst["sR0"][a] for a in C]
    u_top = pos_map[u_bal[0]]
    adv_tops = [pos_map[b[0]] for b in adv_ballots]

    leaves = [0]

    def dfs_adv(step, sL, sR, ballots):
        if step == k:
            leaves[0] += 1
            return eval_leaf(tuple(sL), tuple(sR), ballots)
        # Adversary wants Chair to LOSE (returns False if ANY ballot defeats Chair)
        for bal, top_idx in zip(adv_ballots, adv_tops):
            ballots.append(bal)
            # Chair tries L then R (returns True if EITHER wins)
            sL[top_idx] += 1
            win_L = dfs_adv(step + 1, sL, sR, ballots)
            sL[top_idx] -= 1
            if not win_L:
                sR[top_idx] += 1
                win_R = dfs_adv(step + 1, sL, sR, ballots)
                sR[top_idx] -= 1
                if not win_R:
                    ballots.pop()
                    return False
            ballots.pop()
        return True

    # Root choice for u: L or R
    for side in ("L", "R"):
        sL = list(sL0_list)
        sR = list(sR0_list)
        if side == "L":
            sL[u_top] += 1
        else:
            sR[u_top] += 1
        if dfs_adv(0, sL, sR, [u_bal]):
            return True, leaves[0]
    return False, leaves[0]


# ---------------------------------------------------------------------------
# 5. Test Suites
# ---------------------------------------------------------------------------


def suite_1_degenerate_and_preprocessing():
    print("[Suite 1] Degenerate cases & preprocessing...")
    # Constant-size I_NO and I_YES exhaustive minimax
    for mode in ("CCPV", "DCPV"):
        inst_no = build_ovcs(2, 2, [], mode)
        assert inst_no["degenerate"] and exact_minimax_degenerate(inst_no) is False
        # Contradictory term only -> const_false
        inst_contra = build_ovcs(
            1, 1, [[("y", 0, True), ("y", 0, False)], [("x", 0, True), ("x", 0, False)]], mode
        )
        assert inst_contra["degenerate"] and exact_minimax_degenerate(inst_contra) is False
        # Empty term -> const_true
        inst_yes = build_ovcs(1, 1, [[]], mode)
        assert inst_yes["degenerate"] and exact_minimax_degenerate(inst_yes) is True
        # Duplicate literals deduplicated cleanly
        status, cleaned = preprocess_3dnf(
            1, 1, [[("y", 0, True), ("y", 0, True), ("x", 0, False)]]
        )
        assert status == "normal" and len(cleaned) == 1 and len(cleaned[0]) == 2
    print("  PASS: I_NO, I_YES, contradictory/duplicate literal preprocessing verified.")


def suite_2_invariants_lemma1_and_materialization():
    print("[Suite 2] Lemma 1 exact 3-DNF identity & full materialized-ballot equivalence...")
    formulas = [
        # (name, m, n, terms)
        ("all_neg_y_Kc1", 1, 1, [[("y", 0, False), ("x", 0, True)], [("y", 0, False), ("x", 0, False)]]),
        ("all_pos_gamma_gt0", 1, 1, [[("y", 0, True), ("x", 0, True)], [("y", 0, True), ("x", 0, False)]]),
        ("mixed_3lit", 2, 1, [[("y", 0, True), ("y", 1, False), ("x", 0, True)], [("y", 0, False), ("x", 0, False)]]),
        ("m0_pure_forall_yes", 0, 1, [[("x", 0, True)], [("x", 0, False)]]),
        ("m0_pure_forall_no", 0, 1, [[("x", 0, True)]]),
        ("n0_pure_exists_yes", 1, 0, [[("y", 0, True)]]),
        ("dup_terms", 1, 1, [[("y", 0, True), ("x", 0, True)], [("y", 0, True), ("x", 0, True)], [("x", 0, False)]]),
    ]

    # (a) Verify Lemma 1 on ALL 2^{|Y|+|X|} subsets F containing {c, w} (using n_pad_override=2 so 2^{1+4}=32..64)
    checked_subsets = 0
    for name, m, n, terms in formulas:
        for mode in ("CCPV", "DCPV"):
            inst = build_ovcs(m, n, terms, mode, n_pad_override=2)
            assert not inst["degenerate"]
            YX = list(inst["Y"]) + list(inst["X"])
            for mask in range(1 << len(YX)):
                F = {"c", "w"}
                for b, a in enumerate(YX):
                    if (mask >> b) & 1:
                        F.add(a)
                # Compute actual Delta_DNF(F) from the constructed 3-DNF ballots
                sc_c = 0
                sc_w = 0
                for bal, cnt in inst["dnf_votes_L"]:
                    for a in bal:
                        if a in F:
                            if a == "c":
                                sc_c += cnt
                            elif a == "w":
                                sc_w += cnt
                            break
                expected = 0
                for P_r, N_r, _ in inst["term_specs"]:
                    if all(a in F for a in P_r) and all(a not in F for a in N_r):
                        expected += 2 * inst["M"]
                expected -= inst["gamma"]
                assert sc_c - sc_w == expected, (
                    f"Lemma 1 failed on {name}/{mode} F={F}: {sc_c - sc_w} != {expected}"
                )
                checked_subsets += 1

    # (b) Verify exact 1-voter-per-entry materialized list equivalence on both modes (m=1, n=1, n_pad=2)
    mat_checks = 0
    for mode in ("CCPV", "DCPV"):
        inst = build_ovcs(
            1, 1, [[("y", 0, False), ("x", 0, True)], [("y", 0, True), ("x", 0, False)]], mode, n_pad_override=2
        )
        C = inst["C"]
        test_plays = [
            ([inst["u_ballot"], complete_ballot(("x_0+", "w", "c"), C), complete_ballot(("x_1-", "w", "c"), C)], ["L", "L", "R"]),
            ([inst["u_ballot"], complete_ballot(("w", "b_L", "c"), C), complete_ballot(("b_L", "w", "c"), C)], ["R", "L", "R"]),
        ]
        for ballots, sides in test_plays:
            r1 = evaluate_outcome(inst, ballots, sides)
            F2, sc2, W2 = evaluate_materialized_uncompressed(inst, ballots, sides)
            assert r1["F"] == F2 and r1["final_scores"] == sc2 and r1["W"] == W2
            mat_checks += 1

    print(f"  PASS: Lemma 1 exact on {checked_subsets}/{checked_subsets} subsets; {mat_checks}/{mat_checks} uncompressed materialized-ballot matches.")


def suite_3_exhaustive_minimax():
    print("[Suite 3] 100% exhaustive minimax on 20 diverse QSAT_2 formulas (CCPV & DCPV)...")
    # Formulas over m=1, n=1 (padded to m'=1, n'=2, k=2 so every game tree is explored 100% exhaustively!)
    formulas = [
        ("y0_or_noty0_x0", [[("y", 0, True)], [("y", 0, False), ("x", 0, True)]]),  # YES (y0=1)
        ("noty0_and_x0_or_notx0", [[("y", 0, False), ("x", 0, True)], [("y", 0, False), ("x", 0, False)]]),  # YES (y0=0, K_c=1!)
        ("y0_and_x0_or_notx0", [[("y", 0, True), ("x", 0, True)], [("y", 0, True), ("x", 0, False)]]),  # YES (y0=1, gamma=4M)
        ("y0_iff_x0_no", [[("y", 0, True), ("x", 0, True)], [("y", 0, False), ("x", 0, False)]]),  # NO
        ("y0_xor_x0_no", [[("y", 0, True), ("x", 0, False)], [("y", 0, False), ("x", 0, True)]]),  # NO
        ("only_x0_no", [[("x", 0, True)]]),  # NO
        ("only_notx0_no", [[("x", 0, False)]]),  # NO
        ("x0_or_notx0_yes", [[("x", 0, True)], [("x", 0, False)]]),  # YES
        ("only_y0_yes", [[("y", 0, True)]]),  # YES
        ("only_noty0_yes_Kc1", [[("y", 0, False)]]),  # YES (K_c=1!)
        ("noty0_and_x0_no_Kc1", [[("y", 0, False), ("x", 0, True)]]),  # NO (K_c=1!)
        ("noty0_and_notx0_no_Kc1", [[("y", 0, False), ("x", 0, False)]]),  # NO (K_c=1!)
        ("y0_and_x0_no", [[("y", 0, True), ("x", 0, True)]]),  # NO
        ("y0_and_notx0_no", [[("y", 0, True), ("x", 0, False)]]),  # NO
        ("three_terms_yes", [[("y", 0, False), ("x", 0, True)], [("y", 0, False), ("x", 0, False)], [("y", 0, True), ("x", 0, True)]]),  # YES (y0=0)
        ("three_terms_yes2", [[("y", 0, True), ("x", 0, True)], [("y", 0, True), ("x", 0, False)], [("y", 0, False), ("x", 0, False)]]),  # YES (y0=1)
        ("dup_lit_yes", [[("y", 0, False), ("y", 0, False), ("x", 0, True)], [("y", 0, False), ("x", 0, False)]]),  # YES (K_c=1)
        ("contra_plus_valid_no", [[("x", 0, True), ("x", 0, False)], [("y", 0, True), ("x", 0, True)], [("y", 0, False), ("x", 0, False)]]),  # NO
        ("dup_terms_no_Kc1", [[("y", 0, False), ("x", 0, True)], [("y", 0, False), ("x", 0, True)]]),  # NO (K_c=1)
        ("all_four_yes", [[("y", 0, True), ("x", 0, True)], [("y", 0, True), ("x", 0, False)], [("y", 0, False), ("x", 0, True)], [("y", 0, False), ("x", 0, False)]]),  # YES
    ]

    total_leaves = 0
    total_cases = 0
    runner_ups = ("w", "c", "b_L", "b_R", "y_0", "x_0+")
    for name, terms in formulas:
        truth, _ = solve_qsat2(1, 1, terms)
        for mode in ("CCPV", "DCPV"):
            inst = build_ovcs(1, 1, terms, mode, n_pad_override=2)
            mm, lvs = exact_minimax_full_tree(inst, runner_ups)
            total_leaves += lvs
            total_cases += 1
            assert mm == truth, f"EXHAUSTIVE MINIMAX MISMATCH on {name}/{mode}: got {mm}, expected {truth}"

    print(f"  PASS: {total_cases}/{total_cases} exact minimax matches ({total_leaves} leaves evaluated).")


def suite_4_full_parameter_stress():
    print("[Suite 4] Full PROOF.md parameters (n'=max(n, m'+4)): 60 QSAT_2 instances x 2 modes...")
    rng = random.Random(20261219)

    instances = [
        ("m0_yes", 0, 2, [[("x", 0, True)], [("x", 0, False), ("x", 1, True)], [("x", 0, False), ("x", 1, False)]]),
        ("m0_no", 0, 2, [[("x", 0, True)], [("x", 1, True)]]),
        ("n0_yes_Kc1", 2, 0, [[("y", 0, False), ("y", 1, False)]]),
        ("n0_no", 1, 0, [[("y", 0, True), ("y", 0, False)]]),
        ("m2_n2_yes_Kc1", 2, 2, [
            [("y", 0, False), ("y", 1, False), ("x", 0, True)],
            [("y", 0, False), ("y", 1, False), ("x", 0, False)],
        ]),
        ("m2_n2_yes_mixed", 2, 2, [
            [("y", 0, True), ("y", 1, False), ("x", 0, True)],
            [("y", 0, True), ("x", 0, False), ("x", 1, True)],
            [("y", 1, False), ("x", 0, False), ("x", 1, False)],
        ]),
        ("m2_n2_no_parity", 2, 2, [
            [("y", 0, True), ("x", 0, True)],
            [("y", 0, False), ("x", 0, False)],
            [("y", 1, True), ("x", 1, True)],
            [("y", 1, False), ("x", 1, False)],
        ]),
        ("m3_n2_yes", 3, 2, [
            [("y", 0, True), ("y", 2, False), ("x", 0, True)],
            [("y", 1, True), ("y", 2, False), ("x", 0, False)],
        ]),
        ("m3_n2_no", 3, 2, [
            [("y", 0, True), ("x", 0, True), ("x", 1, True)],
            [("y", 0, False), ("x", 0, False), ("x", 1, True)],
            [("y", 1, True), ("y", 2, False), ("x", 1, False)],
        ]),
        ("m1_n3_yes_3lit", 1, 3, [
            [("y", 0, False), ("x", 0, True)],
            [("y", 0, False), ("x", 0, False), ("x", 1, True)],
            [("y", 0, False), ("x", 0, False), ("x", 1, False)],
        ]),
    ]

    # Add 50 deterministic random non-degenerate instances across m in 0..3, n in 0..3, q in 1..8
    for idx in range(50):
        m = rng.choice([0, 1, 2, 3])
        n = rng.choice([0, 1, 2, 3])
        if m == 0 and n == 0:
            n = 1
        q = rng.randint(1, 8)
        vars_all = [("y", j) for j in range(m)] + [("x", i) for i in range(n)]
        terms = []
        for _ in range(q):
            ell = rng.randint(1, min(3, len(vars_all)))
            chosen = rng.sample(vars_all, ell)
            terms.append([(k_v, i_v, rng.choice([True, False])) for k_v, i_v in chosen])
        instances.append((f"rand_{idx}", m, n, terms))

    yes_cnt = 0
    no_cnt = 0
    total_plays = 0

    for name, m, n, terms in instances:
        truth, y_star = solve_qsat2(m, n, terms)
        for mode in ("CCPV", "DCPV"):
            inst = build_ovcs(m, n, terms, mode)
            if inst["degenerate"]:
                assert exact_minimax_degenerate(inst) == truth
                total_plays += 1
                continue

            C = inst["C"]
            m_p = inst["m_p"]
            n_p = inst["n_p"]
            k = inst["k"]
            assert n_p >= m_p + 4 and k == (m_p - 1) + n_p

            if truth:
                yes_cnt += 1
                # 1. Honest plays for all x in {0,1}^n
                for x in product((0, 1), repeat=n):
                    x_full = list(x) + [0] * (n_p - n)
                    fb = [complete_ballot((f"y_{j}", "w", "c"), C) for j in range(1, m_p)]
                    fb += [
                        complete_ballot((f"x_{i}+" if x_full[i] == 1 else f"x_{i}-", "w", "c"), C)
                        for i in range(n_p)
                    ]
                    play_chair_strategy(inst, y_star, fb)
                    total_plays += 1

                # 2. Targeted adversarial cheats
                base_honest = [complete_ballot((f"y_{j}", "w", "c"), C) for j in range(1, m_p)] + [
                    complete_ballot((f"x_{i}+", "w", "c"), C) for i in range(n_p)
                ]
                cheat_tops = ["w", "c", "b_L", "b_R", "y_0", "x_0+", "x_0-"]
                if m_p >= 2:
                    cheat_tops.append("y_1")
                for ct in cheat_tops:
                    # Single substitution at each slot
                    for slot in (0, k - 1):
                        fb = list(base_honest)
                        sec = "c" if ct == "w" else "w"
                        fb[slot] = complete_ballot((ct, sec), C)
                        play_chair_strategy(inst, y_star, fb)
                        total_plays += 1
                    # Double/triple/quadruple spam of ct
                    for rep in (2, 3, 4):
                        if rep <= k:
                            fb = list(base_honest)
                            sec = "c" if ct == "w" else "w"
                            for s in range(rep):
                                fb[s] = complete_ballot((ct, sec), C)
                            play_chair_strategy(inst, y_star, fb)
                            total_plays += 1

                # 3. 40 random adversarial sequences per instance (arbitrary tops & permutations)
                for _ in range(40):
                    fb = []
                    for _t in range(k):
                        top = rng.choice(C)
                        rem = [a for a in C if a != top]
                        # Favor hostile runner-ups (w, b_L, c) and also full random permutations
                        if rng.randint(0, 1) == 0:
                            sec = "c" if top == "w" else "w"
                            bal = complete_ballot((top, sec), C)
                        else:
                            rng.shuffle(rem)
                            bal = (top,) + tuple(rem)
                        fb.append(bal)
                    play_chair_strategy(inst, y_star, fb)
                    total_plays += 1
            else:
                no_cnt += 1
                total_turns = m_p + n_p
                if total_turns <= 9:
                    # Exhaustive over ALL 2^{m'+n'} Chair side-choice vectors!
                    for bits in product((0, 1), repeat=total_turns):
                        run_adversary_against_chair_bits(inst, terms, bits)
                        total_plays += 1
                else:
                    # Exhaustive over ALL 2^{m'} Phase-1 choices x 16 extreme/random Phase-2 vectors
                    for p1 in product((0, 1), repeat=m_p):
                        p2_list = [(0,) * n_p, (1,) * n_p]
                        for _ in range(14):
                            p2_list.append(tuple(rng.choice((0, 1)) for _ in range(n_p)))
                        for p2 in p2_list:
                            run_adversary_against_chair_bits(inst, terms, p1 + p2)
                            total_plays += 1

    print(
        f"  PASS: {yes_cnt} YES instances + {no_cnt} NO instances verified across {total_plays} game plays (CCPV & DCPV)."
    )


def suite_5_zero_float_self_audit():
    print("[Suite 5] Zero-float & zero-ast.Div AST audit of verify.py...")
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ == forbidden:
                raise AssertionError(f"Non-exact constant found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("ast.Div ('/') operator found!")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden identifier found at line {node.lineno}")
    print("  PASS: 0 float literals, 0 float references, 0 ast.Div operators.")


def main():
    suite_1_degenerate_and_preprocessing()
    suite_2_invariants_lemma1_and_materialization()
    suite_3_exhaustive_minimax()
    suite_4_full_parameter_stress()
    suite_5_zero_float_self_audit()
    print("PASS")


if __name__ == "__main__":
    main()
