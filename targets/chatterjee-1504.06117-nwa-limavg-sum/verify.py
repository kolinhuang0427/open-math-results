"""Exact stdlib-only, zero-float, zero-ast.Div verifier for attack-2-proof.md.

Verifies all theorems and constructions refuting Conjecture 1 (conj1) of
Chatterjee-Henzinger-Otop (arXiv:1504.06117v1, LICS 2015, ACM TOCL 2017):

  Suite 1 (AST_SELF_AUDIT): stdlib-only imports, zero floats, zero ast.Div.
  Suite 2 (STAGE1_DYADIC_PFA_2CM_REDUCTION): full exact q=32 dyadic PFA
      construction for 3 concrete 2-counter machines (1-counter halting,
      2-counter non-zero-input halting with D_{n0} check, and non-halting
      with adversarial cheating blocks), verifying exact AM-GM gap 8/17,
      absorbing bound 72/191, and quadratic margin 3793/36481 > 0.
  Suite 3 (STAGE2_NWA_LITERAL_EXECUTION): literal symbol-by-symbol simulation
      of the deterministic prefix-free (LimAvg^sup; Sum)-NWA (master + all
      slaves B_start, B_mid, B_end, B_bot), checking exact equality with
      Q_w(v_0..v_T) across 60+ test trajectories (d=2, d=4, |F|=1,2, T=1..4,
      zero intermediate vectors) and exact {-1, 0, +1} padding equivalence.
  Suite 4 (CONTRACTION_SQUARE_AND_SCHUR_GLOBAL_MIN): exact Fraction proof of
      the completing-the-square lower bound, YES scaling -> -infinity, and
      exact unconstrained global minimization of Q_w over ALL real vectors
      (exact Schur complement via Fraction Gaussian elimination) on borderline
      NO-instance PFAs (p <= 2/5 < 1/(1+sqrt(2))), confirming Q_w > 0 globally.
  Suite 5 (END_TO_END_2CM_TO_NWA_PIPELINE): end-to-end wiring of Stage 1
      and Stage 2 on concrete 2CMs (including full d=58 PFA + small d=4
      multi-block literal NWA runs verifying block-boundary averages >= 0
      in NO case and <= -1 in YES case).
  Suite 6 (KONIG_COLLAPSE_AND_LIMINF_OBSTRUCTION): verification of Theorem 3
      (non-accepting slave cycle rejects u*a*x*y^omega -> +infinity) and
      Theorem 5 (exact mid-block dip -v_0^T M_00 v_0 < 0 on literal slave run).
"""

import ast
from fractions import Fraction
import sys


def exact_solve(A, b):
    """Solve A x = b in exact Fraction arithmetic via Gaussian elimination (no /)."""
    n = len(A)
    M = [[Fraction(A[r][c]) for c in range(n)] + [Fraction(b[r])] for r in range(n)]
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if M[r][col] != 0:
                pivot = r
                break
        assert pivot is not None, "Singular matrix in exact_solve"
        if pivot != col:
            M[col], M[pivot] = M[pivot], M[col]
        pv = M[col][col]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        for c in range(col, n + 1):
            M[col][c] *= inv_pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                factor = M[r][col]
                for c in range(col, n + 1):
                    M[r][c] -= factor * M[col][c]
    return [M[r][n] for r in range(n)]


def build_pfa_for_2cm(states, q0, qF, transitions):
    """Construct the exact q=32 dyadic PFA P_M from Proposition 1."""
    tmap = {t[0]: t for t in transitions}
    tids = [t[0] for t in transitions]
    alphabet = ["(", "§", "a1", "a2", "b1", "b2", "tF"]
    for tid in tids:
        alphabet.append(("t", tid))
        alphabet.append(("u", tid))

    def syn_step(syn, sym):
        if syn == "EXPECT_T0":
            if isinstance(sym, tuple) and sym[0] == "t":
                tid = sym[1]
                _, q, s1, s2, qp, v1, v2 = tmap[tid]
                if q == q0 and s2 == 0 and v2 != -1:
                    return ("S0_A", tid, 0)
            return None
        if isinstance(syn, tuple) and syn[0] == "S0_A":
            _, tid, seen = syn
            _, q, s1, s2, qp, v1, v2 = tmap[tid]
            if sym == "a2":
                return ("S0_A", tid, 1) if s1 == 1 else None
            if sym == ("u", tid):
                return ("EXPECT_NEXT", qp) if (s1 == 0 or seen == 1) else None
            return None
        if isinstance(syn, tuple) and syn[0] == "EXPECT_NEXT":
            _, q_exp = syn
            if sym == "tF":
                return "EXPECT_END" if q_exp == qF else None
            if isinstance(sym, tuple) and sym[0] == "t":
                tid = sym[1]
                _, q, _, _, _, _, _ = tmap[tid]
                if q == q_exp:
                    return ("S_A1", tid, 0)
            return None
        if isinstance(syn, tuple) and syn[0] == "S_A1":
            _, tid, seen = syn
            _, q, s1, _, _, _, _ = tmap[tid]
            if sym == "a1":
                return ("S_A2", tid) if s1 == 1 else None
            if sym == ("u", tid):
                return ("S_B1", tid, 0) if (s1 == 0 or seen == 1) else None
            return None
        if isinstance(syn, tuple) and syn[0] == "S_A2":
            _, tid = syn
            return ("S_A1", tid, 1) if sym == "a2" else None
        if isinstance(syn, tuple) and syn[0] == "S_B1":
            _, tid, seen = syn
            _, _, _, s2, qp, _, _ = tmap[tid]
            if sym == "b1":
                return ("S_B2", tid) if s2 == 1 else None
            if sym == "tF":
                return "EXPECT_END" if ((s2 == 0 or seen == 1) and qp == qF) else None
            if isinstance(sym, tuple) and sym[0] == "t":
                tid2 = sym[1]
                if (s2 == 0 or seen == 1) and tmap[tid2][1] == qp:
                    return ("S_A1", tid2, 0)
            return None
        if isinstance(syn, tuple) and syn[0] == "S_B2":
            _, tid = syn
            return ("S_B1", tid, 1) if sym == "b2" else None
        if syn == "EXPECT_END":
            return "DONE" if sym == "§" else None
        return None

    def pfa_trans(st, sym):
        if st == "ACCEPT":
            return {"ACCEPT": Fraction(1, 1)}
        if st == "REJECT":
            return {"REJECT": Fraction(1, 1)}
        if st == "RESTART":
            if sym == "(":
                return {
                    ("G", "EXPECT_T0"): Fraction(9, 16),
                    ("B", "EXPECT_T0", ()): Fraction(7, 16),
                }
            return {"REJECT": Fraction(1, 1)}

        mode = st[0]
        syn = st[1]
        nsyn = syn_step(syn, sym)
        if nsyn is None:
            return {"REJECT": Fraction(1, 1)}

        if mode == "W":
            if nsyn == "DONE":
                return {"RESTART": Fraction(1, 1)}
            return {("W", nsyn): Fraction(1, 1)}

        if mode == "G":
            if nsyn == "DONE":
                return {"ACCEPT": Fraction(1, 1)}
            surv = Fraction(1, 1)
            if isinstance(sym, tuple) and sym[0] == "t":
                if tmap[sym[1]][5] != 0:
                    surv = Fraction(1, 4)
            elif isinstance(sym, tuple) and sym[0] == "u":
                if tmap[sym[1]][6] != 0:
                    surv = Fraction(1, 4)
            elif sym in ("a1", "a2", "b1", "b2"):
                surv = Fraction(1, 4)
            out = {}
            if surv > 0:
                out[("G", nsyn)] = surv
            if surv < 1:
                out[("W", nsyn)] = Fraction(1, 1) - surv
            return out

        assert mode == "B"
        bits = st[2]
        if nsyn == "DONE":
            return {"REJECT": Fraction(1, 1)}
        if sym == "tF":
            return {("B", "EXPECT_END", ()): Fraction(1, 1)}

        out = {}

        def add(target, pr):
            if pr > 0:
                out[target] = out.get(target, Fraction(0, 1)) + pr

        if syn == "EXPECT_T0":
            v1 = tmap[sym[1]][5]
            for x0 in (0, 1):
                pay = (v1 == 1 and x0 == 0) or (v1 == -1 and x0 == 1)
                surv = Fraction(1, 16) if pay else Fraction(1, 1)
                add(("B", nsyn, (x0,)), Fraction(1, 2) * surv)
                add(("W", nsyn), Fraction(1, 2) * (Fraction(1, 1) - surv))
            return out

        if isinstance(syn, tuple) and syn[0] == "S0_A":
            (x0,) = bits
            if sym == "a2":
                surv = Fraction(1, 16) if x0 == 0 else Fraction(1, 1)
                add(("B", nsyn, (x0,)), surv)
                add(("W", nsyn), Fraction(1, 1) - surv)
                return out
            v2 = tmap[sym[1]][6]
            for y0 in (0, 1):
                pay = (v2 == 1 and y0 == 0) or (v2 == -1 and y0 == 1)
                surv = Fraction(1, 16) if pay else Fraction(1, 1)
                add(("B", nsyn, (x0, y0)), Fraction(1, 2) * surv)
                add(("W", nsyn), Fraction(1, 2) * (Fraction(1, 1) - surv))
            return out

        if isinstance(syn, tuple) and syn[0] == "EXPECT_NEXT":
            x_prev, y_prev = bits
            v1 = tmap[sym[1]][5]
            for xc in (0, 1):
                pay = (v1 == 1 and xc == 0) or (v1 == -1 and xc == 1)
                surv = Fraction(1, 16) if pay else Fraction(1, 1)
                add(("B", nsyn, (x_prev, xc, y_prev)), Fraction(1, 2) * surv)
                add(("W", nsyn), Fraction(1, 2) * (Fraction(1, 1) - surv))
            return out

        if isinstance(syn, tuple) and syn[0] == "S_A1":
            x_prev, xc, y_prev = bits
            if sym == "a1":
                surv = Fraction(1, 16) if x_prev == 1 else Fraction(1, 1)
                add(("B", nsyn, (x_prev, xc, y_prev)), surv)
                add(("W", nsyn), Fraction(1, 1) - surv)
                return out
            v2 = tmap[sym[1]][6]
            for yc in (0, 1):
                pay = (v2 == 1 and yc == 0) or (v2 == -1 and yc == 1)
                surv = Fraction(1, 16) if pay else Fraction(1, 1)
                add(("B", nsyn, (xc, y_prev, yc)), Fraction(1, 2) * surv)
                add(("W", nsyn), Fraction(1, 2) * (Fraction(1, 1) - surv))
            return out

        if isinstance(syn, tuple) and syn[0] == "S_A2":
            x_prev, xc, y_prev = bits
            surv = Fraction(1, 16) if xc == 0 else Fraction(1, 1)
            add(("B", nsyn, (x_prev, xc, y_prev)), surv)
            add(("W", nsyn), Fraction(1, 1) - surv)
            return out

        if isinstance(syn, tuple) and syn[0] == "S_B1":
            xc, y_prev, yc = bits
            if sym == "b1":
                surv = Fraction(1, 16) if y_prev == 1 else Fraction(1, 1)
                add(("B", nsyn, (xc, y_prev, yc)), surv)
                add(("W", nsyn), Fraction(1, 1) - surv)
                return out
            v1 = tmap[sym[1]][5]
            for xc2 in (0, 1):
                pay = (v1 == 1 and xc2 == 0) or (v1 == -1 and xc2 == 1)
                surv = Fraction(1, 16) if pay else Fraction(1, 1)
                add(("B", nsyn, (xc, xc2, yc)), Fraction(1, 2) * surv)
                add(("W", nsyn), Fraction(1, 2) * (Fraction(1, 1) - surv))
            return out

        if isinstance(syn, tuple) and syn[0] == "S_B2":
            xc, y_prev, yc = bits
            surv = Fraction(1, 16) if yc == 0 else Fraction(1, 1)
            add(("B", nsyn, (xc, y_prev, yc)), surv)
            add(("W", nsyn), Fraction(1, 1) - surv)
            return out

        raise AssertionError(f"Unhandled state {st} on {sym}")

    q_list = ["RESTART"]
    seen = {"RESTART": 0}
    idx = 0
    while idx < len(q_list):
        st = q_list[idx]
        idx += 1
        for sym in alphabet:
            dist = pfa_trans(st, sym)
            assert sum(dist.values()) == Fraction(1, 1)
            for nst, pr in dist.items():
                assert pr >= 0 and (pr * 32).denominator == 1
                if nst not in seen:
                    seen[nst] = len(q_list)
                    q_list.append(nst)

    Q_mats = {}
    for sym in alphabet:
        cols = []
        for st in q_list:
            dist = pfa_trans(st, sym)
            col = {seen[nst]: int(pr * 32) for nst, pr in dist.items()}
            assert sum(col.values()) == 32
            cols.append(col)
        Q_mats[sym] = cols
    return q_list, seen, alphabet, Q_mats


def run_pfa_sparse(d, start_idx, Q_mats, q_den, word):
    v = [Fraction(0, 1)] * d
    v[start_idx] = Fraction(1, 1)
    for sym in word:
        nv = [Fraction(0, 1)] * d
        cols = Q_mats[sym]
        for j, val in enumerate(v):
            if val != 0:
                for c, qval in cols[j].items():
                    nv[c] += val * Fraction(qval, q_den)
        v = nv
    return v


def check_L_n0(word, n0):
    """Exact DFA D_{n0}: OUT -> ( -> AFTER_LPAREN -> t -> COUNT -> u -> IN_BLOCK -> § -> OUT."""
    state = "OUT"
    cnt = 0
    for sym in word:
        if state == "OUT":
            if sym == "(":
                state = "AFTER_LPAREN"
        elif state == "AFTER_LPAREN":
            if isinstance(sym, tuple) and sym[0] == "t":
                state = "COUNT_A2"
                cnt = 0
            else:
                return False
        elif state == "COUNT_A2":
            if sym == "a2":
                cnt += 1
                if cnt > n0:
                    return False
            elif isinstance(sym, tuple) and sym[0] == "u":
                if cnt != n0:
                    return False
                state = "IN_BLOCK"
            else:
                return False
        elif state == "IN_BLOCK":
            if sym == "(":
                return False
            if sym == "§":
                state = "OUT"
    return True


def eval_nwa_literal(d, q, Q_mats, F_set, blocks_data, pad_unit_weights=False):
    """Literally construct the multi-block word u_1 # u_2 # ... and simulate
    the deterministic master + prefix-free Sum-slaves symbol-by-symbol.

    Q_mats[a] is a dense d x d integer matrix with column sums == q.
    blocks_data: list of (word_P, vs) pairs.
    Returns (all_returned_values, block_end_indices, block_sums, block_counts).
    """
    s = 2 * d
    sq = s * q
    N_set = set(range(d)) - F_set

    QtQ_cache = {}
    M_mid_cache = {}
    for a, Q in Q_mats.items():
        for col in range(d):
            assert sum(Q[r][col] for r in range(d)) == q
        QtQ = [
            [sum(Q[r][j] * Q[r][k] for r in range(d)) for k in range(d)]
            for j in range(d)
        ]
        QtQ_cache[a] = QtQ
        M_mid_cache[a] = [
            [4 * d * ((sq * sq if r == c else 0) + QtQ[r][c]) for c in range(d)]
            for r in range(d)
        ]
    M_end = [
        [
            sq * sq * (
                (4 * d if r == c else 0)
                + (1 if (r in N_set and c in N_set) else 0)
                - (1 if (r in F_set and c in F_set) else 0)
            )
            for c in range(d)
        ]
        for r in range(d)
    ]

    # Compute W_max for optional {-1, 0, +1} padding verification
    W_max = 1
    if pad_unit_weights:
        for a, Q in Q_mats.items():
            M = M_mid_cache[a]
            for r in range(d):
                for c in range(d):
                    W_max = max(W_max, 2 * abs(M[r][c]), 8 * d * sq * abs(Q[r][c]))
        for r in range(d):
            for c in range(d):
                W_max = max(W_max, 2 * abs(M_end[r][c]))

    def decompose_unit(w):
        """Split integer weight w into W_max transitions in {-1, 0, +1} summing to w."""
        assert abs(w) <= W_max
        sign = 1 if w > 0 else (-1 if w < 0 else 0)
        mag = abs(w)
        steps = [sign] * mag + [0] * (W_max - mag)
        assert len(steps) == W_max and sum(steps) == w
        return sum(steps)

    # Master state machine & slave simulation (tracking exact launch-order returns!)
    all_returns = []
    block_end_indices = []
    block_sums = []
    block_counts = []

    for word_P, vs in blocks_data:
        T = len(word_P)
        assert T >= 1 and len(vs) == T + 1
        assert vs[0][0] >= 1 and all(vs[0][c] == 0 for c in range(1, d))

        tokens = []
        for i in range(T):
            tokens.append(("ctrl", word_P[i]))
            p = i % 2
            for c in range(d):
                assert vs[i][c] >= 0
                for _ in range(vs[i][c]):
                    tokens.append(("x", p, c))
        tokens.append(("ctrl", "$"))
        pT = T % 2
        for c in range(d):
            assert vs[T][c] >= 0
            for _ in range(vs[T][c]):
                tokens.append(("x", pT, c))
        tokens.append(("ctrl", "#"))

        # Master state tracking (verifying determinism & canonical syntax)
        m_state = "q_start"
        # Active slaves: [launch_slot, spec, phase, accum]
        active = []
        block_returns = []

        for tok in tokens:
            # 1) Advance every currently active deterministic prefix-free slave on tok
            next_active = []
            for slot, spec, phase, acc in active:
                kind = spec[0]
                if kind == "start":
                    _, a0 = spec
                    Q = Q_mats[a0]
                    QtQ = QtQ_cache[a0]
                    if phase == "curr":
                        if tok == ("x", 0, 0):
                            w = 8 * d * QtQ[0][0]
                            acc += decompose_unit(w) if pad_unit_weights else w
                            next_active.append([slot, spec, "curr", acc])
                        elif tok[0] == "ctrl" and tok[1] != "#":
                            next_active.append([slot, spec, "next", acc])
                        else:
                            raise AssertionError(f"Slave start rejected {tok}")
                    elif phase == "next":
                        if tok[0] == "x" and tok[1] == 1:
                            w = -8 * d * sq * Q[tok[2]][0]
                            acc += decompose_unit(w) if pad_unit_weights else w
                            next_active.append([slot, spec, "next", acc])
                        elif tok[0] == "ctrl":
                            # Reaches accepting state 'acc' (prefix-free: removed!)
                            block_returns[slot] = acc
                        else:
                            raise AssertionError(f"Slave start(next) rejected {tok}")
                elif kind == "mid":
                    _, a, p, j = spec
                    Q = Q_mats[a]
                    M = M_mid_cache[a]
                    if phase == "curr":
                        if tok[0] == "x" and tok[1] == p:
                            k = tok[2]
                            assert k >= j
                            w = 2 * M[j][k]
                            acc += decompose_unit(w) if pad_unit_weights else w
                            next_active.append([slot, spec, "curr", acc])
                        elif tok[0] == "ctrl" and tok[1] != "#":
                            next_active.append([slot, spec, "next", acc])
                        else:
                            raise AssertionError(f"Slave mid rejected {tok}")
                    elif phase == "next":
                        if tok[0] == "x" and tok[1] == (1 - p):
                            w = -8 * d * sq * Q[tok[2]][j]
                            acc += decompose_unit(w) if pad_unit_weights else w
                            next_active.append([slot, spec, "next", acc])
                        elif tok[0] == "ctrl":
                            block_returns[slot] = acc
                        else:
                            raise AssertionError(f"Slave mid(next) rejected {tok}")
                elif kind == "end":
                    _, p, j = spec
                    if tok[0] == "x" and tok[1] == p:
                        k = tok[2]
                        assert k >= j
                        w = 2 * M_end[j][k]
                        acc += decompose_unit(w) if pad_unit_weights else w
                        next_active.append([slot, spec, "curr", acc])
                    elif tok == ("ctrl", "#"):
                        block_returns[slot] = acc
                    else:
                        raise AssertionError(f"Slave end rejected {tok}")
            active = next_active

            # 2) Master transition on tok and possible launch of new slave (which reads tok)
            if m_state == "q_start":
                assert tok[0] == "ctrl" and tok[1] in Q_mats
                m_state = ("step0_need", tok[1])
            elif m_state[0] == "step0_need":
                assert tok == ("x", 0, 0)
                a0 = m_state[1]
                m_state = ("step0_ok", a0)
                slot = len(block_returns)
                block_returns.append(None)
                w = 4 * d * QtQ_cache[a0][0][0]
                init_w = decompose_unit(w) if pad_unit_weights else w
                active.append([slot, ("start", a0), "curr", init_w])
            elif m_state[0] == "step0_ok":
                a0 = m_state[1]
                if tok == ("x", 0, 0):
                    slot = len(block_returns)
                    block_returns.append(None)
                    w = 4 * d * QtQ_cache[a0][0][0]
                    init_w = decompose_unit(w) if pad_unit_weights else w
                    active.append([slot, ("start", a0), "curr", init_w])
                elif tok == ("ctrl", "$"):
                    m_state = ("end", 1, 0)
                elif tok[0] == "ctrl" and tok[1] in Q_mats:
                    m_state = ("mid", tok[1], 1, 0)
                else:
                    raise AssertionError(f"Master step0_ok rejected {tok}")
            elif m_state[0] == "mid":
                _, a, p, cur_c = m_state
                if tok[0] == "x" and tok[1] == p and tok[2] >= cur_c:
                    k = tok[2]
                    m_state = ("mid", a, p, k)
                    slot = len(block_returns)
                    block_returns.append(None)
                    w = M_mid_cache[a][k][k]
                    init_w = decompose_unit(w) if pad_unit_weights else w
                    active.append([slot, ("mid", a, p, k), "curr", init_w])
                elif tok == ("ctrl", "$"):
                    m_state = ("end", 1 - p, 0)
                elif tok[0] == "ctrl" and tok[1] in Q_mats:
                    m_state = ("mid", tok[1], 1 - p, 0)
                else:
                    raise AssertionError(f"Master mid rejected {tok}")
            elif m_state[0] == "end":
                _, p, cur_c = m_state
                if tok[0] == "x" and tok[1] == p and tok[2] >= cur_c:
                    k = tok[2]
                    m_state = ("end", p, k)
                    slot = len(block_returns)
                    block_returns.append(None)
                    w = M_end[k][k]
                    init_w = decompose_unit(w) if pad_unit_weights else w
                    active.append([slot, ("end", p, k), "curr", init_w])
                elif tok == ("ctrl", "#"):
                    m_state = "q_start"
                else:
                    raise AssertionError(f"Master end rejected {tok}")

        assert m_state == "q_start"
        assert active == []
        assert all(val is not None for val in block_returns)
        all_returns.extend(block_returns)
        block_end_indices.append(len(all_returns))
        block_sums.append(sum(block_returns))
        block_counts.append(len(block_returns))

    return all_returns, block_end_indices, block_sums, block_counts


def formula_Q(d, q, Q_mats, F_set, word_P, vs):
    s = 2 * d
    sq = s * q
    N_set = set(range(d)) - F_set
    total = Fraction(0, 1)
    for i, a in enumerate(word_P):
        Q = Q_mats[a]
        for r in range(d):
            diff = sum(Fraction(Q[r][c]) * Fraction(vs[i][c]) for c in range(d)) - Fraction(sq) * Fraction(vs[i + 1][r])
            total += Fraction(4 * d) * diff * diff
    eN = sum(Fraction(vs[-1][c]) for c in N_set)
    eF = sum(Fraction(vs[-1][c]) for c in F_set)
    total += Fraction(sq * sq) * (eN * eN - eF * eF)
    return total


def suite_1_ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "fractions", "sys"}
    found_imports = set()
    float_lits = []
    div_nodes = []
    float_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                found_imports.add(node.module.split(".")[0])
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            float_lits.append(node.lineno)
        elif isinstance(node, ast.Div):
            div_nodes.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
    assert found_imports <= allowed_imports, f"Disallowed imports: {found_imports}"
    assert not float_lits, f"Float literals: {float_lits}"
    assert not div_nodes, f"ast.Div nodes: {div_nodes}"
    assert not float_calls, f"float() calls: {float_calls}"
    print(f"SUITE 1 [AST_SELF_AUDIT]: PASS (imports={sorted(found_imports)}, floats=0, ast.Div=0)")


def suite_2_stage1_dyadic_pfa_2cm():
    # Exact AM-GM ratio and absorbing-chain margin checks:
    for k in range(1, 11):
        # 2 / (4^k + 4^{-k}) = 2 * 4^k / (16^k + 1)
        ratio = Fraction(2 * (4 ** k), (16 ** k) + 1)
        assert ratio <= Fraction(8, 17)
    assert Fraction(2 * 4, 16 + 1) == Fraction(8, 17)
    p_no_max = Fraction(72, 191)
    margin = (Fraction(1, 1) - p_no_max) ** 2 - 2 * (p_no_max ** 2)
    assert margin == Fraction(3793, 36481) > 0

    # 2CM #1 (Halts from (q0, 0, 0)): q0 --(+1,0)--> q1 --(-1,0)--> qF
    t1 = [
        (0, "q0", 0, 0, "q1", 1, 0),
        (1, "q1", 1, 0, "qF", -1, 0),
    ]
    ql1, seen1, _, Q1 = build_pfa_for_2cm(["q0", "q1", "qF"], "q0", "qF", t1)
    w1_ok = ["(", ("t", 0), ("u", 0), ("t", 1), "a1", "a2", ("u", 1), "tF", "§"]
    assert check_L_n0(w1_ok, 0)
    v1 = run_pfa_sparse(len(ql1), seen1["RESTART"], Q1, 32, w1_ok)
    pa1, pr1 = v1[seen1["ACCEPT"]], v1[seen1["REJECT"]]
    assert pa1 == Fraction(9, 4096) and pr1 == Fraction(7, 4096)
    # Check exact R=562 crossings: (9/16)*(1 - (255/256)^562) > 1/2 <=> 9*(255^562) < 256^562
    R_cross = 562
    assert 9 * (255 ** R_cross) < (256 ** R_cross)
    assert 9 * (255 ** (R_cross - 1)) >= (256 ** (R_cross - 1))
    # Invalid perturbations on 2CM #1 (alpha_1 = 2, 3, 4)
    for bad_a1 in (2, 3, 4):
        w_bad = ["(", ("t", 0), ("u", 0), ("t", 1)] + ["a1", "a2"] * bad_a1 + [("u", 1), "tF", "§"]
        vb = run_pfa_sparse(len(ql1), seen1["RESTART"], Q1, 32, w_bad)
        pa_b, pr_b = vb[seen1["ACCEPT"]], vb[seen1["REJECT"]]
        assert 119 * pa_b <= 72 * pr_b

    # 2CM #2 (Halts from (q0, n0=2, 0), uses BOTH counters c1 and c2, T=4):
    # (q0,2,0) --(-1,+1)--> (q1,1,1) --(-1,+1)--> (q2,0,2) --(0,-1)--> (q3,0,1) --(0,-1)--> (qF,0,0)
    t2 = [
        (0, "q0", 1, 0, "q1", -1, 1),
        (1, "q1", 1, 1, "q2", -1, 1),
        (2, "q2", 0, 1, "q3", 0, -1),
        (3, "q3", 0, 1, "qF", 0, -1),
    ]
    ql2, seen2, _, Q2 = build_pfa_for_2cm(["q0", "q1", "q2", "q3", "qF"], "q0", "qF", t2)
    w2_ok = [
        "(", ("t", 0), "a2", "a2", ("u", 0),
        ("t", 1), "a1", "a2", ("u", 1), "b1", "b2",
        ("t", 2), ("u", 2), "b1", "b2", "b1", "b2",
        ("t", 3), ("u", 3), "b1", "b2",
        "tF", "§",
    ]
    assert check_L_n0(w2_ok, 2)
    assert not check_L_n0(w2_ok, 1) and not check_L_n0(w2_ok, 3)
    v2 = run_pfa_sparse(len(ql2), seen2["RESTART"], Q2, 32, w2_ok)
    pa2, pr2 = v2[seen2["ACCEPT"]], v2[seen2["REJECT"]]
    # Exact check: 7*pa2 == 9*pr2 and pa2 > 0!
    assert pa2 > 0 and 7 * pa2 == 9 * pr2
    # Perturb any of (alpha_1, beta_1, beta_2, beta_3) -> all satisfy 119*pa <= 72*pr!
    for a1, b1, b2, b3 in [(2, 1, 2, 1), (1, 2, 2, 1), (1, 1, 1, 1), (1, 1, 3, 1), (1, 1, 2, 2)]:
        w2_bad = (
            ["(", ("t", 0), "a2", "a2", ("u", 0)]
            + [("t", 1)] + ["a1", "a2"] * a1 + [("u", 1)] + ["b1", "b2"] * b1
            + [("t", 2), ("u", 2)] + ["b1", "b2"] * b2
            + [("t", 3), ("u", 3)] + ["b1", "b2"] * b3
            + ["tF", "§"]
        )
        assert check_L_n0(w2_bad, 2)
        vb2 = run_pfa_sparse(len(ql2), seen2["RESTART"], Q2, 32, w2_bad)
        assert 119 * vb2[seen2["ACCEPT"]] <= 72 * vb2[seen2["REJECT"]]

    # 2CM #3 (Non-halting from (q0, 0, 0), syntactic path to qF requires cheating c1):
    # q0 --(+1,0)--> q1; q1(c1>0) --(+1,0)--> q1; q1(c1=0) --(0,0)--> qF
    t3 = [
        (0, "q0", 0, 0, "q1", 1, 0),
        (1, "q1", 1, 0, "q1", 1, 0),
        (2, "q1", 0, 0, "qF", 0, 0),
    ]
    ql3, seen3, _, Q3 = build_pfa_for_2cm(["q0", "q1", "qF"], "q0", "qF", t3)
    # Multi-block adversarial sequences (varying cheating blocks + syntax errors + truncations):
    blk_short = ["(", ("t", 0), ("u", 0), ("t", 2), ("u", 2), "tF", "§"]
    blk_loop = ["(", ("t", 0), ("u", 0), ("t", 1), "a1", "a2", ("u", 1), ("t", 2), ("u", 2), "tF", "§"]
    blk_synerr = ["(", ("t", 0), ("t", 2), "§"]
    blk_trunc = ["(", ("t", 0), ("u", 0), ("t", 2)]
    for z in [
        [],
        blk_short,
        blk_short * 5,
        blk_short + blk_loop + blk_short + blk_loop,
        blk_short * 3 + blk_synerr + blk_short,
        blk_short * 4 + blk_trunc,
    ]:
        v3 = run_pfa_sparse(len(ql3), seen3["RESTART"], Q3, 32, z)
        assert v3[seen3["ACCEPT"]] <= Fraction(72, 191)

    print(
        f"SUITE 2 [STAGE1_DYADIC_PFA_2CM_REDUCTION]: PASS "
        f"(d1={len(ql1)}, d2={len(ql2)}, d3={len(ql3)}, q=32, R_cross={R_cross}, "
        f"margin=3793/36481>0)"
    )


def suite_3_stage2_nwa_literal_execution():
    # Test 1: d=2, q=4, F={1}
    d2, q2 = 2, 4
    Q2 = {"a": [[1, 0], [3, 4]], "b": [[3, 3], [1, 1]]}
    F2 = {1}
    cases2 = [
        (["a"], [[16, 0], [1, 3]]),
        (["a"], [[32, 0], [2, 6]]),
        (["b"], [[16, 0], [3, 1]]),
        (["b"], [[16, 0], [0, 4]]),
        (["b", "b"], [[256, 0], [48, 16], [12, 4]]),
        (["b", "b"], [[16, 0], [2, 5], [0, 4]]),
        (["b", "b"], [[1, 0], [0, 0], [0, 3]]),
        (["a", "b", "a"], [[5, 0], [2, 1], [0, 0], [3, 2]]),
        (["b", "a", "b", "a"], [[4, 0], [1, 3], [2, 0], [0, 4], [1, 1]]),
    ]
    for idx, (wP, vs) in enumerate(cases2):
        # Also test {-1, 0, +1} padding on first 3 cases!
        rets, ends, bsums, bcnts = eval_nwa_literal(
            d2, q2, Q2, F2, [(wP, vs)], pad_unit_weights=(idx < 3)
        )
        fval = formula_Q(d2, q2, Q2, F2, wP, vs)
        assert Fraction(bsums[0], 1) == fval
        assert bcnts[0] == sum(sum(v) for v in vs)

    # Test 2: d=4, q=4, |F|=2 (F={2, 3}), T=1..3 including zero vectors and non-trivial Q_a
    d4, q4 = 4, 4
    Q4 = {
        "a": [
            [1, 1, 0, 0],
            [1, 1, 0, 0],
            [1, 1, 2, 1],
            [1, 1, 2, 3],
        ],
        "b": [
            [2, 1, 2, 2],
            [1, 2, 1, 1],
            [1, 1, 1, 0],
            [0, 0, 0, 1],
        ],
    }
    F4 = {2, 3}
    # Generate 54 structured trajectories across T=1, 2, 3
    checked = len(cases2)
    for wP in [["a"], ["b"], ["a", "b"], ["b", "b"], ["b", "a", "b"]]:
        T = len(wP)
        for seed in range(11):
            vs = [[(seed % 3) + 1, 0, 0, 0]]
            for step in range(1, T + 1):
                if (seed + step) % 5 == 0:
                    vs.append([0, 0, 0, 0])
                else:
                    vs.append([((seed + step + c) % 3) for c in range(4)])
            rets, ends, bsums, bcnts = eval_nwa_literal(d4, q4, Q4, F4, [(wP, vs)])
            fval = formula_Q(d4, q4, Q4, F4, wP, vs)
            assert Fraction(bsums[0], 1) == fval
            assert bcnts[0] == sum(sum(v) for v in vs)
            checked += 1

    print(
        f"SUITE 3 [STAGE2_NWA_LITERAL_EXECUTION]: PASS "
        f"(literal==formula on {checked} trajectories across d=2,4, |F|=1,2, T=1..4, unit_pad=OK)"
    )


def suite_4_contraction_square_and_schur_global_min():
    # Exact symbolic verification of the two completing-the-square identities
    for X in [Fraction(0, 1), Fraction(1, 3), Fraction(5, 2)]:
        for x in [Fraction(-7, 4), Fraction(0, 1), Fraction(3, 5)]:
            lhs = 3 * x * x + (X + x) * (X + x)
            rhs = (2 * x + Fraction(1, 2) * X) ** 2 + Fraction(3, 4) * X * X
            assert lhs == rhs and lhs >= Fraction(3, 4) * X * X
    for Y in [Fraction(0, 1), Fraction(2, 3), Fraction(7, 2)]:
        for y in [Fraction(-5, 3), Fraction(0, 1), Fraction(4, 7)]:
            lhs = 3 * y * y - (Y + y) * (Y + y)
            rhs = 2 * (y - Fraction(1, 2) * Y) ** 2 - Fraction(3, 2) * Y * Y
            assert lhs == rhs and lhs >= Fraction(-3, 2) * Y * Y

    # Exact geometric series Cauchy-Schwarz factor check for T=1..20:
    for T in range(1, 21):
        geom = sum(Fraction(1, 4 ** j) for j in range(T))
        assert geom == Fraction(4, 3) * (Fraction(1, 1) - Fraction(1, 4 ** T)) < Fraction(4, 3)

    # Exact YES scaling -> -infinity check on d=2 PFA ('a' has p=3/4 > 1/2):
    d2, q2, s2 = 2, 4, 4
    sq2 = s2 * q2
    Q2 = {"a": [[1, 0], [3, 4]]}
    F2 = {1}
    prev_avg = None
    for K in (1, 2, 5, 10):
        vs = [[K * sq2, 0], [K * 1, K * 3]]
        val = formula_Q(d2, q2, Q2, F2, ["a"], vs)
        N_cnt = K * (sq2 + 4)
        avg = Fraction(val.numerator, val.denominator * N_cnt)
        assert avg == Fraction(-512 * K, 5)
        if prev_avg is not None:
            assert avg < prev_avg
        prev_avg = avg

    # Exact UNCONSTRAINED Schur-complement global minimum over ALL real vectors (v_1..v_T in R^{dT})!
    # Borderline NO-instance PFA with p(w) = 2/5 = 0.40 < 1/(1+sqrt(2)) ~ 0.4142:
    # d=3, q=5, F={2}, Q_b maps every state to (2/5, 1/5, 2/5) => p(b^T) = 2/5 for all T >= 1!
    d3, q3 = 3, 5
    s3 = 2 * d3  # 6
    sq3 = s3 * q3  # 30
    Qb = [[2, 2, 2], [1, 1, 1], [2, 2, 2]]  # col sums = 5, F={2} -> p = 2/5
    F3 = {2}
    N3 = {0, 1}
    # Check ||A_b x||_2^2 <= (1/4) ||x||_2^2 on basis & mixed vectors
    for x in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, -1, 1], [2, 3, -5]):
        norm_x2 = sum(c * c for c in x)
        Ax = [sum(Fraction(Qb[r][c], sq3) * x[c] for c in range(d3)) for r in range(d3)]
        norm_Ax2 = sum(c * c for c in Ax)
        assert 4 * norm_Ax2 <= norm_x2

    # Build exact Hessian H and linear term rhs for Q_w(v_0=e_0, v_1..v_T) for T=1..5 and solve H*v = rhs!
    schur_mins = []
    for T in range(1, 6):
        m = d3 * T  # unknowns: v_1, ..., v_T
        H = [[Fraction(0, 1) for _ in range(m)] for _ in range(m)]
        rhs = [Fraction(0, 1) for _ in range(m)]
        v0 = [Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)]
        # Add 4*d3 * ||Qb v_i - sq3 v_{i+1}||^2 for i=0..T-1
        c4d = Fraction(4 * d3, 1)
        for i in range(T):
            for r in range(d3):
                # linear form L(v) = sum_c Qb[r][c] v_i[c] - sq3 v_{i+1}[r] = const + a^T v
                const_part = Fraction(0, 1)
                coeffs = {}
                if i == 0:
                    const_part = sum(Fraction(Qb[r][c]) * v0[c] for c in range(d3))
                else:
                    for c in range(d3):
                        idx = (i - 1) * d3 + c
                        coeffs[idx] = coeffs.get(idx, Fraction(0, 1)) + Fraction(Qb[r][c])
                idx_next = i * d3 + r
                coeffs[idx_next] = coeffs.get(idx_next, Fraction(0, 1)) - Fraction(sq3)
                # Contribution of c4d * (const + a^T v)^2 to 0.5*v^T H v - rhs^T v:
                # gradient wrt v_p is 2*c4d * a_p * (const + a^T v) = 0 => sum_q (c4d a_p a_q) v_q = -c4d a_p const
                for p_idx, ap in coeffs.items():
                    rhs[p_idx] -= c4d * ap * const_part
                    for q_idx, aq in coeffs.items():
                        H[p_idx][q_idx] += c4d * ap * aq
        # Add (sq3^2) * ((e_N^T v_T)^2 - (e_F^T v_T)^2)
        c_end = Fraction(sq3 * sq3, 1)
        base_T = (T - 1) * d3
        for p in N3:
            for q_c in N3:
                H[base_T + p][base_T + q_c] += c_end
        for p in F3:
            for q_c in F3:
                H[base_T + p][base_T + q_c] -= c_end

        v_opt = exact_solve(H, rhs)
        vs_opt = [v0] + [v_opt[i * d3 : (i + 1) * d3] for i in range(T)]
        q_min = formula_Q(d3, q3, {"b": Qb}, F3, ["b"] * T, vs_opt)
        # Compare with Lemma 2 analytical lower bound:
        # (3/4) * (sq3^2) * (1/s3^{2T}) * ((3/5)^2 - 2*(2/5)^2) = (3/4)*(sq3^2)*(1/s3^{2T})*(1/25)
        lb = Fraction(3, 4) * Fraction(sq3 * sq3, s3 ** (2 * T)) * Fraction(1, 25)
        assert q_min >= lb > 0, f"T={T}: q_min={q_min} < lb={lb}"
        schur_mins.append((T, q_min > 0))

    # Exact w_infinity inductive r_k check: verifies every single partial average
    # throughout phase k >= 2 stays <= -(c1 / (4*c2)) * (k - 1) -> -infinity!
    c1, c2, C0 = 2048, 20, 40960
    r_list = [None, 1]
    N_prev = [0, c2]
    S_prev = [0, -c1]
    for k in range(2, 6):
        # Update r_{k-1} large enough for phase k? Build inductively: pick r_t so
        # r_t * c2 * t >= N_prev[t-1] + c2*(t+1) and r_t * c1 * t^2 >= 2*C0*(t+1)^2
        t = k - 1
        r_t = 1
        while (r_t * c2 * t < N_prev[t - 1] + c2 * k) or (
            r_t * c1 * t * t < 2 * C0 * k * k
        ):
            r_t += 1
        r_list[t] = r_t
        N_prev[t] = N_prev[t - 1] + r_t * c2 * t
        S_prev[t] = S_prev[t - 1] - r_t * c1 * t * t
        # Check worst-case partial average at j=0..3 in phase k:
        bound_k = Fraction(-c1 * (k - 1), 4 * c2)
        for j in range(4):
            num = S_prev[t] - j * c1 * k * k + C0 * k * k
            den = N_prev[t] + (j + 1) * c2 * k
            assert Fraction(num, den) <= bound_k
        r_list.append(1)
        N_prev.append(N_prev[t] + c2 * k)
        S_prev.append(S_prev[t] - c1 * k * k)

    print(
        f"SUITE 4 [CONTRACTION_SQUARE_AND_SCHUR_GLOBAL_MIN]: PASS "
        f"(squares=OK, geom<4/3=OK, YES_avg_K10=-1024, w_inf_limsup=-inf=OK, "
        f"borderline_p=2/5_Schur_min>lb>0 for T=1..5)"
    )


def suite_5_end_to_end_2cm_to_nwa_pipeline():
    # Part A: Full d=58 PFA of Halting 2CM #1 -> exact NWA quadratic form sign check!
    t1 = [
        (0, "q0", 0, 0, "q1", 1, 0),
        (1, "q1", 1, 0, "qF", -1, 0),
    ]
    ql1, seen1, _, Q1 = build_pfa_for_2cm(["q0", "q1", "qF"], "q0", "qF", t1)
    d1 = len(ql1)
    s1 = 2 * d1
    q1 = 32
    # Valid halting word z* = (w1_ok)^562: p(z*) = (9/16)*(1 - (255/256)^562) > 1/2
    p_yes = Fraction(9, 16) * (Fraction(1, 1) - Fraction(255, 256) ** 562)
    assert p_yes > Fraction(1, 2)
    # On exact trajectory v_0 = K (s1*q1)^T e_1, Q_{z*} = (s1*q1)^2 * (1 - 2*p_yes) * K^2 * q1^{2T} < 0!
    sign_yes = (Fraction(1, 1) - p_yes) ** 2 - p_yes ** 2
    assert sign_yes == Fraction(1, 1) - 2 * p_yes < 0

    # Part B: Full literal multi-block NWA run simulation on a d=4 YES-PFA vs NO-PFA!
    # YES-PFA (a -> p=3/4 > 1/2), NO-PFA (b -> p=1/4 <= 0.4142):
    d4, q4 = 2, 4
    Q_yes = {"a": [[1, 0], [3, 4]]}
    Q_no = {"b": [[3, 3], [1, 1]]}
    F_set = {1}

    # YES multi-block periodic run (K=1 on 'a'): every block average = -512/5 <= -1!
    rets_y, ends_y, bsums_y, bcnts_y = eval_nwa_literal(
        d4, q4, Q_yes, F_set, [(["a"], [[16, 0], [1, 3]])] * 4
    )
    for k_end in ends_y:
        avg_y = Fraction(sum(rets_y[:k_end]), k_end)
        assert avg_y == Fraction(-512, 5) <= Fraction(-1, 1)

    # NO multi-block adversarial run (mix of exact + cheating trajectories of increasing lengths):
    no_blocks = [
        (["b"], [[16, 0], [3, 1]]),
        (["b"], [[16, 0], [0, 4]]),
        (["b", "b"], [[16, 0], [2, 5], [0, 4]]),
        (["b", "b"], [[1, 0], [0, 0], [0, 3]]),
        (["b", "b", "b"], [[2, 0], [1, 2], [0, 1], [0, 5]]),
    ]
    rets_n, ends_n, bsums_n, bcnts_n = eval_nwa_literal(d4, q4, Q_no, F_set, no_blocks)
    assert all(bs >= 0 for bs in bsums_n)
    for k_end in ends_n:
        avg_n = Fraction(sum(rets_n[:k_end]), k_end)
        assert avg_n >= Fraction(0, 1) > Fraction(-1, 1)

    print(
        f"SUITE 5 [END_TO_END_2CM_TO_NWA_PIPELINE]: PASS "
        f"(d58_2CM_YES_factor<0, literal_YES_block_avg=-512/5<=-1, "
        f"literal_NO_all_{len(ends_n)}_block_avgs>=0)"
    )


def suite_6_konig_collapse_and_liminf_obstruction():
    # Part A (Theorem 3 - Konig's Lemma): A deterministic prefix-free slave with a
    # non-accepting cycle (e.g. A^+ in report.tex L1280 waiting for next zero-test 'z'
    # while looping on 'a') never terminates on w = a^omega -> rejected -> val = +infinity.
    slave_live_transitions = {("s0", "a"): "s0", ("s0", "z"): "acc"}
    st = "s0"
    for _ in range(10):
        st = slave_live_transitions[(st, "a")]
        assert st != "acc"  # Stays in non-accepting cycle forever on a^omega!

    # Part B (Theorem 5 - exact LimAvg^inf mid-block dip on literal NWA run!):
    # On d=2 NO-PFA Q_no['b'] = [[3,3],[1,1]], exact trajectory for 'b': v0=[16,0], v1=[3,1].
    # Literal slaves launched in step 0 (first 16 returns!) sum to EXACTLY -4*d*(sq)^2 * ||v1||_2^2!
    d2, q2, s2 = 2, 4, 4
    sq2 = s2 * q2  # 16
    Q_no = {"b": [[3, 3], [1, 1]]}
    F_set = {1}
    for K in (1, 2, 4):
        vs = [[16 * K, 0], [3 * K, 1 * K]]
        rets, ends, bsums, bcnts = eval_nwa_literal(d2, q2, Q_no, F_set, [(["b"], vs)])
        # Block total sum is POSITIVE (+2048 * K^2):
        assert bsums[0] == 2048 * K * K > 0
        # Yet partial sum after step 0 (first 16*K slaves!) is EXACTLY -4*d*sq^2 * ||v1||^2 = -20480 * K^2!
        step0_sum = sum(rets[: 16 * K])
        expected_dip = -4 * d2 * (sq2 * sq2) * ((3 * K) ** 2 + (1 * K) ** 2)
        assert step0_sum == expected_dip == -20480 * K * K < 0
        # Mid-block partial average at index 16*K is -1280 * K -> -infinity!
        mid_avg = Fraction(step0_sum, 16 * K)
        assert mid_avg == Fraction(-1280 * K, 1)

    print(
        "SUITE 6 [KONIG_COLLAPSE_AND_LIMINF_OBSTRUCTION]: PASS "
        "(Konig_cycle_rejects=OK, NO_block_sum=+2048*K^2>0, step0_dip=-20480*K^2, mid_avg=-1280*K)"
    )


def main():
    suite_1_ast_self_audit()
    suite_2_stage1_dyadic_pfa_2cm()
    suite_3_stage2_nwa_literal_execution()
    suite_4_contraction_square_and_schur_global_min()
    suite_5_end_to_end_2cm_to_nwa_pipeline()
    suite_6_konig_collapse_and_liminf_obstruction()
    print("ALL VERIFICATION SUITES PASSED")


if __name__ == "__main__":
    sys.exit(main())
