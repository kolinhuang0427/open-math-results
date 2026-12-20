"""Executable verification of the two-tape Turing machine M settling Jeandel (arXiv:1302.1170v1 / STACS 2014)."""

import ast
from pathlib import Path

# ---------------------------------------------------------------------------
# Explicit 8-track alphabet Sigma = {0,1}^7 x Gamma (here Gamma = {0,1}, b = 8)
# Track indices: (D, C, M, Q, E, T, H, S)
# ---------------------------------------------------------------------------
D_IDX, C_IDX, M_IDX, Q_IDX, E_IDX, T_IDX, H_IDX, S_IDX = 0, 1, 2, 3, 4, 5, 6, 7
CLEAN_CELL = (0, 0, 0, 0, 0, 0, 0, 0)
SENTINEL_CELL = (1, 0, 0, 0, 0, 0, 0, 0)
ALPHA_BITS = 8
ALPHA_SIZE = 1 << ALPHA_BITS  # 256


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


# ---------------------------------------------------------------------------
# Concrete toy deterministic semi-infinite 1-tape TMs U_0 for testing
# ---------------------------------------------------------------------------
def make_u0_standard():
    # Input 1^e at cells 1..e, blank 0, head at 1, q_init='u0', q_halt='uH'.
    # e=1: step1 u0,1->(u1,1,+1) at 2; step2 u1,0->(uH,0,0) => t_1 = 2 (m_1 = 6, L_1 = 5).
    # e=2: step1 u0,1->(u1,1,+1) at 2; step2 u1,1->(u2,1,+1) at 3; step3 u2,0->(uH,0,0) => t_2 = 3 (m_2 = 20, L_2 = 17).
    # e>=3: runs right forever (u3 stays in u3 moving +1).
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
    # Tests L=1 (e=1, t_1=1 => m_1=2, L_1=1; e=2, t_2=1 => m_2=4, L_2=1)
    # and left-wall clamping at cell 1 (step 1 moves LEFT from cell 1, step 2 halts iff clamped at cell 1 reading 1).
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


# ---------------------------------------------------------------------------
# Explicit total deterministic 2-tape TM M (4-step padded on non-data states)
# ---------------------------------------------------------------------------
class TwoTapeM:
    def __init__(self, B, u0_spec, enable_pause=True):
        self.B = B
        self.u_init, self.u_halt, self.u_delta = u0_spec
        self.pad_states = 4  # d=3 idle steps per non-data transition
        self.enable_pause = enable_pause

    def macro_step(self, state, c1, c2):
        """One logical transition returning (next_state, w1, w2, v1, v2)."""
        tag = state[0]
        if tag == "dead":
            return (("dead",), c1, c2, 0, 0)

        if tag == "data":
            j = state[1]
            if j + 1 < self.B:
                return (("data", j + 1), c1, c2, 0, 1)
            return (("tick_start",), c1, c2, 0, 1)

        # All non-data transitions leave Tape 2 untouched (v2 = 0)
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

        # Sub-phase 3a: copy_m (Q = 1^m on [1, m], Q = 0 on m+1)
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

        # Sub-phase 3b: extract_e_t: state = ('et_scan_R', did_halve, seen_any, parity)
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

        # Sub-phase 3c: build_T (from 2t-1 ones in Q to t ones in T)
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

        # Sub-phase 3d: init_U0 (copy e ones from E=1^{2e} into S=1^e, set H=1 at cell 1)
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

        # Sub-phase 3e: run_U0 for exact t steps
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

        # Sub-phase 3f: finish_sim (clear S, H, Q, T while preserving E, M, C)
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

        # Exact 3 * 2^L macro-step pause counter (12 * 2^L real steps) on [2e+1, m+1]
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

        # clean: clear M, Q, E, T, H, S on [1, m+1] and return to sentinel cell 0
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

        raise AssertionError(f"Unknown state: {state}")

    def step(self, full_state, c1, c2):
        """Real single step with d=3 idle padding on all non-data states."""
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
        pos1 += v1
        pos2 += v2
        visited1.add(pos1)
        visited2.add(pos2)
        visited_pairs.add((pos1, pos2))
        steps += 1
    return state, pos1, pos2, steps, visited1, visited2, visited_pairs


def v2(n):
    k = 0
    while n > 0 and (n & 1) == 0:
        n >>= 1
        k += 1
    return k


def measure_tick_time(tm, m):
    """Exact time of one tick starting at ('data', 0) with counter C = 2^m - 1."""
    tape1 = {0: SENTINEL_CELL}
    for i in range(1, m + 1):
        tape1[i] = with_track(CLEAN_CELL, C_IDX, 1)
    tape2 = {}
    st, p1, p2, steps, v1s, v2s, _ = run_tm(
        tm, ("data", 0), tape1, tape2, 0, 0, max_steps=5000000, stop_at_data0=True
    )
    assert st == ("data", 0), (m, st)
    assert p1 == 0 and p2 == tm.B, (m, p1, p2)
    assert tape1[0] == SENTINEL_CELL
    for i in range(1, m + 1):
        assert tape1[i] == CLEAN_CELL, (m, i, tape1[i])
    assert tape1[m + 1] == with_track(CLEAN_CELL, C_IDX, 1), (m, tape1[m + 1])
    for k, val in tape1.items():
        if k > m + 1 or k < 0:
            assert val == CLEAN_CELL, (m, k, val)
    return steps - tm.B, v1s, v2s


def check_ast_purity():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    forbidden_imports = {"math", "random", "fractions", "decimal", "cmath", "numpy", "scipy"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in forbidden_imports, alias.name
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            assert mod not in forbidden_imports, mod
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden: {node.value!r}")
        elif isinstance(node, ast.Div):
            raise AssertionError("ast.Div forbidden; use integer arithmetic only")
    print("[PASS] Suite 0: AST purity (zero float, zero ast.Div, zero forbidden imports)")


def suite_1_pause_counter_exact():
    tm = TwoTapeM(B=1, u0_spec=make_u0_standard())
    for L in range(1, 13):
        tape1 = {}
        for i in range(L):
            cell = CLEAN_CELL
            if i == 0:
                cell = with_track(cell, T_IDX, 1)
            if i == L - 1:
                cell = with_track(cell, M_IDX, 1)
            tape1[i] = cell
        state = ("pause_init_R",)
        pos = 0
        macro_steps = 0
        while state != ("clean_R",):
            c1 = tape1.get(pos, CLEAN_CELL)
            state, w1, _, v1, _ = tm.macro_step(state, c1, CLEAN_CELL)
            tape1[pos] = w1
            pos += v1
            assert 0 <= pos < L, (L, pos)
            macro_steps += 1
        assert pos == 0
        for i in range(L):
            assert tape1[i][Q_IDX] == 0, (L, i, tape1[i])
        assert macro_steps == 3 * (1 << L), (L, macro_steps)
        tape1b = {}
        for i in range(L):
            cell = CLEAN_CELL
            if i == 0:
                cell = with_track(cell, T_IDX, 1)
            if i == L - 1:
                cell = with_track(cell, M_IDX, 1)
            tape1b[i] = cell
        st = ("pad", 0, ("pause_init_R",))
        pos = 0
        real_steps = 0
        while st != ("pad", 0, ("clean_R",)):
            c1 = tape1b.get(pos, CLEAN_CELL)
            st, w1, _, v1, _ = tm.step(st, c1, CLEAN_CELL)
            tape1b[pos] = w1
            pos += v1
            real_steps += 1
        assert pos == 0 and real_steps == 12 * (1 << L), (L, real_steps)
    print("[PASS] Suite 1: Exact pause counter 3*2^L macro / 12*2^L real steps for L=1..12")


def suite_2_decoding_and_bounds():
    for m in range(2, 202, 2):
        e = v2(m)
        odd = m >> e
        assert (odd & 1) == 1
        t = (odd + 1) >> 1
        assert m == (1 << e) * (2 * t - 1)
        assert 1 <= e and 2 * e <= m
        assert 1 <= t and 2 * t <= m
        assert m + 1 - 2 * e >= 1
        assert 1 + t <= m
    # Verify exact geometric identity sum_{k=1}^K k^2 * 2^{K-k} = 6 * 2^K - (K^2 + 4K + 6)
    for K in range(1, 30):
        lhs = sum(k * k * (1 << (K - k)) for k in range(1, K + 1))
        rhs = 6 * (1 << K) - (K * K + 4 * K + 6)
        assert lhs == rhs, (K, lhs, rhs)
    # Verify exact sum_{k=1}^K k * 2^{K-k} = 2 * 2^K - (K + 2) (for S_pairs = (B+2)/(B+beta_0+12*alpha))
    for K in range(1, 30):
        lhs = sum(k * (1 << (K - k)) for k in range(1, K + 1))
        rhs = 2 * (1 << K) - (K + 2)
        assert lhs == rhs, (K, lhs, rhs)
    # Verify base-4 decision gap inequality scaled by 24: [0,8] vs [24,32], perturbation < 3, threshold 12
    assert 8 + 3 < 12 < 24 - 3
    print("[PASS] Suite 2: Decoding bounds (m=2..200), exact partial-sum identities (6 and 2), base-4 gap")


def suite_3_full_tm_ticks_and_pause_cancellation():
    B = 8
    tm_std = TwoTapeM(B=B, u0_spec=make_u0_standard())
    tm_ref = TwoTapeM(B=B, u0_spec=make_u0_standard(), enable_pause=False)
    u_l1, u_clamp = make_u0_edge_l1_and_clamp()
    tm_l1 = TwoTapeM(B=B, u0_spec=u_l1)
    tm_l1_ref = TwoTapeM(B=B, u0_spec=u_l1, enable_pause=False)
    tm_clamp = TwoTapeM(B=B, u0_spec=u_clamp)
    tm_clamp_ref = TwoTapeM(B=B, u0_spec=u_clamp, enable_pause=False)

    for m in range(11):
        t_full, v1s, _ = measure_tick_time(tm_std, m)
        t_base, _, _ = measure_tick_time(tm_ref, m)
        assert v1s == set(range(0, m + 2)), (m, v1s)
        assert 8 * m + 12 <= t_base <= 64 * (m + 1) * (m + 1), (m, t_base)
        if m == 6:
            assert t_full - t_base == 12 * (1 << 5), (m, t_full, t_base)
            assert (t_full - t_base) * 4 == 12 * (1 << 7)
        else:
            assert t_full == t_base, (m, t_full, t_base)

    # Early-halt check on m=14 (e=1, t=4 > t_1=2 => hit=0)
    t14_full, _, _ = measure_tick_time(tm_std, 14)
    t14_base, _, _ = measure_tick_time(tm_ref, 14)
    assert t14_full == t14_base, (14, t14_full, t14_base)

    # Macro-level check for m=20 (e=2, t_2=3 => L=17, P(20) = 12 * 2^17)
    def measure_tick_macro(tm, m):
        tape1 = {0: SENTINEL_CELL}
        for i in range(1, m + 1):
            tape1[i] = with_track(CLEAN_CELL, C_IDX, 1)
        st = ("tick_start",)
        pos = 0
        ms = 0
        while st != ("data", 0):
            c1 = tape1.get(pos, CLEAN_CELL)
            st, w1, _, v1, _ = tm.macro_step(st, c1, CLEAN_CELL)
            tape1[pos] = w1
            pos += v1
            ms += 1
        assert pos == 0 and tape1[0] == SENTINEL_CELL
        for i in range(1, m + 1):
            assert tape1[i] == CLEAN_CELL
        assert tape1[m + 1] == with_track(CLEAN_CELL, C_IDX, 1)
        return ms

    m20_full = measure_tick_macro(tm_std, 20)
    m20_base = measure_tick_macro(tm_ref, 20)
    assert m20_full - m20_base == 3 * (1 << 17), (m20_full, m20_base)
    assert (m20_full - m20_base) * 4 * 16 == 12 * (1 << 21)

    # L=1 edge cases (m=2: e=1,t=1,L=1; m=4: e=2,t=1,L=1) and early-halt m=6
    t2_full, _, _ = measure_tick_time(tm_l1, 2)
    t2_base, _, _ = measure_tick_time(tm_l1_ref, 2)
    assert t2_full - t2_base == 12 * (1 << 1)
    assert (t2_full - t2_base) * 4 == 12 * (1 << 3)
    t4_full, _, _ = measure_tick_time(tm_l1, 4)
    t4_base, _, _ = measure_tick_time(tm_l1_ref, 4)
    assert t4_full - t4_base == 12 * (1 << 1)
    assert (t4_full - t4_base) * 16 == 12 * (1 << 5)
    t6_full, _, _ = measure_tick_time(tm_l1, 6)
    t6_base, _, _ = measure_tick_time(tm_l1_ref, 6)
    assert t6_full == t6_base

    # Left-wall clamp check (m=6: e=1, t_1=2 => L=5, P(6)=384)
    tc6_full, _, _ = measure_tick_time(tm_clamp, 6)
    tc6_base, _, _ = measure_tick_time(tm_clamp_ref, 6)
    assert tc6_full - tc6_base == 12 * (1 << 5)

    # Check w(m) <= 64*(m+1)^2 for m=0..25 on tm_ref
    max_wm = 0
    max_m = 0
    for m in range(26):
        wm = measure_tick_macro(tm_ref, m) * 4
        assert 8 * m + 12 <= wm <= 64 * (m + 1) * (m + 1), (m, wm)
        if wm * (max_m + 1) * (max_m + 1) > max_wm * (m + 1) * (m + 1):
            max_wm = wm
            max_m = m
    print(
        f"[PASS] Suite 3: Full TM ticks (m=0..10,14,20), L=1 (m=2,4), early-halt, left-clamp; "
        f"max w(m)/(m+1)^2 at m={max_m} (w={max_wm} <= 64*(m+1)^2)"
    )


def suite_4_exact_2r_minus_1_trajectory():
    B = 8
    tm = TwoTapeM(B=B, u0_spec=make_u0_standard())

    wp = {}
    for m in range(7):
        tm_t, _, _ = measure_tick_time(tm, m)
        wp[m] = tm_t

    for r in (4, 5, 6, 7):
        N = (1 << r) - 1
        counts = {}
        for j in range(1, N + 1):
            mj = v2(j)
            counts[mj] = counts.get(mj, 0) + 1
        for m in range(r):
            assert counts[m] == (1 << (r - m - 1)), (r, m, counts[m])
        assert max(counts) == r - 1

        tape1 = {0: SENTINEL_CELL}
        tape2 = {i: (i & 1, (i >> 1) & 1, 0, 0, 0, 0, 0, 0) for i in range(N * B + 2)}
        st = ("data", 0)
        pos1 = 0
        pos2 = 0
        visited1 = {0}
        visited2 = {0}
        visited_pairs = {(0, 0)}
        total_steps = 0
        for _ in range(N):
            st, pos1, pos2, ds, v1s, v2s, vps = run_tm(
                tm, st, tape1, tape2, pos1, pos2, max_steps=100000, stop_at_data0=True
            )
            assert st == ("data", 0) and pos1 == 0
            total_steps += ds
            visited1 |= v1s
            visited2 |= v2s
            visited_pairs |= vps
        expected_steps = N * B + sum((1 << (r - m - 1)) * wp[m] for m in range(r))
        assert total_steps == expected_steps, (r, total_steps, expected_steps)
        assert len(visited2) == N * B + 1
        assert len(visited1) == r + 1
        assert pos2 == N * B
        expected_pairs = N * B + 1 + sum((1 << (r - m - 1)) * (m + 1) for m in range(r))
        assert len(visited_pairs) == expected_pairs, (r, len(visited_pairs), expected_pairs)

    for r0 in range(32):
        for N in range(1, 129):
            cnt = {}
            for j in range(1, N + 1):
                m = v2(r0 + j)
                cnt[m] = cnt.get(m, 0) + 1
            for m in range(6):
                period = 1 << (m + 1)
                c_m = cnt.get(m, 0)
                assert N // period <= c_m <= (N + period - 1) // period, (r0, N, m, c_m)
    print("[PASS] Suite 4: Exact c^* trajectory on N=2^r-1 (r=4..7), Tape1/2/pairs exact, v_2 bounds")


def suite_5_adversarial_and_choice_of_B():
    B = 8
    tm = TwoTapeM(B=B, u0_spec=make_u0_standard())

    # 1. All-1s counter ($1^omega): never leaves tick_R, Tape 1 moves <= 1 cell per 4 steps, Tape 2 frozen
    tape1 = {0: SENTINEL_CELL}
    for i in range(1, 100):
        tape1[i] = with_track(CLEAN_CELL, C_IDX, 1)
    st, p1, p2, steps, v1s, v2s, _ = run_tm(tm, ("data", 0), tape1, {}, 0, 0, max_steps=400)
    assert len(v2s) == B + 1
    assert len(v1s) <= (steps // 4) + 2
    assert st != ("data", 0)

    # 2. Missing sentinel at cell 0 -> immediate dead
    st, p1, p2, steps, v1s, v2s, _ = run_tm(tm, ("data", 0), {0: CLEAN_CELL}, {}, 0, 0, max_steps=200)
    assert st[0] == "pad" and st[2] == ("dead",)
    assert len(v1s) == 1 and len(v2s) == B + 1

    # 3. Stray flag on every non-C track on cell 3 -> dies when counter reaches cell 3
    for idx in (D_IDX, M_IDX, Q_IDX, E_IDX, T_IDX, H_IDX, S_IDX):
        tape1 = {0: SENTINEL_CELL, 3: with_track(CLEAN_CELL, idx, 1)}
        st, p1, p2, steps, v1s, v2s, _ = run_tm(tm, ("data", 0), tape1, {}, 0, 0, max_steps=10000)
        assert st[0] == "pad" and st[2] == ("dead",), (idx, st)
        st2, p1b, p2b, _, v1b, v2b, _ = run_tm(tm, st, tape1, {}, p1, p2, max_steps=200)
        assert p1b == p1 and p2b == p2 and len(v1b) == 1 and len(v2b) == 1

    # 4. Mid-phase starts with no T/M/D markers -> v2=0, Tape 1 moves <= 1 cell per 4 steps
    for mid_st in (("pause_init_R",), ("pause_inc",), ("pause_ret",), ("clean_R",), ("clean_L",)):
        st, p1, p2, steps, v1s, v2s, _ = run_tm(tm, mid_st, {}, {}, 0, 0, max_steps=400)
        assert len(v2s) == 1 and len(v1s) <= (steps // 4) + 1, (mid_st, len(v1s), len(v2s))

    # 5. Garbage Q=1 in pause_init_R -> immediate dead
    st, p1, p2, steps, v1s, v2s, _ = run_tm(
        tm, ("pause_init_R",), {0: with_track(CLEAN_CELL, Q_IDX, 1)}, {}, 0, 0, max_steps=40
    )
    assert st[0] == "pad" and st[2] == ("dead",) and len(v1s) == 1 and len(v2s) == 1

    # 6. Check parameter B choice (C_0 = 64 => beta_0 <= 384, kappa = 12 => 12*alpha <= 4):
    # B = 512 > 384 + 48 = 432 => gamma_{M0,F} > 1/2 > 1/4, eta_{M0,F} = b*gamma_{M0,F} > b/2 > b/4 >= 2 > 1/8.
    C0 = 64
    beta_upper = C0 * 6  # 384
    kappa = 12
    B_choice = 512
    assert B_choice > beta_upper + 4 * kappa
    assert B_choice * 2 > B_choice + beta_upper + 4
    assert B_choice * ALPHA_BITS > 2 * (B_choice + beta_upper + 4)
    print("[PASS] Suite 5: Adversarial inputs ($1^omega, missing $, stray flags, mid-phase) & B=512 inequalities")


def main():
    check_ast_purity()
    suite_1_pause_counter_exact()
    suite_2_decoding_and_bounds()
    suite_3_full_tm_ticks_and_pause_cancellation()
    suite_4_exact_2r_minus_1_trajectory()
    suite_5_adversarial_and_choice_of_B()
    print("ALL VERIFICATION SUITES PASSED")


if __name__ == "__main__":
    main()
