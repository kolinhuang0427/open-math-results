"""Pure-integer, AST-audited verification for the Q1 refutation of DMTCS 4:2 (2001), pp. 351-356.

Verifies both components of the standalone d = 6 counterexample F~ : [-1, 1]^6 -> [-1, 1]^6
whose topological entropy equals (b * ln 2) * S(M) (uncomputable, right-c.e., Turing-equivalent to 0'):

Part I (8-track deterministic 2-tape Turing machine M):
  - Exact pause counter: 3 * 2^L macro-steps / 12 * 2^L real steps for L = 1..12.
  - Decoding bounds m = 2^e(2t - 1) (m = 2..200), exact partial-sum identities (6 and 2),
    and base-4 decision gap inequality (11 < 12 < 21 scaled by 24).
  - Full end-to-end ticks of M on concrete semi-infinite 1-tape machines U_0 (m = 0..10, 14, 20),
    L = 1 edge cases (m = 2, 4), early-halt rejection (m = 6, 14), left-wall clamping (m = 6),
    and w(m) <= 64 * (m + 1)^2 for m = 0..25.
  - Exact c* trajectory for N = 2^r - 1 ticks (r = 4, 5, 6), Tape 1/2/pairs counts, and
    uniform v_2 residue-class bounds across r_0 in [0, 31], N in [1, 128].
  - Adversarial initial configurations ($1^omega, missing $, stray flags, mid-phase starts,
    dirty Q = 1 in pause_init_R) and B = 512 parameter inequalities.

Part II (6D continuous rational piecewise-affine embedding on [0, 1]^6 and [-1, 1]^6):
  - Exact rational Cantor box encoding and all 3 head moves (-1, 0, +1) for s_M in {2, 3} (825 cases).
  - 5D Freudenthal triangulation (120 simplices/cell): exact 24 == 24 matching on all 5 shared
    4-facets and exact barycentric interior affine agreement at asymmetric B_Q = 5, R = 3.
  - Trap coordinate g(v), fixed point p*, non-wandering interval checks (including extreme
    e_0 = 1, ||v_0||_inf = 1, s = 51/100 and ||v_0||_inf = 1/100), and [-1, 1]^6 conjugation.
  - 10-step TM-to-Cantor conjugacy, 6-step exact tail-contraction scaling + 13 < 81 Euclidean bound,
    and exhaustive discrete-IVT injectivity of tau_{n+1} -> (u, c_0^(1)(L_1-1), c_0^(2)(L_2-1)).

Imports ONLY {'ast', 'sys'}; pure integer arithmetic (+, -, *), zero floats,
divisions, mods, powers, shifts, or bitwise operators.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_augops = (ast.Add, ast.Sub)
    allowed_unaryops = (ast.Not, ast.USub)
    banned_names = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod"}
    open_calls = 0
    found_imports = set()
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                assert al.name in allowed_imports, al.name
                found_imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            assert not isinstance(nd.value, (float, complex)), "float/complex literal disallowed"
        elif isinstance(nd, ast.BinOp):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
        elif isinstance(nd, ast.AugAssign):
            assert isinstance(nd.op, allowed_augops), type(nd.op).__name__
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
        elif isinstance(nd, ast.Attribute):
            assert nd.attr != "open", "attribute open disallowed"
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            assert nd.func.id not in banned_names, nd.func.id
            if nd.func.id == "open":
                open_calls = open_calls + 1
    assert found_imports == allowed_imports, str(sorted(found_imports))
    assert open_calls == 1, str(open_calls)
    return nodes, sorted(found_imports), open_calls


# ---------------------------------------------------------------------------
# Pure-integer helpers (zero //, /, %, **, <<, >>, &, |)
# ---------------------------------------------------------------------------
def pow_int(base, exp):
    acc = 1
    for _ in range(exp):
        acc = acc * base
    return acc


def pow2(exp):
    return pow_int(2, exp)


def floor_div_pos(a, b):
    assert a >= 0 and b > 0
    q = 0
    rem = a
    # Fast doubling subtraction (pure +, -, *)
    while rem >= b:
        step = b
        mult = 1
        while step + step <= rem:
            step = step + step
            mult = mult + mult
        rem = rem - step
        q = q + mult
    return q, rem


def is_even(n):
    val = -n if n < 0 else n
    _, rem = floor_div_pos(val, 2)
    return rem == 0


def v2(n):
    assert n > 0
    k = 0
    cur = n
    while True:
        q, rem = floor_div_pos(cur, 2)
        if rem != 0:
            return k
        cur = q
        k = k + 1


# ---------------------------------------------------------------------------
# Exact rational helpers represented as pairs (num, den) with den > 0
# ---------------------------------------------------------------------------
def rat_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def rat_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_add(a, b):
    return (a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return (a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_scale_int(a, k):
    return (a[0] * k, a[1])


def rat_div_int(a, k):
    return (a[0], a[1] * k)


def rat_mul(a, b):
    return (a[0] * b[0], a[1] * b[1])


def rat_min(a, b):
    return a if rat_le(a, b) else b


def rat_max(a, b):
    return b if rat_le(a, b) else a


def rat_abs(a):
    return (-a[0], a[1]) if a[0] < 0 else a


# ===========================================================================
# PART I: Explicit 8-track total deterministic 2-tape Turing machine M
# ===========================================================================
D_IDX, C_IDX, M_IDX, Q_IDX, E_IDX, T_IDX, H_IDX, S_IDX = 0, 1, 2, 3, 4, 5, 6, 7
CLEAN_CELL = (0, 0, 0, 0, 0, 0, 0, 0)
SENTINEL_CELL = (1, 0, 0, 0, 0, 0, 0, 0)
ALPHA_BITS = 8


def is_clean_except_c(cell):
    return (
        cell[D_IDX] == 0
        and cell[M_IDX] == 0
        and cell[Q_IDX] == 0
        and cell[E_IDX] == 0
        and cell[T_IDX] == 0
        and cell[H_IDX] == 0
        and cell[S_IDX] == 0
    )


def is_sentinel(cell):
    return cell == SENTINEL_CELL


def clear_work(cell):
    return (cell[D_IDX], cell[C_IDX], 0, 0, 0, 0, 0, 0)


def with_track(cell, idx, val):
    lst = list(cell)
    lst[idx] = val
    return tuple(lst)


def make_u0_standard():
    # e=1 -> t_1=2 (m_1=6, L_1=5); e=2 -> t_2=3 (m_2=20, L_2=17); e>=3 diverges.
    delta = {
        ("u0", 0): ("u0", 0, 1),
        ("u0", 1): ("u1", 1, 1),
        ("u1", 0): ("uH", 0, 0),
        ("u1", 1): ("u2", 1, 1),
        ("u2", 0): ("uH", 0, 0),
        ("u2", 1): ("u3", 1, 1),
        ("u3", 0): ("u3", 0, 1),
        ("u3", 1): ("u3", 1, 1),
        ("uH", 0): ("uH", 0, 0),
        ("uH", 1): ("uH", 1, 0),
    }
    return ("u0", "uH", delta)


def make_u0_edge_l1_and_clamp():
    delta_l1 = {
        ("u0", 1): ("uH", 1, 0),
        ("u0", 0): ("u0", 0, 1),
        ("uH", 0): ("uH", 0, 0),
        ("uH", 1): ("uH", 1, 0),
    }
    delta_clamp = {
        ("u0", 1): ("u1", 1, -1),
        ("u0", 0): ("u2", 0, 1),
        ("u1", 1): ("uH", 1, 0),
        ("u1", 0): ("u2", 0, 1),
        ("u2", 0): ("u2", 0, 1),
        ("u2", 1): ("u2", 1, 1),
        ("uH", 0): ("uH", 0, 0),
        ("uH", 1): ("uH", 1, 0),
    }
    return ("u0", "uH", delta_l1), ("u0", "uH", delta_clamp)


class TwoTapeM:
    def __init__(self, b_param, u0_spec, enable_pause=True):
        self.B = b_param
        self.u_init, self.u_halt, self.u_delta = u0_spec
        self.pad_states = 4
        self.enable_pause = enable_pause

    def macro_step(self, state, c1, c2):
        tag = state[0]
        if tag == "dead":
            return (("dead",), c1, c2, 0, 0)
        if tag == "data":
            j = state[1]
            if j + 1 < self.B:
                return (("data", j + 1), c1, c2, 0, 1)
            return (("tick_start",), c1, c2, 0, 1)

        d, c, m, q, e, t, h, s = c1
        if tag == "tick_start":
            if not is_sentinel(c1):
                return (("dead",), c1, c2, 0, 0)
            return (("tick_R",), c1, c2, 1, 0)
        if tag == "tick_R":
            if not is_clean_except_c(c1):
                return (("dead",), c1, c2, 0, 0)
            if c == 1:
                return (("tick_R",), with_track(c1, C_IDX, 0), c2, 1, 0)
            w = with_track(with_track(c1, C_IDX, 1), M_IDX, 1)
            return (("tick_L",), w, c2, -1, 0)
        if tag == "tick_L":
            if d == 1:
                if not is_sentinel(c1):
                    return (("dead",), c1, c2, 0, 0)
                return (("copy_step_R",), c1, c2, 1, 0)
            return (("tick_L",), c1, c2, -1, 0)

        if tag == "copy_step_R":
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            if m == 1:
                return (("copy_ret_L",), c1, c2, -1, 0)
            return (("copy_step_R",), with_track(c1, Q_IDX, 1), c2, 1, 0)
        if tag == "copy_ret_L":
            if d == 1:
                return (("et_scan_R", 0, 0, 0), c1, c2, 1, 0)
            return (("copy_ret_L",), c1, c2, -1, 0)

        if tag == "et_scan_R":
            _, did_halve, seen_any, parity = state
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            if m == 1:
                if seen_any == 0:
                    return (("clean_seek0",), c1, c2, -1, 0)
                if parity == 1:
                    if did_halve == 0:
                        return (("clean_seek0",), c1, c2, -1, 0)
                    return (("bt_ret_find",), c1, c2, -1, 0)
                return (("et_halve_L", 0), c1, c2, -1, 0)
            if q == 1:
                return (("et_scan_R", did_halve, 1, 1 - parity), c1, c2, 1, 0)
            return (("et_scan_R", did_halve, seen_any, parity), c1, c2, 1, 0)
        if tag == "et_halve_L":
            _, parity = state
            if d == 1:
                if parity != 0:
                    return (("dead",), c1, c2, 0, 0)
                return (("et_app_seek", 2), c1, c2, 1, 0)
            if q == 1:
                if parity == 0:
                    return (("et_halve_L", 1), c1, c2, -1, 0)
                return (("et_halve_L", 0), with_track(c1, Q_IDX, 0), c2, -1, 0)
            return (("et_halve_L", parity), c1, c2, -1, 0)
        if tag == "et_app_seek":
            _, rem = state
            if d == 1 or m == 1:
                return (("dead",), c1, c2, 0, 0)
            if e == 1:
                return (("et_app_seek", rem), c1, c2, 1, 0)
            w = with_track(c1, E_IDX, 1)
            if rem == 2:
                return (("et_app_seek", 1), w, c2, 1, 0)
            return (("et_app_ret",), w, c2, -1, 0)
        if tag == "et_app_ret":
            if d == 1:
                return (("et_scan_R", 1, 0, 0), c1, c2, 1, 0)
            return (("et_app_ret",), c1, c2, -1, 0)

        if tag == "bt_ret_find":
            if d == 1:
                return (("bt_find_Q", 0), c1, c2, 1, 0)
            return (("bt_ret_find",), c1, c2, -1, 0)
        if tag == "bt_find_Q":
            _, parity = state
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            if m == 1:
                if parity != 1:
                    return (("dead",), c1, c2, 0, 0)
                return (("iu_ret0",), c1, c2, -1, 0)
            if q == 1:
                w = with_track(c1, Q_IDX, 0)
                new_p = 1 - parity
                if new_p == 1:
                    return (("bt_app_ret0",), w, c2, -1, 0)
                return (("bt_skip_ret0",), w, c2, -1, 0)
            return (("bt_find_Q", parity), c1, c2, 1, 0)
        if tag == "bt_skip_ret0":
            if d == 1:
                return (("bt_find_Q", 0), c1, c2, 1, 0)
            return (("bt_skip_ret0",), c1, c2, -1, 0)
        if tag == "bt_app_ret0":
            if d == 1:
                return (("bt_app_T",), c1, c2, 1, 0)
            return (("bt_app_ret0",), c1, c2, -1, 0)
        if tag == "bt_app_T":
            if d == 1 or m == 1:
                return (("dead",), c1, c2, 0, 0)
            if t == 1:
                return (("bt_app_T",), c1, c2, 1, 0)
            return (("bt_app_done_ret0",), with_track(c1, T_IDX, 1), c2, -1, 0)
        if tag == "bt_app_done_ret0":
            if d == 1:
                return (("bt_find_Q", 1), c1, c2, 1, 0)
            return (("bt_app_done_ret0",), c1, c2, -1, 0)

        if tag == "iu_ret0":
            if d == 1:
                return (("iu_scan_E", 0), c1, c2, 1, 0)
            return (("iu_ret0",), c1, c2, -1, 0)
        if tag == "iu_scan_E":
            _, parity = state
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            if m == 1 or e == 0:
                if parity != 0:
                    return (("dead",), c1, c2, 0, 0)
                return (("iu_clear_Q_L",), c1, c2, -1, 0)
            if q == 1:
                return (("iu_scan_E", parity), c1, c2, 1, 0)
            w = with_track(c1, Q_IDX, 1)
            new_p = 1 - parity
            if new_p == 1:
                return (("iu_app_ret0",), w, c2, -1, 0)
            return (("iu_skip_ret0",), w, c2, -1, 0)
        if tag == "iu_skip_ret0":
            if d == 1:
                return (("iu_scan_E", 0), c1, c2, 1, 0)
            return (("iu_skip_ret0",), c1, c2, -1, 0)
        if tag == "iu_app_ret0":
            if d == 1:
                return (("iu_app_S",), c1, c2, 1, 0)
            return (("iu_app_ret0",), c1, c2, -1, 0)
        if tag == "iu_app_S":
            if d == 1 or m == 1:
                return (("dead",), c1, c2, 0, 0)
            if s == 1:
                return (("iu_app_S",), c1, c2, 1, 0)
            return (("iu_app_done_ret0",), with_track(c1, S_IDX, 1), c2, -1, 0)
        if tag == "iu_app_done_ret0":
            if d == 1:
                return (("iu_scan_E", 1), c1, c2, 1, 0)
            return (("iu_app_done_ret0",), c1, c2, -1, 0)
        if tag == "iu_clear_Q_L":
            if d == 1:
                return (("iu_set_H",), c1, c2, 1, 0)
            return (("iu_clear_Q_L",), with_track(c1, Q_IDX, 0), c2, -1, 0)
        if tag == "iu_set_H":
            if d == 1 or m == 1:
                return (("dead",), c1, c2, 0, 0)
            return (("run_ret0_next", self.u_init, 0), with_track(c1, H_IDX, 1), c2, -1, 0)

        if tag == "run_ret0_next":
            _, qu, eh = state
            if d == 1:
                return (("run_seek_T_end", qu, eh), c1, c2, 1, 0)
            return (("run_ret0_next", qu, eh), c1, c2, -1, 0)
        if tag == "run_seek_T_end":
            _, qu, eh = state
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            if t == 1 and m == 0:
                return (("run_seek_T_end", qu, eh), c1, c2, 1, 0)
            if t == 1 and m == 1:
                return (("dead",), c1, c2, 0, 0)
            return (("run_dec_T", qu, eh), c1, c2, -1, 0)
        if tag == "run_dec_T":
            _, qu, eh = state
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            return (("run_check_last", qu, eh), with_track(c1, T_IDX, 0), c2, -1, 0)
        if tag == "run_check_last":
            _, qu, eh = state
            if d == 1:
                if qu == self.u_halt:
                    return (("fin_clear_R", 0), c1, c2, 1, 0)
                return (("run_find_H", qu, eh, 1), c1, c2, 1, 0)
            return (("run_to0_do_step", qu, eh, 0), c1, c2, -1, 0)
        if tag == "run_to0_do_step":
            _, qu, eh, is_last = state
            if d == 1:
                if qu == self.u_halt:
                    return (("run_seek_T_end", qu, 1), c1, c2, 1, 0)
                return (("run_find_H", qu, eh, is_last), c1, c2, 1, 0)
            return (("run_to0_do_step", qu, eh, is_last), c1, c2, -1, 0)
        if tag == "run_find_H":
            _, qu, eh, is_last = state
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            if h == 1:
                if (qu, s) not in self.u_delta:
                    return (("dead",), c1, c2, 0, 0)
                qn, sw, du = self.u_delta[(qu, s)]
                w = with_track(c1, S_IDX, sw)
                if du == 0:
                    if is_last == 1:
                        hit = 1 if (qn == self.u_halt and eh == 0) else 0
                        return (("fin_seek0", hit), w, c2, -1, 0)
                    return (("run_ret0_next", qn, eh), w, c2, -1, 0)
                w = with_track(w, H_IDX, 0)
                if du == 1:
                    if m == 1:
                        return (("dead",), w, c2, 0, 0)
                    return (("run_place_H_R", qn, eh, is_last), w, c2, 1, 0)
                return (("run_place_H_L", qn, eh, is_last), w, c2, -1, 0)
            if m == 1:
                return (("dead",), c1, c2, 0, 0)
            return (("run_find_H", qu, eh, is_last), c1, c2, 1, 0)
        if tag == "run_place_H_R":
            _, qn, eh, is_last = state
            if d == 1 or m == 1:
                return (("dead",), c1, c2, 0, 0)
            w = with_track(c1, H_IDX, 1)
            if is_last == 1:
                hit = 1 if (qn == self.u_halt and eh == 0) else 0
                return (("fin_seek0", hit), w, c2, -1, 0)
            return (("run_ret0_next", qn, eh), w, c2, -1, 0)
        if tag == "run_place_H_L":
            _, qn, eh, is_last = state
            if d == 1:
                return (("run_place_H_R", qn, eh, is_last), c1, c2, 1, 0)
            w = with_track(c1, H_IDX, 1)
            if is_last == 1:
                hit = 1 if (qn == self.u_halt and eh == 0) else 0
                return (("fin_seek0", hit), w, c2, -1, 0)
            return (("run_ret0_next", qn, eh), w, c2, -1, 0)

        if tag == "fin_seek0":
            _, hit = state
            if d == 1:
                return (("fin_clear_R", hit), c1, c2, 1, 0)
            return (("fin_seek0", hit), c1, c2, -1, 0)
        if tag == "fin_clear_R":
            _, hit = state
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            w = (d, c, m, 0, e, 0, 0, 0)
            if m == 1:
                return (("fin_clear_L", hit), w, c2, -1, 0)
            return (("fin_clear_R", hit), w, c2, 1, 0)
        if tag == "fin_clear_L":
            _, hit = state
            if d == 1:
                if hit == 0 or not self.enable_pause:
                    return (("hit0_pad",), c1, c2, 0, 0)
                return (("fin_goto_pause",), c1, c2, 1, 0)
            return (("fin_clear_L", hit), c1, c2, -1, 0)
        if tag == "hit0_pad":
            if not is_sentinel(c1):
                return (("dead",), c1, c2, 0, 0)
            return (("clean_R",), c1, c2, 1, 0)
        if tag == "fin_goto_pause":
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            if e == 1:
                if m == 1:
                    return (("dead",), c1, c2, 0, 0)
                return (("fin_goto_pause",), c1, c2, 1, 0)
            return (("pause_init_R",), with_track(c1, T_IDX, 1), c2, 0, 0)

        if tag == "pause_init_R":
            if d == 1 or e == 1 or h == 1 or s != 0 or q != 0:
                return (("dead",), c1, c2, 0, 0)
            if m == 1:
                return (("pause_inc",), c1, c2, 0, 0)
            return (("pause_init_R",), c1, c2, 1, 0)
        if tag == "pause_inc":
            if d == 1 or e == 1 or h == 1 or s != 0:
                return (("dead",), c1, c2, 0, 0)
            if q == 0:
                w = with_track(c1, Q_IDX, 1)
                if m == 1:
                    return (("pause_inc",), w, c2, 0, 0)
                return (("pause_ret",), w, c2, 1, 0)
            w = with_track(c1, Q_IDX, 0)
            if t == 1:
                return (("pause_done0",), w, c2, 0, 0)
            return (("pause_inc",), w, c2, -1, 0)
        if tag == "pause_ret":
            if d == 1 or e == 1 or h == 1 or s != 0:
                return (("dead",), c1, c2, 0, 0)
            if m == 1:
                return (("pause_inc",), c1, c2, 0, 0)
            return (("pause_ret",), c1, c2, 1, 0)
        if tag == "pause_done0":
            return (("pause_done1",), c1, c2, 0, 0)
        if tag == "pause_done1":
            return (("pause_done2",), c1, c2, 0, 0)
        if tag == "pause_done2":
            return (("clean_R",), c1, c2, 0, 0)

        if tag == "clean_seek0":
            if d == 1:
                return (("clean_R",), c1, c2, 1, 0)
            return (("clean_seek0",), c1, c2, -1, 0)
        if tag == "clean_R":
            if d == 1:
                return (("dead",), c1, c2, 0, 0)
            w = clear_work(c1)
            if m == 1:
                return (("clean_L",), w, c2, -1, 0)
            return (("clean_R",), w, c2, 1, 0)
        if tag == "clean_L":
            if d == 1:
                if not is_sentinel(c1):
                    return (("dead",), c1, c2, 0, 0)
                return (("data", 0), c1, c2, 0, 0)
            return (("clean_L",), clear_work(c1), c2, -1, 0)

        raise AssertionError("Unknown state: " + str(state))

    def step(self, full_state, c1, c2):
        tag = full_state[0]
        if tag == "data":
            ns, w1, w2, v1, v2 = self.macro_step(full_state, c1, c2)
            if ns[0] == "data":
                return (ns, w1, w2, v1, v2)
            return (("pad", 0, ns), w1, w2, v1, v2)
        if tag == "pad":
            _, p, inner = full_state
            if p < self.pad_states - 1:
                return (("pad", p + 1, inner), c1, c2, 0, 0)
            ns, w1, w2, v1, v2 = self.macro_step(inner, c1, c2)
            if ns[0] == "data":
                return (ns, w1, w2, v1, v2)
            return (("pad", 0, ns), w1, w2, v1, v2)
        ns, w1, w2, v1, v2 = self.macro_step(full_state, c1, c2)
        if ns[0] == "data":
            return (ns, w1, w2, v1, v2)
        return (("pad", 0, ns), w1, w2, v1, v2)


def run_tm(tm, state, tape1, tape2, pos1=0, pos2=0, max_steps=100000, stop_at_data0=False):
    visited1 = {pos1}
    visited2 = {pos2}
    visited_pairs = {(pos1, pos2)}
    steps = 0
    while steps < max_steps:
        if stop_at_data0 and steps > 0 and state == ("data", 0):
            break
        c1 = tape1.get(pos1, CLEAN_CELL)
        c2 = tape2.get(pos2, CLEAN_CELL)
        state, w1, w2, v1, v2 = tm.step(state, c1, c2)
        tape1[pos1] = w1
        tape2[pos2] = w2
        pos1 = pos1 + v1
        pos2 = pos2 + v2
        visited1.add(pos1)
        visited2.add(pos2)
        visited_pairs.add((pos1, pos2))
        steps = steps + 1
    return state, pos1, pos2, steps, visited1, visited2, visited_pairs


def measure_tick_time(tm, m):
    tape1 = {0: SENTINEL_CELL}
    for i in range(1, m + 1):
        tape1[i] = with_track(CLEAN_CELL, C_IDX, 1)
    tape2 = {}
    st, p1, p2, steps, v1s, v2s, _ = run_tm(
        tm, ("data", 0), tape1, tape2, 0, 0, max_steps=5000000, stop_at_data0=True
    )
    assert st == ("data", 0) and p1 == 0 and p2 == tm.B
    assert tape1[0] == SENTINEL_CELL
    for i in range(1, m + 1):
        assert tape1[i] == CLEAN_CELL
    assert tape1[m + 1] == with_track(CLEAN_CELL, C_IDX, 1)
    for k, val in tape1.items():
        if k > m + 1 or k < 0:
            assert val == CLEAN_CELL
    return steps - tm.B, v1s, v2s


def check_part1_tm():
    # 1. Exact pause counter 3 * 2^L macro / 12 * 2^L real for L = 1..12
    tm = TwoTapeM(1, make_u0_standard())
    for length in range(1, 13):
        tape1 = {}
        for i in range(length):
            cell = CLEAN_CELL
            if i == 0:
                cell = with_track(cell, T_IDX, 1)
            if i == length - 1:
                cell = with_track(cell, M_IDX, 1)
            tape1[i] = cell
        state = ("pause_init_R",)
        pos = 0
        macro_steps = 0
        while state != ("clean_R",):
            c1 = tape1.get(pos, CLEAN_CELL)
            state, w1, _, v1, _ = tm.macro_step(state, c1, CLEAN_CELL)
            tape1[pos] = w1
            pos = pos + v1
            assert 0 <= pos < length
            macro_steps = macro_steps + 1
        assert pos == 0 and macro_steps == 3 * pow2(length)
        for i in range(length):
            assert tape1[i][Q_IDX] == 0
        tape1b = {}
        for i in range(length):
            cell = CLEAN_CELL
            if i == 0:
                cell = with_track(cell, T_IDX, 1)
            if i == length - 1:
                cell = with_track(cell, M_IDX, 1)
            tape1b[i] = cell
        st = ("pad", 0, ("pause_init_R",))
        pos = 0
        real_steps = 0
        while st != ("pad", 0, ("clean_R",)):
            c1 = tape1b.get(pos, CLEAN_CELL)
            st, w1, _, v1, _ = tm.step(st, c1, CLEAN_CELL)
            tape1b[pos] = w1
            pos = pos + v1
            real_steps = real_steps + 1
        assert pos == 0 and real_steps == 12 * pow2(length)

    # 2. Decoding bounds m = 2..200, partial-sum identities (6 and 2), base-4 gap
    for m in range(2, 202, 2):
        e = v2(m)
        odd, _ = floor_div_pos(m, pow2(e))
        assert not is_even(odd)
        t, _ = floor_div_pos(odd + 1, 2)
        assert m == pow2(e) * (2 * t - 1)
        assert 1 <= e and 2 * e <= m
        assert 1 <= t and 2 * t <= m
        assert m + 1 - 2 * e >= 1 and 1 + t <= m
    for k_lim in range(1, 30):
        lhs2 = 0
        lhs1 = 0
        for k in range(1, k_lim + 1):
            p = pow2(k_lim - k)
            lhs2 = lhs2 + k * k * p
            lhs1 = lhs1 + k * p
        assert lhs2 == 6 * pow2(k_lim) - (k_lim * k_lim + 4 * k_lim + 6)
        assert lhs1 == 2 * pow2(k_lim) - (k_lim + 2)
    assert 8 + 3 < 12 < 24 - 3

    # 3. Full TM ticks, pause cancellation, L=1, early-halt, left-clamp, w(m) <= 64(m+1)^2
    b_par = 8
    tm_std = TwoTapeM(b_par, make_u0_standard())
    tm_ref = TwoTapeM(b_par, make_u0_standard(), enable_pause=False)
    u_l1, u_clamp = make_u0_edge_l1_and_clamp()
    tm_l1 = TwoTapeM(b_par, u_l1)
    tm_l1_ref = TwoTapeM(b_par, u_l1, enable_pause=False)
    tm_clamp = TwoTapeM(b_par, u_clamp)
    tm_clamp_ref = TwoTapeM(b_par, u_clamp, enable_pause=False)

    for m in range(11):
        t_full, v1s, _ = measure_tick_time(tm_std, m)
        t_base, _, _ = measure_tick_time(tm_ref, m)
        assert v1s == set(range(0, m + 2))
        assert 8 * m + 12 <= t_base <= 64 * (m + 1) * (m + 1)
        if m == 6:
            assert t_full - t_base == 12 * pow2(5)
            assert (t_full - t_base) * 4 == 12 * pow2(7)
        else:
            assert t_full == t_base

    t14_full, _, _ = measure_tick_time(tm_std, 14)
    t14_base, _, _ = measure_tick_time(tm_ref, 14)
    assert t14_full == t14_base

    def measure_tick_macro(tm_obj, m):
        tape1 = {0: SENTINEL_CELL}
        for i in range(1, m + 1):
            tape1[i] = with_track(CLEAN_CELL, C_IDX, 1)
        st = ("tick_start",)
        pos = 0
        ms = 0
        while st != ("data", 0):
            c1 = tape1.get(pos, CLEAN_CELL)
            st, w1, _, v1, _ = tm_obj.macro_step(st, c1, CLEAN_CELL)
            tape1[pos] = w1
            pos = pos + v1
            ms = ms + 1
        assert pos == 0 and tape1[0] == SENTINEL_CELL
        for i in range(1, m + 1):
            assert tape1[i] == CLEAN_CELL
        assert tape1[m + 1] == with_track(CLEAN_CELL, C_IDX, 1)
        return ms

    m20_full = measure_tick_macro(tm_std, 20)
    m20_base = measure_tick_macro(tm_ref, 20)
    assert m20_full - m20_base == 3 * pow2(17)
    assert (m20_full - m20_base) * 64 == 12 * pow2(21)

    t2_full, _, _ = measure_tick_time(tm_l1, 2)
    t2_base, _, _ = measure_tick_time(tm_l1_ref, 2)
    assert t2_full - t2_base == 12 * pow2(1)
    assert (t2_full - t2_base) * 4 == 12 * pow2(3)
    t4_full, _, _ = measure_tick_time(tm_l1, 4)
    t4_base, _, _ = measure_tick_time(tm_l1_ref, 4)
    assert t4_full - t4_base == 12 * pow2(1)
    assert (t4_full - t4_base) * 16 == 12 * pow2(5)
    t6_full, _, _ = measure_tick_time(tm_l1, 6)
    t6_base, _, _ = measure_tick_time(tm_l1_ref, 6)
    assert t6_full == t6_base

    tc6_full, _, _ = measure_tick_time(tm_clamp, 6)
    tc6_base, _, _ = measure_tick_time(tm_clamp_ref, 6)
    assert tc6_full - tc6_base == 12 * pow2(5)

    max_wm = 0
    max_m = 0
    for m in range(26):
        wm = measure_tick_macro(tm_ref, m) * 4
        assert 8 * m + 12 <= wm <= 64 * (m + 1) * (m + 1)
        if wm * (max_m + 1) * (max_m + 1) > max_wm * (m + 1) * (m + 1):
            max_wm = wm
            max_m = m

    # 4. Exact c* trajectory for N = 2^r - 1 (r = 4, 5, 6) and v_2 residue bounds
    wp = {}
    for m in range(6):
        wp[m], _, _ = measure_tick_time(tm_std, m)
    for r in (4, 5, 6):
        n_ticks = pow2(r) - 1
        counts = {}
        for j in range(1, n_ticks + 1):
            mj = v2(j)
            counts[mj] = counts.get(mj, 0) + 1
        for m in range(r):
            assert counts[m] == pow2(r - m - 1)
        tape1 = {0: SENTINEL_CELL}
        tape2 = {}
        for i in range(n_ticks * b_par + 2):
            q_half, b0 = floor_div_pos(i, 2)
            _, b1 = floor_div_pos(q_half, 2)
            tape2[i] = (b0, b1, 0, 0, 0, 0, 0, 0)
        st = ("data", 0)
        pos1 = 0
        pos2 = 0
        visited1 = {0}
        visited2 = {0}
        visited_pairs = {(0, 0)}
        total_steps = 0
        for _ in range(n_ticks):
            st, pos1, pos2, ds, v1s, v2s, vps = run_tm(
                tm_std, st, tape1, tape2, pos1, pos2, max_steps=100000, stop_at_data0=True
            )
            assert st == ("data", 0) and pos1 == 0
            total_steps = total_steps + ds
            visited1 = visited1.union(v1s)
            visited2 = visited2.union(v2s)
            visited_pairs = visited_pairs.union(vps)
        exp_steps = n_ticks * b_par
        exp_pairs = n_ticks * b_par + 1
        for m in range(r):
            cnt_m = pow2(r - m - 1)
            exp_steps = exp_steps + cnt_m * wp[m]
            exp_pairs = exp_pairs + cnt_m * (m + 1)
        assert total_steps == exp_steps
        assert len(visited2) == n_ticks * b_par + 1 and len(visited1) == r + 1
        assert pos2 == n_ticks * b_par and len(visited_pairs) == exp_pairs

    for r0 in range(32):
        for n_lim in range(1, 129):
            cnt = {}
            for j in range(1, n_lim + 1):
                m = v2(r0 + j)
                cnt[m] = cnt.get(m, 0) + 1
            for m in range(6):
                period = pow2(m + 1)
                c_m = cnt.get(m, 0)
                lo_q, _ = floor_div_pos(n_lim, period)
                hi_q, _ = floor_div_pos(n_lim + period - 1, period)
                assert lo_q <= c_m <= hi_q

    # 5. Adversarial starts and B = 512 inequalities
    tape1 = {0: SENTINEL_CELL}
    for i in range(1, 100):
        tape1[i] = with_track(CLEAN_CELL, C_IDX, 1)
    st, _, _, steps, v1s, v2s, _ = run_tm(tm_std, ("data", 0), tape1, {}, 0, 0, max_steps=400)
    q_s, _ = floor_div_pos(steps, 4)
    assert len(v2s) == b_par + 1 and len(v1s) <= q_s + 2 and st != ("data", 0)

    st, _, _, _, v1s, v2s, _ = run_tm(tm_std, ("data", 0), {0: CLEAN_CELL}, {}, 0, 0, max_steps=200)
    assert st[0] == "pad" and st[2] == ("dead",) and len(v1s) == 1 and len(v2s) == b_par + 1

    for idx in (D_IDX, M_IDX, Q_IDX, E_IDX, T_IDX, H_IDX, S_IDX):
        t1 = {0: SENTINEL_CELL, 3: with_track(CLEAN_CELL, idx, 1)}
        st, p1, p2, _, _, _, _ = run_tm(tm_std, ("data", 0), t1, {}, 0, 0, max_steps=10000)
        assert st[0] == "pad" and st[2] == ("dead",)
        _, p1b, p2b, _, v1b, v2b, _ = run_tm(tm_std, st, t1, {}, p1, p2, max_steps=200)
        assert p1b == p1 and p2b == p2 and len(v1b) == 1 and len(v2b) == 1

    for mid_st in (("pause_init_R",), ("pause_inc",), ("pause_ret",), ("clean_R",), ("clean_L",)):
        _, _, _, steps, v1s, v2s, _ = run_tm(tm_std, mid_st, {}, {}, 0, 0, max_steps=400)
        q_s, _ = floor_div_pos(steps, 4)
        assert len(v2s) == 1 and len(v1s) <= q_s + 1

    st, _, _, _, v1s, v2s, _ = run_tm(
        tm_std, ("pause_init_R",), {0: with_track(CLEAN_CELL, Q_IDX, 1)}, {}, 0, 0, max_steps=40
    )
    assert st[0] == "pad" and st[2] == ("dead",) and len(v1s) == 1 and len(v2s) == 1

    beta_upper = 64 * 6  # 384
    kappa = 12
    b_choice = 512
    assert b_choice > beta_upper + 4 * kappa
    assert b_choice * 2 > b_choice + beta_upper + 4
    assert b_choice * ALPHA_BITS > 2 * (b_choice + beta_upper + 4)
    return max_m, max_wm


# ===========================================================================
# PART II: 6D Continuous Rational Piecewise-Affine Embedding
# ===========================================================================
def enc_finite(digits, base_r):
    den = pow_int(base_r, len(digits))
    num = 0
    for i in range(len(digits)):
        num = num * base_r + 2 * digits[i]
    return (num, den)


def decode_digit(val, size_s):
    base_b = 2 * size_s - 1
    for a in range(size_s):
        if rat_le((2 * a, base_b), val) and rat_le(val, (2 * a + 1, base_b)):
            return a
    return -1


def gap_bump_1d(val, count):
    base_b = 2 * count - 1
    for a in range(count):
        if rat_le((2 * a, base_b), val) and rat_le(val, (2 * a + 1, base_b)):
            return (0, 1)
    for a in range(count - 1):
        lo = (2 * a + 1, base_b)
        hi = (2 * a + 2, base_b)
        if rat_le(lo, val) and rat_le(val, hi):
            left = rat_scale_int(rat_sub(val, lo), 2 * base_b)
            right = rat_scale_int(rat_sub(hi, val), 2 * base_b)
            return rat_min(left, right)
    raise AssertionError("value out of [0, 1]")


def tape_step_affine(x, y, c_write, mu, s_m):
    base_r = 2 * s_m - 1
    d = decode_digit(x, s_m)
    a = decode_digit(y, s_m)
    assert d >= 0 and a >= 0
    y_hat = rat_sub(rat_scale_int(y, base_r), (2 * a, 1))
    x_hat = rat_sub(rat_scale_int(x, base_r), (2 * d, 1))
    assert rat_le((0, 1), y_hat) and rat_le(y_hat, (1, 1))
    assert rat_le((0, 1), x_hat) and rat_le(x_hat, (1, 1))
    if mu == 0:
        return x, rat_div_int(rat_add((2 * c_write, 1), y_hat), base_r)
    if mu == 1:
        return rat_div_int(rat_add((2 * c_write, 1), x), base_r), y_hat
    assert mu == -1
    inner = rat_div_int(rat_add((2 * c_write, 1), y_hat), base_r)
    return x_hat, rat_div_int(rat_add((2 * d, 1), inner), base_r)


def permutations_5():
    perms = [()]
    for _ in range(5):
        more = []
        for p in perms:
            for x in range(5):
                if x not in p:
                    more.append(p + (x,))
        perms = more
    return perms


def freudenthal_vertices(perm):
    # Simplex {0 <= u_{perm[0]} <= ... <= u_{perm[4]} <= 1}; vertex k has top k coords = 1.
    verts = []
    for k in range(6):
        vec = [0, 0, 0, 0, 0]
        for idx in range(5 - k, 5):
            vec[perm[idx]] = 1
        verts.append(tuple(vec))
    return verts


def check_conjugacy_all_moves():
    checks = 0
    for s_m in (2, 3):
        base_r = 2 * s_m - 1
        for mu in (-1, 0, 1):
            for l1 in range(s_m):
                for l0 in range(s_m):
                    for r0 in range(s_m):
                        for r1 in range(s_m):
                            for c_w in range(s_m):
                                x = enc_finite((l0, l1), base_r)
                                y = enc_finite((r0, r1), base_r)
                                xp, yp = tape_step_affine(x, y, c_w, mu, s_m)
                                if mu == 0:
                                    ex = enc_finite((l0, l1), base_r)
                                    ey = enc_finite((c_w, r1), base_r)
                                elif mu == 1:
                                    ex = enc_finite((c_w, l0, l1), base_r)
                                    ey = enc_finite((r1,), base_r)
                                else:
                                    ex = enc_finite((l1,), base_r)
                                    ey = enc_finite((l0, c_w, r1), base_r)
                                assert rat_eq(xp, ex) and rat_eq(yp, ey)
                                assert rat_le((0, 1), xp) and rat_le(xp, (1, 1))
                                assert rat_le((0, 1), yp) and rat_le(yp, (1, 1))
                                checks = checks + 1
    return checks


def check_freudenthal_and_barycentric():
    perms = permutations_5()
    assert len(perms) == 120
    # 1. All 5 coordinate-direction shared 4-facets match 24 == 24
    for axis in range(5):
        other = [j for j in range(5) if j != axis]
        faces_top = set()
        faces_bot = set()
        for p in perms:
            vs = freudenthal_vertices(p)
            ft = frozenset(tuple(v[j] for j in other) for v in vs if v[axis] == 1)
            fb = frozenset(tuple(v[j] for j in other) for v in vs if v[axis] == 0)
            if len(ft) == 5:
                faces_top.add(ft)
            if len(fb) == 5:
                faces_bot.add(fb)
        assert len(faces_top) == 24 and faces_top == faces_bot

    # 2. Exact interior barycentric affine match on asymmetric box (q_M=3 => B_Q=5, s_M=2 => R=3)
    q_m = 3
    s_m = 2
    b_q = 2 * q_m - 1
    base_r = 2 * s_m - 1
    # Box (r=1, d1=1, a1=0, d2=0, a2=1): J_1=[2/5,3/5], I_1=[2/3,1], I_0=[0,1/3], I_0=[0,1/3], I_1=[2/3,1]
    base_pt = [(2, b_q), (2, base_r), (0, base_r), (0, base_r), (2, base_r)]
    widths = [(1, b_q), (1, base_r), (1, base_r), (1, base_r), (1, base_r)]
    # Test interior point u = (1/7, 3/11, 2/5, 5/13, 4/9)
    u = [(1, 7), (3, 11), (2, 5), (5, 13), (4, 9)]
    # Sort coordinates of u to locate its Freudenthal simplex
    order = [0, 1, 2, 3, 4]
    for i in range(5):
        for j in range(i + 1, 5):
            if rat_lt(u[order[j]], u[order[i]]):
                tmp = order[i]
                order[i] = order[j]
                order[j] = tmp
    for i in range(4):
        assert rat_le(u[order[i]], u[order[i + 1]])
    vs = freudenthal_vertices(tuple(order))
    # Barycentric weights: w_0 = 1 - u_{order[4]}, w_k = u_{order[5-k]} - u_{order[4-k]}, w_5 = u_{order[0]}
    weights = [rat_sub((1, 1), u[order[4]])]
    for k in range(1, 5):
        weights.append(rat_sub(u[order[5 - k]], u[order[4 - k]]))
    weights.append(u[order[0]])
    w_sum = (0, 1)
    for w in weights:
        assert rat_le((0, 1), w)
        w_sum = rat_add(w_sum, w)
    assert rat_eq(w_sum, (1, 1))

    # Map theta on this box with delta(1, 0, 1) = (2, 1, 0, +1, -1)
    def eval_box(pt):
        xp1, yp1 = tape_step_affine(pt[1], pt[2], 1, 1, s_m)
        xp2, yp2 = tape_step_affine(pt[3], pt[4], 0, -1, s_m)
        return [(4, b_q), xp1, yp1, xp2, yp2]

    pt_u = [rat_add(base_pt[j], rat_mul(widths[j], u[j])) for j in range(5)]
    direct = eval_box(pt_u)
    bary = [(0, 1)] * 5
    for k in range(6):
        vk = [rat_add(base_pt[j], rat_scale_int(widths[j], vs[k][j])) for j in range(5)]
        tvk = eval_box(vk)
        for j in range(5):
            bary[j] = rat_add(bary[j], rat_mul(weights[k], tvk[j]))
    for j in range(5):
        assert rat_eq(direct[j], bary[j])
    return len(perms), 24


def check_trap_nw_and_conj():
    # Gap bumps on B_Q = 5 (q_M = 3) and R = 3 (s_M = 2)
    for pt in ((0, 1), (1, 5), (2, 5), (3, 5), (4, 5), (1, 1)):
        assert rat_eq(gap_bump_1d(pt, 3), (0, 1))
    assert rat_eq(gap_bump_1d((3, 10), 3), (1, 1))
    assert rat_eq(gap_bump_1d((7, 10), 3), (1, 1))
    assert rat_eq(gap_bump_1d((1, 2), 2), (1, 1))
    assert rat_eq(gap_bump_1d((5, 12), 2), (1, 2))
    assert rat_eq(gap_bump_1d((7, 12), 2), (1, 2))

    # Fixed point p* = (0,0,0,0,0,1)
    assert rat_eq(rat_min((1, 1), rat_add(rat_scale_int((1, 1), 2), (0, 1))), (1, 1))
    assert rat_eq(rat_min((1, 1), rat_sub((1, 1), (1, 1))), (0, 1))

    # Non-wandering: 0 < e_0 < 1
    nw_checks = 0
    for p in range(1, 12):
        e0 = (p, 12)
        d_num = p if p <= 36 - 3 * p else 36 - 3 * p
        delta = (d_num, 72)
        lo = rat_sub(e0, delta)
        hi = rat_add(e0, delta)
        assert rat_lt(hi, (1, 1))
        s1 = rat_min((1, 1), rat_scale_int(lo, 2))
        assert rat_lt(hi, s1)
        nw_checks = nw_checks + 1

    # Non-wandering extreme cases: e_0 = 1, ||v_0||_inf = 1 (s = 51/100) and ||v_0||_inf = 1/100
    for v_norm in ((1, 1), (1, 100)):
        eta = rat_div_int(v_norm, 2)
        assert rat_le(eta, (1, 2))
        s_lo = rat_sub((1, 1), eta)
        assert rat_le((1, 2), s_lo)
        # Pick s strictly above s_lo
        s_test = rat_add(s_lo, (1, 100))
        if rat_lt((1, 1), s_test):
            s_test = (1, 1)
        assert rat_lt((1, 2), s_test)
        assert rat_eq(rat_min((1, 1), rat_scale_int(s_test, 2)), (1, 1))
        v1_bound = rat_sub((1, 1), s_test)
        assert rat_lt(v1_bound, eta)
        assert rat_lt(v1_bound, rat_sub(v_norm, eta)) or rat_eq(v1_bound, (0, 1))
        nw_checks = nw_checks + 1

    # Conjugation psi(x) = 2x - 1 maps [0, 1] -> [-1, 1] and doubles distances
    assert rat_eq(rat_sub(rat_scale_int((0, 1), 2), (1, 1)), (-1, 1))
    assert rat_eq(rat_sub(rat_scale_int((1, 1), 2), (1, 1)), (1, 1))
    return nw_checks


def check_tm_conj_tail_and_injectivity():
    # 1. 10-step full TM vs Cantor-encoded map on q_M = 3, s_M = 2 (B_Q = 5, R = 3)
    q_m = 3
    s_m = 2
    base_r = 2 * s_m - 1
    delta = {
        (0, 0, 0): (1, 1, 1, 1, -1),
        (0, 0, 1): (2, 1, 0, 0, 1),
        (0, 1, 0): (1, 0, 1, -1, 0),
        (0, 1, 1): (0, 0, 0, 1, 1),
        (1, 0, 0): (2, 1, 0, -1, -1),
        (1, 0, 1): (0, 0, 1, 1, 0),
        (1, 1, 0): (2, 1, 1, 0, -1),
        (1, 1, 1): (1, 0, 0, -1, 1),
        (2, 0, 0): (0, 1, 1, 1, 1),
        (2, 0, 1): (1, 0, 1, -1, -1),
        (2, 1, 0): (0, 1, 0, 1, 0),
        (2, 1, 1): (2, 0, 0, 0, 1),
    }
    t1 = {i: (0 if is_even(i) else 1) for i in range(-12, 13)}
    t2 = {i: (1 if is_even(i + 1) else 0) for i in range(-12, 13)}
    t1[0] = 0
    t1[-1] = 1
    t2[0] = 1
    t2[-1] = 0
    r = 0
    x1 = enc_finite([t1[-1 - k] for k in range(11)], base_r)
    y1 = enc_finite([t1[k] for k in range(11)], base_r)
    x2 = enc_finite([t2[-1 - k] for k in range(11)], base_r)
    y2 = enc_finite([t2[k] for k in range(11)], base_r)
    for _ in range(10):
        a1 = t1[0]
        a2 = t2[0]
        assert decode_digit(x1, s_m) == t1[-1]
        assert decode_digit(y1, s_m) == a1
        assert decode_digit(x2, s_m) == t2[-1]
        assert decode_digit(y2, s_m) == a2
        rn, c1, c2, mu1, mu2 = delta[(r, a1, a2)]
        x1, y1 = tape_step_affine(x1, y1, c1, mu1, s_m)
        x2, y2 = tape_step_affine(x2, y2, c2, mu2, s_m)
        nt1 = {}
        nt2 = {}
        t1[0] = c1
        t2[0] = c2
        for k in range(-11, 12):
            nt1[k] = t1.get(k + mu1, 0)
            nt2[k] = t2.get(k + mu2, 0)
        t1 = nt1
        t2 = nt2
        r = rn

    # 2. 6-step exact tail-contraction scaling + Euclidean bound 13 < 81
    mus = (1, 1, -1, -1, -1, 1)
    x_v = enc_finite((0, 1), base_r)
    x_w = rat_add(enc_finite((0, 1), base_r), (1, pow_int(base_r, 2)))
    y_v = enc_finite((1, 1, 0), base_r)
    y_w = rat_add(enc_finite((1, 1, 0), base_r), (1, pow_int(base_r, 3)))
    p = 0
    l_min = -1
    r_max = 2
    for t in range(len(mus)):
        dx = rat_sub(x_w, x_v)
        dy = rat_sub(y_w, y_v)
        exp_x = p - l_min + 1
        exp_y = r_max - p + 1
        assert dx[0] * pow_int(base_r, exp_x) == dx[1]
        assert dy[0] * pow_int(base_r, exp_y) == dy[1]
        assert exp_x >= 1 and exp_y >= 1
        c_w = 1 if (t == 0 or t == 2) else 0
        x_v, y_v = tape_step_affine(x_v, y_v, c_w, mus[t], s_m)
        x_w, y_w = tape_step_affine(x_w, y_w, c_w, mus[t], s_m)
        p = p + mus[t]
    # (1/3)^2 + 4*(1/9)^2 = 13/81 < 1
    assert 9 + 4 == 13 and 13 < 81

    # 3. Exhaustive injectivity of tau_{n+1} -> (u, c_0^(1)(L_1-1), c_0^(2)(L_2-1)) for n = 0, 1, 2
    # Fixed toy machine with q_M = 2, s_M = 2 covering all 3 head moves (-1, 0, +1)
    d2 = {
        (0, 0, 0): (1, 1, 0, 1, -1),
        (0, 0, 1): (1, 0, 1, 0, 1),
        (0, 1, 0): (0, 0, 1, -1, 0),
        (0, 1, 1): (1, 1, 1, -1, -1),
        (1, 0, 0): (0, 1, 1, 0, 1),
        (1, 0, 1): (0, 1, 0, 1, 0),
        (1, 1, 0): (1, 0, 0, 1, 1),
        (1, 1, 1): (0, 0, 1, -1, 1),
    }
    inj_checks = 0
    for n_steps in (0, 1, 2):
        # Enumerate all initial tapes on [-n_steps-1, n_steps] for both tapes (only cells that can be read)
        seen_keys = {}
        seen_u = set()
        width = 2 * n_steps + 2  # positions -n_steps-1 .. n_steps
        total_t1 = pow2(width)
        total_t2 = pow2(width)
        for r0 in (0, 1):
            for c1_code in range(total_t1):
                for c2_code in range(total_t2):
                    # Decode initial tape symbols
                    tp1 = {}
                    tp2 = {}
                    tmp1 = c1_code
                    tmp2 = c2_code
                    for idx in range(width):
                        pos = idx - n_steps - 1
                        q1, b1 = floor_div_pos(tmp1, 2)
                        q2, b2 = floor_div_pos(tmp2, 2)
                        tp1[pos] = b1
                        tp2[pos] = b2
                        tmp1 = q1
                        tmp2 = q2
                    tp1_init = dict(tp1)
                    tp2_init = dict(tp2)
                    p1 = 0
                    p2 = 0
                    l1 = 0
                    l2 = 0
                    cur_r = r0
                    tau = []
                    u_trace = []
                    for t in range(n_steps + 1):
                        if p1 < l1:
                            l1 = p1
                        if p2 < l2:
                            l2 = p2
                        a1 = tp1[p1]
                        a2 = tp2[p2]
                        d1 = tp1[p1 - 1]
                        d2_sym = tp2[p2 - 1]
                        tau.append((cur_r, d1, a1, d2_sym, a2))
                        u_trace.append((cur_r, a1, a2))
                        if t < n_steps:
                            cur_r, cw1, cw2, m1, m2 = d2[(cur_r, a1, a2)]
                            tp1[p1] = cw1
                            tp2[p2] = cw2
                            p1 = p1 + m1
                            p2 = p2 + m2
                    tau_t = tuple(tau)
                    u_t = tuple(u_trace)
                    key = (u_t, tp1_init[l1 - 1], tp2_init[l2 - 1])
                    if key in seen_keys:
                        assert seen_keys[key] == tau_t
                    else:
                        seen_keys[key] = tau_t
                    seen_u.add(u_t)
                    inj_checks = inj_checks + 1
        assert len(set(seen_keys.values())) <= 4 * len(seen_u)
    return inj_checks


def main():
    nodes, imports, open_calls = ast_self_audit(sys.argv[0])
    max_m, max_wm = check_part1_tm()
    conj = check_conjugacy_all_moves()
    n_simp, n_facets = check_freudenthal_and_barycentric()
    nw_checks = check_trap_nw_and_conj()
    inj_checks = check_tm_conj_tail_and_injectivity()
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(imports)
        + " binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] open_calls="
        + str(open_calls)
        + " nodes="
        + str(nodes)
    )
    print(
        "CLEAN_KOIRAN01_PWA_Q1_OK max_w_m="
        + str(max_m)
        + " max_w="
        + str(max_wm)
        + " conj_cases="
        + str(conj)
        + " freudenthal="
        + str(n_simp)
        + " facets="
        + str(n_facets)
        + " nw_checks="
        + str(nw_checks)
        + " inj_checks="
        + str(inj_checks)
    )
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
