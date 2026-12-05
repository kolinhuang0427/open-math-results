#!/usr/bin/env python3
"""
Zero-float, zero-truediv exact verification script for the NP-completeness proof of
Matrix Elimination (ME) — Brandt, Fischer, and Holzer (arXiv:1001.0529v2, STACS 2010 / ECCC TR08-077).

Verifies every step of the three-stage polynomial-time reduction
  Rectilinear Planar Monotone (2,3)-SAT  -->  2-Page Laminar Prefix-Sum  -->  Zero-Slack ME (m = n + 1):

  1. Exhaustive truth-table & non-positive-drift verification of all atomic spine gadgets:
       - Bar(x):       7 steps, w = (+2, -1, +1, -4, -1, +1, +2)   [all 2^7 = 128 states]
       - Bar_rev(x):   7 steps, w = (-2, -1, +1, +4, -1, +1, -2)   [all 2^7 = 128 states]
       - G_C:          5 steps, w = (-1, +1, -2, +1, -1)           [all 2^5 = 32 states]
       - G_C_right:    5 steps, w = (-1, +1, -1, +2, -1)           [all 2^5 = 32 states]
  2. Exact Stage 1 verification (Rectilinear Planar Monotone (2,3)-SAT -> 2-Page Laminar Prefix-Sum):
       - Laminarity (zero crossings on BOTH top and bottom pages) on all test formulas;
       - Exhaustive 8/8 truth-table match for Pos 3-clause (0,1,2) and Neg 3-clause (0,1,2);
       - Exhaustive 32/32 truth-table match for 5-variable Nested-Both-Bays 6-clause formula;
       - Exact UNSAT verification on 3-var pigeonhole & 4-var mixed (2,3)-clause UNSAT planar monotone formulas.
  3. Exact Stage 2 + Stage 3 (All-+1 Endpoint Lock) verification against exhaustive ME solver (ALL endpoints):
       - Adversarial Endpoint-Lock test: unlocked 4x4 matrix solvable at A'=1 != A=2, unsolvable at A=2;
         after all-+1 Endpoint Lock (9x9 sign matrix, 10x9 integer matrix X), exhaustive DFS proves UNSOLVABLE!
       - Small YES & NO 2-Page Laminar instances compiled to integer matrices X in N^{(n+1) x n}:
         YES verified directly against Brandt-Fischer-Holzer Definition 4;
         NO proved UNSOLVABLE across ALL n+1 endpoints by exact bitmask DFS!
  4. Full End-to-End Compilation (Planar Monotone 3-SAT -> Integer Matrix X in N^{(n+1) x n}):
       - Compiles Pos(0,1,2) (554x553), Neg(0,1,2) (698x697), and 5-var Nested-Both-Bays (1874x1873)
         to explicit non-negative integer matrices X in N^{(n+1) x n}, constructs full length-n elimination
         sequences (c, r), and verifies every single step directly against Definition 4!
"""

from __future__ import annotations

import ast
import heapq
from itertools import product
from pathlib import Path
import z3


# =============================================================================
# 1. Exact Verifier Against Brandt-Fischer-Holzer (2010) Definition 4
# =============================================================================

def verify_me_definition4(X: list[list[int]], seq: list[tuple[int, int]]) -> None:
    """
    Directly verifies an elimination sequence (c, r) against Definition 4 of
    Brandt-Fischer-Holzer (arXiv:1001.0529v2, lines 236-246):
      - X in N^{m x n} (every entry is a non-negative integer);
      - len(seq) == min(m - 1, n);
      - all column indices c_i in [0..n-1] are distinct;
      - r_i == 0 (increasing on [L, R]) => X[L..R][c_i] is non-decreasing with X[L][c_i] < X[R][c_i], then L += 1;
      - r_i == 1 (decreasing on [L, R]) => X[L..R][c_i] is non-increasing with X[L][c_i] > X[R][c_i], then R -= 1.
    """
    m = len(X)
    n = len(X[0])
    assert m >= 2 and n >= 1
    for row in X:
        assert len(row) == n
        for val in row:
            assert isinstance(val, int) and val >= 0
    assert len(seq) == min(m - 1, n)
    L, R = 0, m - 1
    used: set[int] = set()
    for step_idx, (c, r_dir) in enumerate(seq):
        assert 0 <= c < n and c not in used, f"Step {step_idx}: invalid/duplicate column {c}"
        used.add(c)
        assert r_dir in (0, 1)
        if r_dir == 0:
            for row_i in range(L, R):
                assert X[row_i][c] <= X[row_i + 1][c], f"Step {step_idx}: col {c} not monotone inc"
            assert X[L][c] < X[R][c], f"Step {step_idx}: col {c} not strictly inc"
            L += 1
        else:
            for row_i in range(L, R):
                assert X[row_i][c] >= X[row_i + 1][c], f"Step {step_idx}: col {c} not monotone dec"
            assert X[L][c] > X[R][c], f"Step {step_idx}: col {c} not strictly dec"
            R -= 1


def sign_matrix_to_int_matrix(S: list[list[int]]) -> list[list[int]]:
    """Convert M x n sign matrix S in {-1, 0, +1} to X in N^{(M+1) x n}."""
    M = len(S)
    n = len(S[0])
    cols = []
    for c in range(n):
        arr = [0] * (M + 1)
        for r in range(M):
            v = S[r][c]
            assert v in (-1, 0, 1)
            arr[r + 1] = arr[r] + v
        mn = min(arr)
        cols.append([x - mn for x in arr])
    return [[cols[c][r] for c in range(n)] for r in range(M + 1)]


def solve_me_exact_all_endpoints(S: list[list[int]]) -> tuple[list[tuple[int, int]] | None, int]:
    """Exact bitmask DFS deciding ME across ALL possible endpoints for an M x M sign matrix S."""
    M = len(S)
    n = len(S[0])
    assert M == n
    act_p = [[0] * M for _ in range(M)]
    act_n = [[0] * M for _ in range(M)]
    act_any = [[0] * M for _ in range(M)]
    nc_mask = [[0] * M for _ in range(M)]
    for L in range(M):
        for R in range(L, M):
            mp = mn = ma = nc = 0
            for c in range(n):
                hp = hn = False
                for r in range(L, R + 1):
                    v = S[r][c]
                    if v == 1:
                        hp = True
                    elif v == -1:
                        hn = True
                if hp or hn:
                    nc |= 1 << c
                if hp and not hn:
                    mp |= 1 << c
                    ma |= 1 << c
                elif hn and not hp:
                    mn |= 1 << c
                    ma |= 1 << c
            act_p[L][R] = mp
            act_n[L][R] = mn
            act_any[L][R] = ma
            nc_mask[L][R] = nc

    seen: set[tuple[int, int, int]] = set()

    def dfs(L: int, R: int, used: int, steps: int) -> list[tuple[int, int]] | None:
        if steps == M:
            return []
        st = (L, R, used & act_any[L][R])
        if st in seen:
            return None
        seen.add(st)
        if (nc_mask[L][R] & ~used).bit_count() < M - steps:
            return None
        av = act_p[L][R] & ~used
        while av:
            lb = av & -av
            av ^= lb
            res = dfs(L + 1, R, used | lb, steps + 1)
            if res is not None:
                return [(lb.bit_length() - 1, 0)] + res
        av = act_n[L][R] & ~used
        while av:
            lb = av & -av
            av ^= lb
            res = dfs(L, R - 1, used | lb, steps + 1)
            if res is not None:
                return [(lb.bit_length() - 1, 1)] + res
        return None

    return dfs(0, M - 1, 0, 0), len(seen)


# =============================================================================
# 2. Stage 1: Rectilinear Planar Monotone (2,3)-SAT -> 2-Page Laminar Prefix-Sum
# =============================================================================

def is_laminar(arcs: list[tuple[int, int]]) -> bool:
    uniq = sorted(set(arcs))
    for i in range(len(uniq)):
        a, b = uniq[i]
        assert a < b
        for j in range(i + 1, len(uniq)):
            c, d = uniq[j]
            if (a < c < b < d) or (c < a < d < b):
                return False
    return True


class TwoPageInstance:
    def __init__(self) -> None:
        self.w: list[int] = []
        self.top: dict[tuple[int, int], int] = {}
        self.bot: dict[tuple[int, int], int] = {}

    @property
    def N(self) -> int:
        return len(self.w)

    def add_steps(self, ws: list[int]) -> int:
        s = len(self.w)
        self.w.extend(ws)
        return s

    def add_top(self, a: int, b: int, ub: int) -> None:
        assert a < b
        self.top[(a, b)] = min(self.top[(a, b)], ub) if (a, b) in self.top else ub

    def add_bot(self, u: int, v: int, lb: int) -> None:
        assert u < v
        self.bot[(u, v)] = max(self.bot[(u, v)], lb) if (u, v) in self.bot else lb

    def add_bar(self) -> dict[str, int]:
        """7-step Bar(x): w=(+2,-1,+1,-4,-1,+1,+2), drift<=0; ports: rb1=+2x, rt1=+x, rt2=-1-x, rb2=-2x."""
        s = self.add_steps([2, -1, 1, -4, -1, 1, 2])
        self.add_top(s, s + 2, 1)
        self.add_top(s + 2, s + 5, -1)
        self.add_top(s + 5, s + 7, 2)
        self.add_bot(s + 1, s + 3, 0)
        self.add_bot(s + 4, s + 6, 0)
        self.add_bot(s + 1, s + 6, -4)
        self.add_bot(s + 6, s + 7, 0)
        return {"s": s, "rb1": s + 1, "rt1": s + 2, "rt2": s + 5, "rb2": s + 6, "e": s + 7}

    def add_bar_rev(self) -> dict[str, int]:
        """7-step Bar_rev(x): w=(-2,-1,+1,+4,-1,+1,-2), drift<=0; ports: rb1=-2x, rt1=-1-x, rt2=+x, rb2=+2x."""
        s = self.add_steps([-2, -1, 1, 4, -1, 1, -2])
        self.add_top(s, s + 2, -1)
        self.add_top(s + 2, s + 5, 3)
        self.add_top(s + 5, s + 7, 0)
        self.add_bot(s + 1, s + 3, 0)
        self.add_bot(s + 4, s + 6, 0)
        self.add_bot(s + 1, s + 6, 0)
        self.add_bot(s + 6, s + 7, -2)
        return {"s": s, "rb1": s + 1, "rt1": s + 2, "rt2": s + 5, "rb2": s + 6, "e": s + 7}

    def link_top_eq(self, b_left: dict[str, int], b_right: dict[str, int]) -> None:
        self.add_top(b_left["rt2"], b_right["rt1"], 0)
        self.add_top(b_left["rt1"], b_right["rt2"], 0)

    def link_bot_eq(self, b_left: dict[str, int], b_right: dict[str, int]) -> None:
        self.add_bot(b_left["rb2"], b_right["rb1"], 0)
        self.add_bot(b_left["rb1"], b_right["rb2"], 0)

    def add_gc(self) -> dict[str, int]:
        """5-step G_C: w=(-1,+1,-2,+1,-1), drift<=0; ports v=s+1, m=s+3."""
        s = self.add_steps([-1, 1, -2, 1, -1])
        self.add_top(s, s + 5, 0)
        self.add_bot(s + 1, s + 2, 1)
        return {"s": s, "v": s + 1, "m": s + 3, "e": s + 5}

    def add_gc_right(self) -> dict[str, int]:
        """5-step G_C_right: w=(-1,+1,-1,+2,-1), ZERO bottom arcs, drift<=0; ports m=s+2, v=s+4."""
        s = self.add_steps([-1, 1, -1, 2, -1])
        self.add_top(s, s + 5, 0)
        self.add_top(s + 2, s + 3, -1)
        return {"s": s, "m": s + 2, "v": s + 4, "e": s + 5}


def compile_planar_monotone_sat(
    num_vars: int,
    pos_3clauses: list[tuple[int, int, int]],
    neg_3clauses: list[tuple[int, int, int]],
    pos_2clauses: list[tuple[int, int]] | None = None,
    neg_2clauses: list[tuple[int, int]] | None = None,
) -> tuple[TwoPageInstance, list[dict[str, int]]]:
    """Compile Rectilinear Planar Monotone (2,3)-SAT to 2-Page Laminar Prefix-Sum."""
    pos_2clauses = pos_2clauses or []
    neg_2clauses = neg_2clauses or []
    pos_by_mid = {j: (i, j, k) for (i, j, k) in pos_3clauses}
    neg_by_mid = {j: (i, j, k) for (i, j, k) in neg_3clauses}
    assert len(pos_by_mid) == len(pos_3clauses)
    assert len(neg_by_mid) == len(neg_3clauses)

    inst = TwoPageInstance()
    v_ports: list[dict[str, int]] = [{} for _ in range(num_vars)]
    pending_neg = []
    pending_pos = []

    for r in range(num_vars):
        if r not in neg_by_mid:
            b_neg = inst.add_bar()
            M_top = inst.add_bar_rev()
            inst.link_bot_eq(b_neg, M_top)
            v_ports[r]["rt_R"] = b_neg["rt1"]
            v_ports[r]["rt_L"] = b_neg["rt2"]
        else:
            i_n, _, k_n = neg_by_mid[r]
            b_negL = inst.add_bar()
            bj = inst.add_bar()
            bi = inst.add_bar()
            gc = inst.add_gc()
            bk = inst.add_bar_rev()
            inst.add_bot(bi["rb2"], gc["v"], 0)
            inst.add_bot(bj["rb2"], gc["m"], 0)
            inst.add_bot(gc["m"], bk["rb2"], 0)
            inst.add_top(b_negL["rt2"], bj["rt1"], 2)
            pending_neg.append((i_n, r, k_n, bi, bk))

            M1 = inst.add_bar_rev()
            inst.link_bot_eq(b_negL, M1)
            b_negR = inst.add_bar()
            inst.link_top_eq(M1, b_negR)
            M_top = inst.add_bar_rev()
            inst.link_bot_eq(b_negR, M_top)
            v_ports[r]["rt_R"] = b_negL["rt1"]
            v_ports[r]["rt_L"] = b_negR["rt2"]

        if r not in pos_by_mid:
            b_pos = inst.add_bar()
            inst.link_top_eq(M_top, b_pos)
            v_ports[r]["rb1"] = b_pos["rb1"]
            v_ports[r]["rb2"] = b_pos["rb2"]
        else:
            i_p, _, k_p = pos_by_mid[r]
            b_posL = inst.add_bar()
            inst.link_top_eq(M_top, b_posL)
            M_p1 = inst.add_bar_rev()
            inst.link_bot_eq(b_posL, M_p1)
            gcr = inst.add_gc_right()
            b_posR = inst.add_bar()
            inst.link_top_eq(M_p1, b_posR)
            inst.add_bot(gcr["v"], b_posR["rb1"], 0)
            pending_pos.append((i_p, r, k_p, gcr["m"]))
            v_ports[r]["rb1"] = b_posL["rb1"]
            v_ports[r]["rb2"] = b_posR["rb2"]

    for i_p, _, k_p, m_pt in pending_pos:
        inst.add_bot(v_ports[i_p]["rb2"], m_pt, 0)
        inst.add_bot(m_pt, v_ports[k_p]["rb1"], 0)
    for i_n, _, k_n, bi, bk in pending_neg:
        inst.add_top(v_ports[i_n]["rt_L"], bi["rt1"], 2)
        inst.add_top(bk["rt1"], v_ports[k_n]["rt_R"], 2)
    for i2, k2 in pos_2clauses:
        assert i2 < k2
        inst.add_bot(v_ports[i2]["rb2"], v_ports[k2]["rb1"], 2)
    for i2, k2 in neg_2clauses:
        assert i2 < k2
        inst.add_top(v_ports[i2]["rt_L"], v_ports[k2]["rt_R"], 2)

    inst.add_bot(0, inst.N, 0)
    return inst, v_ports


def make_2page_z3_solver(inst: TwoPageInstance) -> tuple[z3.Solver, list[z3.ExprRef], list[z3.ArithRef]]:
    """Build exact integer-linear Z3 solver with Boolean variables z_t in {0, 1}."""
    s = z3.Solver()
    zb = [z3.Bool(f"z_{t}") for t in range(inst.N)]
    P: list[z3.ArithRef] = [z3.IntVal(0)]
    for t in range(inst.N):
        P.append(P[-1] + z3.If(zb[t], inst.w[t], 0))
    for (a, b), ub in inst.top.items():
        s.add(P[b] - P[a] <= ub)
    for (u, v), lb in inst.bot.items():
        s.add(P[v] - P[u] >= lb)
    return s, zb, P


def solve_2page_z3(inst: TwoPageInstance, pins: dict[int, int] | None = None) -> tuple[bool, list[int] | None]:
    s, zb, P = make_2page_z3_solver(inst)
    if pins:
        for idx, val in pins.items():
            s.add(P[idx] == val)
    if s.check() == z3.sat:
        m = s.model()
        return True, [1 if z3.is_true(m.evaluate(zt, model_completion=True)) else 0 for zt in zb]
    return False, None


# =============================================================================
# 3. Stage 2 + Stage 3 (All-+1 Endpoint Lock): 2-Page Laminar -> Zero-Slack ME
# =============================================================================

def laminar_counts(N: int, W: list[int], cap_dict: dict[tuple[int, int], int]) -> tuple[bool, dict[tuple[int, int], int], int]:
    assert is_laminar(list(cap_dict.keys()))
    assert (0, N) in cap_dict
    for ub in cap_dict.values():
        if ub < 0:
            return False, {}, -1
    nodes = sorted(cap_dict.keys(), key=lambda iv: (iv[1] - iv[0], iv[0]))
    eff_cap: dict[tuple[int, int], int] = {}
    k_cnt: dict[tuple[int, int], int] = {}
    for idx, (a, b) in enumerate(nodes):
        strict_subs = [nodes[j] for j in range(idx) if a <= nodes[j][0] and nodes[j][1] <= b]
        children = [
            s1 for s1 in strict_subs
            if not any(s2 != s1 and s2[0] <= s1[0] and s1[1] <= s2[1] for s2 in strict_subs)
        ]
        child_sum = sum(eff_cap[ch] for ch in children)
        covered: set[int] = set()
        for ca, cb in children:
            for t in range(ca, cb):
                covered.add(t)
        S_I = child_sum + sum(W[t] for t in range(a, b) if t not in covered)
        ub = cap_dict[(a, b)]
        if ub < S_I:
            k_cnt[(a, b)] = S_I - ub
            eff_cap[(a, b)] = ub
        else:
            k_cnt[(a, b)] = 0
            eff_cap[(a, b)] = S_I
    return True, k_cnt, eff_cap[(0, N)]


def apply_all_plus_endpoint_lock(S: list[list[int]], A: int) -> list[list[int]]:
    """
    Exact Stage 3 Endpoint Lock (All-+1 lock rows):
    Given M x M sign matrix S with 1 <= A <= M - 1, insert L_lock = M + 1 rows between A-1 and A,
    and L_lock identical lock columns q_r having -1 at row A-1, +1 at ALL rows A..A+M, -1 at row A+M+1.
    Guarantees S_locked is ME-solvable (at ANY endpoint) iff S is ME-solvable at exact endpoint (A, M - A).
    """
    M = len(S)
    assert len(S[0]) == M and 1 <= A <= M - 1
    L_lock = M + 1
    M_tot = M + L_lock
    cols = [[S[r][c] for r in range(M)] for c in range(M)]
    cols_locked = [col[:A] + [0] * L_lock + col[A:] for col in cols]
    for _ in range(L_lock):
        q = [0] * M_tot
        q[A - 1] = -1
        for r in range(A, A + L_lock):
            q[r] = 1
        q[A + L_lock] = -1
        cols_locked.append(q)
    return [[cols_locked[c][r] for c in range(M_tot)] for r in range(M_tot)]


def compile_2page_to_me(inst: TwoPageInstance, apply_lock: bool = True) -> tuple[list[list[int]] | None, dict]:
    N = inst.N
    w = inst.w
    W = [abs(wt) for wt in w]
    A = sum(W)
    M = 2 * A
    neg_pref = [0] * (N + 1)
    w_pref = [0] * (N + 1)
    for t in range(N):
        neg_pref[t + 1] = neg_pref[t] + (-w[t] if w[t] < 0 else 0)
        w_pref[t + 1] = w_pref[t] + W[t]
    T_star = neg_pref[N]

    top_shifted = {(a, b): ub + (neg_pref[b] - neg_pref[a]) for (a, b), ub in inst.top.items()}
    top_shifted[(0, N)] = min(top_shifted.get((0, N), T_star), T_star)
    bot_shifted = {
        (u, v): (w_pref[v] - w_pref[u]) - (lb + (neg_pref[v] - neg_pref[u]))
        for (u, v), lb in inst.bot.items()
    }
    bot_shifted[(0, N)] = min(bot_shifted.get((0, N), A - T_star), A - T_star)

    ok_p, k_plus, eff_p = laminar_counts(N, W, top_shifted)
    ok_m, k_minus, eff_m = laminar_counts(N, W, bot_shifted)
    if (not ok_p) or (not ok_m) or eff_p < T_star or eff_m < A - T_star:
        return None, {}
    assert eff_p == T_star and eff_m == A - T_star

    cols: list[list[int]] = []
    col_roles: list[tuple] = []
    for t in range(N):
        xa, xb = w_pref[t], w_pref[t + 1]
        for copy in range(W[t]):
            col = [0] * M
            if xa > 0:
                col[xa - 1] = -1
            col[xb - 1] = 1
            if xa > 0:
                col[M - xa] = 1
            col[M - xb] = -1
            cols.append(col)
            col_roles.append(("SW", t, copy))
    for (a, b), cnt in sorted(k_plus.items()):
        xa, xb = w_pref[a], w_pref[b]
        for copy in range(cnt):
            col = [0] * M
            if xa > 0:
                col[xa - 1] = -1
            col[xb - 1] = 1
            cols.append(col)
            col_roles.append(("C1", a, b, copy))
    for (u, v), cnt in sorted(k_minus.items()):
        ya, yb = w_pref[u], w_pref[v]
        for copy in range(cnt):
            col = [0] * M
            if ya > 0:
                col[M - ya] = 1
            col[M - yb] = -1
            cols.append(col)
            col_roles.append(("C2", u, v, copy))
    assert len(cols) == M
    S = [[cols[c][r] for c in range(M)] for r in range(M)]
    if apply_lock:
        S = apply_all_plus_endpoint_lock(S, A)
        for r in range(M + 1):
            col_roles.append(("LOCK", r))
    return S, {"A": A, "M": M, "W": W, "w": w, "w_pref": w_pref, "col_roles": col_roles, "locked": apply_lock}


def build_elimination_sequence(meta: dict, z_sol: list[int]) -> list[tuple[int, int]]:
    A = meta["A"]
    W, w, w_pref = meta["W"], meta["w"], meta["w_pref"]
    col_roles = meta["col_roles"]
    N = len(W)
    z_prime = [z_sol[t] if w[t] > 0 else (1 - z_sol[t]) for t in range(N)]

    step_dirs: list[int] = []
    for t in range(N):
        if z_prime[t] == 1:
            step_dirs.extend([1] * W[t] + [0] * W[t])
        else:
            step_dirs.extend([0] * W[t] + [1] * W[t])

    south_iv = []
    east_iv = []
    for c, role in enumerate(col_roles):
        if role[0] == "SW":
            t = role[1]
            if z_prime[t] == 1:
                south_iv.append((w_pref[t], w_pref[t + 1] - 1, c))
            else:
                east_iv.append((w_pref[t], w_pref[t + 1] - 1, c))
        elif role[0] == "C1":
            _, a, b, _ = role
            south_iv.append((w_pref[a], w_pref[b] - 1, c))
        elif role[0] == "C2":
            _, u, v, _ = role
            east_iv.append((w_pref[u], w_pref[v] - 1, c))

    def edf_match(K: int, ivs: list[tuple[int, int, int]]) -> list[int]:
        ivs.sort()
        pq: list[tuple[int, int]] = []
        ptr = 0
        out: list[int] = []
        for pos in range(K):
            while ptr < len(ivs) and ivs[ptr][0] <= pos:
                heapq.heappush(pq, (ivs[ptr][1], ivs[ptr][2]))
                ptr += 1
            assert pq and pq[0][0] >= pos
            _, cid = heapq.heappop(pq)
            out.append(cid)
        return out

    s_cols = edf_match(A, south_iv)
    e_cols = edf_match(A, east_iv)
    si = ei = 0
    seq: list[tuple[int, int]] = []
    for sd in step_dirs:
        if sd == 0:
            seq.append((s_cols[si], 0))
            si += 1
        else:
            seq.append((e_cols[ei], 1))
            ei += 1
    if meta["locked"]:
        for c, role in enumerate(col_roles):
            if role[0] == "LOCK":
                seq.append((c, 0))
    return seq


# =============================================================================
# 4. Verification Suite
# =============================================================================

def verify_atomic_gadgets() -> None:
    # Bar(x)
    inst = TwoPageInstance()
    b = inst.add_bar()
    assert is_laminar(list(inst.top.keys())) and is_laminar(list(inst.bot.keys()))
    val = []
    for z in product((0, 1), repeat=7):
        P = [0] * 8
        for t in range(7):
            P[t + 1] = P[t] + inst.w[t] * z[t]
        if all(P[bb] - P[aa] <= ub for (aa, bb), ub in inst.top.items()) and all(
            P[vv] - P[uu] >= lb for (uu, vv), lb in inst.bot.items()
        ):
            val.append(P)
    assert max(P[7] for P in val) == 0
    ports = sorted({(P[b["rb1"]], P[b["rt1"]], P[b["rt2"]], P[b["rb2"]]) for P in val if P[7] == 0})
    assert ports == [(0, 0, -1, 0), (2, 1, -2, -2)]

    # Bar_rev(x)
    inst2 = TwoPageInstance()
    br = inst2.add_bar_rev()
    assert is_laminar(list(inst2.top.keys())) and is_laminar(list(inst2.bot.keys()))
    val2 = []
    for z in product((0, 1), repeat=7):
        P = [0] * 8
        for t in range(7):
            P[t + 1] = P[t] + inst2.w[t] * z[t]
        if all(P[bb] - P[aa] <= ub for (aa, bb), ub in inst2.top.items()) and all(
            P[vv] - P[uu] >= lb for (uu, vv), lb in inst2.bot.items()
        ):
            val2.append(P)
    assert max(P[7] for P in val2) == 0
    ports2 = sorted({(P[br["rb1"]], P[br["rt1"]], P[br["rt2"]], P[br["rb2"]]) for P in val2 if P[7] == 0})
    assert ports2 == [(-2, -2, 1, 2), (0, -1, 0, 0)]

    # G_C and G_C_right
    inst3 = TwoPageInstance()
    gc = inst3.add_gc()
    val3 = []
    for z in product((0, 1), repeat=5):
        P = [0] * 6
        for t in range(5):
            P[t + 1] = P[t] + inst3.w[t] * z[t]
        if all(P[bb] - P[aa] <= ub for (aa, bb), ub in inst3.top.items()) and all(
            P[vv] - P[uu] >= lb for (uu, vv), lb in inst3.bot.items()
        ):
            val3.append(P)
    assert max(P[5] for P in val3) == 0
    for xi, xj, xk in product((0, 1), repeat=3):
        sat = any(P[5] == 0 and P[gc["v"]] >= -2 * xj and -2 * xi <= P[gc["m"]] <= 2 * xk for P in val3)
        assert sat == bool(xi or xj or xk)

    inst4 = TwoPageInstance()
    gcr = inst4.add_gc_right()
    val4 = []
    for z in product((0, 1), repeat=5):
        P = [0] * 6
        for t in range(5):
            P[t + 1] = P[t] + inst4.w[t] * z[t]
        if all(P[bb] - P[aa] <= ub for (aa, bb), ub in inst4.top.items()):
            val4.append(P)
    assert max(P[5] for P in val4) == 0
    for xi, xj, xk in product((0, 1), repeat=3):
        sat = any(P[5] == 0 and -2 * xi <= P[gcr["m"]] <= 2 * xk and P[gcr["v"]] <= 2 * xj for P in val4)
        assert sat == bool(xi or xj or xk)
    print("[PASS] 1. All 4 atomic gadgets (Bar, Bar_rev, G_C, G_C_right): exhaustive drift<=0 & exact truth tables.")


def verify_stage1() -> None:
    # 8/8 truth tables for Pos(0,1,2) and Neg(0,1,2)
    for label, p3, n3 in [("Pos(0,1,2)", [(0, 1, 2)], []), ("Neg(0,1,2)", [], [(0, 1, 2)])]:
        inst, vp = compile_planar_monotone_sat(3, p3, n3)
        assert is_laminar(list(inst.top.keys())) and is_laminar(list(inst.bot.keys()))
        s, _, P = make_2page_z3_solver(inst)
        for x0, x1, x2 in product((0, 1), repeat=3):
            s.push()
            s.add(P[vp[0]["rt_R"]] == x0, P[vp[1]["rt_R"]] == x1, P[vp[2]["rt_R"]] == x2)
            sat = (s.check() == z3.sat)
            s.pop()
            want = bool(x0 or x1 or x2) if p3 else bool((not x0) or (not x1) or (not x2))
            assert sat == want, f"Mismatch on {label} at {(x0, x1, x2)}"

    # 32/32 truth table for 5-var nested-both-bays 6-clause formula
    p3_5 = [(0, 1, 2), (2, 3, 4), (0, 2, 4)]
    n3_5 = [(0, 1, 2), (2, 3, 4), (0, 2, 4)]
    inst5, vp5 = compile_planar_monotone_sat(5, p3_5, n3_5)
    assert is_laminar(list(inst5.top.keys())) and is_laminar(list(inst5.bot.keys()))
    s5, _, P5 = make_2page_z3_solver(inst5)
    for xs in product((0, 1), repeat=5):
        want = all(xs[i] or xs[j] or xs[k] for i, j, k in p3_5) and all(
            (not xs[i]) or (not xs[j]) or (not xs[k]) for i, j, k in n3_5
        )
        s5.push()
        for i in range(5):
            s5.add(P5[vp5[i]["rt_R"]] == xs[i])
        sat = (s5.check() == z3.sat)
        s5.pop()
        assert sat == want, f"Mismatch on 5-var at {xs}"

    # UNSAT Rectilinear Planar Monotone (2,3)-SAT instances
    # (a) 3-var pigeonhole: pos 2-clauses (0,1),(1,2),(0,2) and neg 2-clauses (0,1),(1,2),(0,2)
    inst_u1, _ = compile_planar_monotone_sat(3, [], [], [(0, 1), (1, 2), (0, 2)], [(0, 1), (1, 2), (0, 2)])
    assert is_laminar(list(inst_u1.top.keys())) and is_laminar(list(inst_u1.bot.keys()))
    sat_u1, _ = solve_2page_z3(inst_u1)
    assert sat_u1 is False

    # (b) 4-var rectilinear planar mixed (2,3)-SAT UNSAT:
    #     pos 3-clause (0,2,3) with left bay containing (0,1),(1,2),(0,2);
    #     neg 3-clause (0,2,3) with left bay containing (0,1),(1,2),(0,2)!
    p3_u2, p2_u2 = [(0, 2, 3)], [(0, 1), (1, 2), (0, 2)]
    n3_u2, n2_u2 = [(0, 2, 3)], [(0, 1), (1, 2), (0, 2)]
    bf_u2 = any(
        all(xs[i] or xs[j] or xs[k] for i, j, k in p3_u2)
        and all(xs[i] or xs[j] for i, j in p2_u2)
        and all((not xs[i]) or (not xs[j]) or (not xs[k]) for i, j, k in n3_u2)
        and all((not xs[i]) or (not xs[j]) for i, j in n2_u2)
        for xs in product((0, 1), repeat=4)
    )
    assert bf_u2 is False
    inst_u2, _ = compile_planar_monotone_sat(4, p3_u2, n3_u2, p2_u2, n2_u2)
    assert is_laminar(list(inst_u2.top.keys())) and is_laminar(list(inst_u2.bot.keys()))
    sat_u2, _ = solve_2page_z3(inst_u2)
    assert sat_u2 is False
    print("[PASS] 2. Stage 1 verified: laminar=(True,True), 8/8 Pos, 8/8 Neg, 32/32 Nested-Both-Bays, 2 UNSAT formulas.", flush=True)


def verify_stage2_and_stage3_lock() -> None:
    # (a) Adversarial Endpoint Lock test:
    # Build a 4x4 unlocked sign matrix S that IS solvable at A'=1 (1 TOP, 3 BOT) and UNSOLVABLE at A=2 (2 TOP, 2 BOT)!
    # Columns: 1 pure '+' col (row 0), 3 pure '-' cols (rows 1, 2, 3).
    S_adv = [
        [1, 0, 0, 0],
        [0, -1, 0, 0],
        [0, 0, -1, 0],
        [0, 0, 0, -1],
    ]
    sol_un, _ = solve_me_exact_all_endpoints(S_adv)
    assert sol_un is not None  # Solvable at wrong endpoint A' = 1!
    S_adv_locked = apply_all_plus_endpoint_lock(S_adv, A=2)  # Lock to A = 2 (unsolvable!)
    sol_lk, _ = solve_me_exact_all_endpoints(S_adv_locked)
    assert sol_lk is None  # All-+1 lock strictly blocks A' = 1!
    S_adv_locked_ok = apply_all_plus_endpoint_lock(S_adv, A=1)  # Lock to valid A = 1!
    sol_lk_ok, _ = solve_me_exact_all_endpoints(S_adv_locked_ok)
    assert sol_lk_ok is not None
    verify_me_definition4(sign_matrix_to_int_matrix(S_adv_locked_ok), sol_lk_ok)

    # (b) Small YES & NO 2-Page Laminar instances compiled to locked integer matrices X in N^{(n+1) x n}:
    inst_y = TwoPageInstance()
    inst_y.add_steps([2, -1, 1, -2])
    inst_y.add_top(0, 2, 1)
    inst_y.add_top(2, 4, 0)
    inst_y.add_bot(1, 4, -2)
    inst_y.add_bot(1, 3, 0)
    inst_y.add_bot(0, 4, 0)
    sat_y, z_y = solve_2page_z3(inst_y)
    assert sat_y and z_y is not None
    Sy, metay = compile_2page_to_me(inst_y, apply_lock=True)
    assert Sy is not None
    verify_me_definition4(sign_matrix_to_int_matrix(Sy), build_elimination_sequence(metay, z_y))

    # NO instance 1 (Bridge A conflict: 25x25 locked)
    inst_n1 = TwoPageInstance()
    inst_n1.add_steps([2, -1, 1, -2])
    inst_n1.add_top(0, 2, 0)
    inst_n1.add_top(2, 4, 0)
    inst_n1.add_bot(0, 1, 1)
    inst_n1.add_bot(1, 3, 0)
    inst_n1.add_bot(1, 4, -2)
    inst_n1.add_bot(0, 4, 0)
    assert solve_2page_z3(inst_n1)[0] is False
    Sn1, _ = compile_2page_to_me(inst_n1, apply_lock=True)
    assert Sn1 is not None
    sol_n1, _ = solve_me_exact_all_endpoints(Sn1)
    assert sol_n1 is None

    # NO instance 2 (Inv parity conflict: 17x17 locked)
    inst_n2 = TwoPageInstance()
    inst_n2.add_steps([1, -2, 1])
    inst_n2.add_top(0, 3, 0)
    inst_n2.add_bot(0, 1, 1)
    inst_n2.add_bot(0, 2, 0)
    inst_n2.add_bot(0, 3, 0)
    assert solve_2page_z3(inst_n2)[0] is False
    Sn2, _ = compile_2page_to_me(inst_n2, apply_lock=True)
    assert Sn2 is not None
    sol_n2, _ = solve_me_exact_all_endpoints(Sn2)
    assert sol_n2 is None
    print("[PASS] 3. Stage 2 + Stage 3 (All-+1 Lock) verified on adversarial lock, YES (26x25), and exact-DFS NO (25x25, 17x17).")


def verify_end_to_end_matrices() -> None:
    for label, nv, p3, n3 in [
        ("Pos(0,1,2)", 3, [(0, 1, 2)], []),
        ("Neg(0,1,2)", 3, [], [(0, 1, 2)]),
        ("5-var Nested-Both-Bays", 5, [(0, 1, 2), (2, 3, 4), (0, 2, 4)], [(0, 1, 2), (2, 3, 4), (0, 2, 4)]),
    ]:
        inst, _ = compile_planar_monotone_sat(nv, p3, n3)
        sat, zsol = solve_2page_z3(inst)
        assert sat and zsol is not None
        S, meta = compile_2page_to_me(inst, apply_lock=True)
        assert S is not None
        X = sign_matrix_to_int_matrix(S)
        seq = build_elimination_sequence(meta, zsol)
        verify_me_definition4(X, seq)
        print(f"  [E2E PASS] {label:24s}: X in N^({len(X)}x{len(X[0])}), len-{len(seq)} sequence verified vs Def 4.")
    print("[PASS] 4. Full End-to-End Planar Monotone 3-SAT -> Integer Matrix X verified directly against Definition 4.")


def verify_ast_zero_floats() -> None:
    src = Path(__file__).read_text()
    tree = ast.parse(src)
    floats = [
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    float_calls = [
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float"
    ]
    truedivs = [
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
    ]
    assert not floats and not float_calls and not truedivs, f"Found floats={floats}, calls={float_calls}, div={truedivs}"
    print("[PASS] 5. AST exactness audit: floats=[], float_calls=[], truedivs=[].")


def main() -> None:
    verify_atomic_gadgets()
    verify_stage1()
    verify_stage2_and_stage3_lock()
    verify_end_to_end_matrices()
    verify_ast_zero_floats()


if __name__ == "__main__":
    main()
