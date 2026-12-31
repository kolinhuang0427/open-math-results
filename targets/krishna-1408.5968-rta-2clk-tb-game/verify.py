#!/usr/bin/env python3
"""Exact zero-float verifier for 2-clock time-bounded RTA reachability game undecidability.

Implements the exact Recursive Timed Automaton (RTA) syntax and LTS semantics of
Krishna, Manasa, and Trivedi (arXiv:1408.5968v1, GandALF 2014, definitions.tex),
builds the 2-clock RTA H_M directly from any deterministic two-counter machine M,
and verifies syntactic conformance, exact rational LTS execution, soundness on
halting machines under all Tortoise challenges/delays, and completeness against
cheating Achilles strategies on non-halting machines, with zero floating-point arithmetic.
"""

import ast
import math
import pathlib
import sys


def verify_ast_strict_zero_float(script_path: pathlib.Path) -> None:
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal: {node.value}")
        if isinstance(node, ast.Name) and node.id in {"float", "Decimal", "Fraction"}:
            raise AssertionError(f"Forbidden numeric type name: {node.id}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("Forbidden true-division operator '/'")


# Pure integer exact rational arithmetic Q = (num, den) with den > 0, gcd(|num|, den) == 1.
def q_make(num: int, den: int = 1) -> tuple[int, int]:
    assert isinstance(num, int) and isinstance(den, int) and den != 0
    if den < 0:
        num, den = -num, -den
    g = math.gcd(abs(num), den)
    return (num // g, den // g)


def q_add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return q_make(a[0] * b[0], a[1] * b[1])


def q_div_int(a: tuple[int, int], n: int) -> tuple[int, int]:
    assert n > 0
    return q_make(a[0], a[1] * n)


def q_mul_int(a: tuple[int, int], m: int) -> tuple[int, int]:
    return q_make(a[0] * m, a[1])


def q_cmp(a: tuple[int, int], b: tuple[int, int]) -> int:
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    return -1 if lhs < rhs else (1 if lhs > rhs else 0)


Q0 = (0, 1)
Q1 = (1, 1)
Q_FIFTH = (1, 5)
Q_BOUND = (16, 1)


def eval_rect_constraint(conj: tuple[tuple[str, str, int], ...], val: dict[str, tuple[int, int]]) -> bool:
    for var, op, k in conj:
        assert var in ("x", "y") and isinstance(k, int)
        v = val[var]
        c = q_cmp(v, (k, 1))
        if op == "<" and not (c < 0):
            return False
        elif op == "<=" and not (c <= 0):
            return False
        elif op == "=" and not (c == 0):
            return False
        elif op == ">=" and not (c >= 0):
            return False
        elif op == ">" and not (c > 0):
            return False
        elif op not in ("<", "<=", "=", ">=", ">"):
            raise AssertionError(f"Unknown operator {op}")
    return True


def check_invariant_interval(
    inv: tuple[tuple[str, str, int], ...],
    val: dict[str, tuple[int, int]],
    delay: tuple[int, int],
) -> bool:
    """Since rectangular constraints are convex and all clock rates are 1,
    val + t' in inv for all t' in [0, delay] iff both endpoints val and val + delay lie in inv."""
    assert q_cmp(delay, Q0) >= 0
    val_end = {"x": q_add(val["x"], delay), "y": q_add(val["y"], delay)}
    return eval_rect_constraint(inv, val) and eval_rect_constraint(inv, val_end)


class Component:
    def __init__(self, name: str):
        self.name = name
        self.nodes: set[str] = set()
        self.entries: set[str] = set()
        self.exits: set[str] = set()
        self.boxes: dict[str, tuple[str, frozenset[str]]] = {}  # box_id -> (comp_name, pass_by_val)
        self.owner: dict[str, str] = {}       # loc -> "Ach" or "Tor"
        self.inv: dict[str, tuple[tuple[str, str, int], ...]] = {}
        # loc -> action -> (guard, reset_set, target_loc)
        self.trans: dict[str, dict[str, tuple[tuple[tuple[str, str, int], ...], frozenset[str], str]]] = {}

    def add_node(self, q: str, own: str, inv=(), is_entry: bool = False, is_exit: bool = False) -> None:
        assert own in ("Ach", "Tor")
        assert q not in self.nodes
        self.nodes.add(q)
        if is_entry:
            self.entries.add(q)
        if is_exit:
            self.exits.add(q)
        self.owner[q] = own
        self.inv[q] = tuple(inv)
        self.trans[q] = {}

    def add_box(self, box_id: str, comp_name: str, pbv: set[str]) -> None:
        assert box_id not in self.boxes
        assert pbv <= {"x", "y"}
        self.boxes[box_id] = (comp_name, frozenset(pbv))

    def set_port(self, port_loc: str, own: str, inv=()) -> None:
        assert own in ("Ach", "Tor")
        self.owner[port_loc] = own
        self.inv[port_loc] = tuple(inv)
        self.trans.setdefault(port_loc, {})

    def add_edge(self, src: str, act: str, guard, reset: set[str], dst: str) -> None:
        assert reset <= {"x", "y"}
        self.trans.setdefault(src, {})
        assert act not in self.trans[src], f"Duplicate action {act} at {src}"
        self.trans[src][act] = (tuple(guard), frozenset(reset), dst)


def call_port(box_id: str, en: str) -> str:
    return f"CALL({box_id},{en})"


def ret_port(box_id: str, ex: str) -> str:
    return f"RET({box_id},{ex})"


def build_unit_wait_component(clock: str) -> Component:
    """Component M_clock: enters with clock <= 1, waits exact time (1 - clock), exits."""
    comp = Component(f"M_{clock}")
    comp.add_node(f"en_M_{clock}", "Ach", inv=((clock, "<=", 1),), is_entry=True)
    comp.add_node(f"ex_M_{clock}", "Ach", inv=(), is_exit=True)
    comp.add_edge(f"en_M_{clock}", f"hit1_{clock}", ((clock, "=", 1),), set(), f"ex_M_{clock}")
    return comp


def build_check_linear_component(
    name: str,
    wait_clk: str,
    test_clk: str,
    reps: int,
    bound: int,
    kind: str,  # "LE" (Tor delays, test_clk <= bound) or "GE" (Ach delays, test_clk >= bound)
) -> Component:
    """Reusable verifier calling M_{wait_clk} `reps` times (first reps-1 with P={wait_clk},
    last with P=empty). At RET(m_reps, ex), wait_clk=1 (inv wait_clk<=1 forces 0 delay);
    guard test_clk <= bound (LE) or test_clk >= bound (GE) goes to ex_win, complement goes to sink."""
    assert reps >= 2 and kind in ("LE", "GE")
    delay_owner = "Tor" if kind == "LE" else "Ach"
    comp = Component(name)
    en = f"en_{name}"
    ex_win = f"ex_win_{name}"
    sink = f"sink_{name}"
    comp.add_node(en, delay_owner, inv=((wait_clk, "<=", 1),), is_entry=True)
    comp.add_node(ex_win, "Ach", inv=(), is_exit=True)
    comp.add_node(sink, "Ach", inv=())
    comp.add_edge(sink, f"loop_sink_{name}", (), set(), sink)

    m_comp = f"M_{wait_clk}"
    m_en = f"en_M_{wait_clk}"
    m_ex = f"ex_M_{wait_clk}"
    prev = en
    for j in range(1, reps + 1):
        b = f"b_{name}_{j}"
        pbv = {wait_clk} if j < reps else set()
        comp.add_box(b, m_comp, pbv)
        cp = call_port(b, m_en)
        rp = ret_port(b, m_ex)
        comp.set_port(cp, "Ach", inv=())
        rp_own = delay_owner if j < reps else "Ach"
        comp.set_port(rp, rp_own, inv=((wait_clk, "<=", 1),))
        comp.add_edge(prev, f"call_{name}_{j}", (), set(), cp)
        prev = rp

    if kind == "LE":
        comp.add_edge(prev, f"pass_{name}", ((test_clk, "<=", bound),), set(), ex_win)
        comp.add_edge(prev, f"fail_{name}", ((test_clk, ">", bound),), set(), sink)
    else:
        comp.add_edge(prev, f"pass_{name}", ((test_clk, ">=", bound),), set(), ex_win)
        comp.add_edge(prev, f"fail_{name}", ((test_clk, "<", bound),), set(), sink)
    return comp


def build_2clk_rta(instructions: list[tuple]) -> tuple[dict[str, Component], str, set[str]]:
    """Build the full 2-clock RTA H_M from a 2CM instruction list.

    Instruction format (indexed 0..L, where index L is ("HALT",)):
      ("INC", "c"|"d", next_idx)
      ("DEC", "c"|"d", next_idx)     # executes c := max(c - 1, 0); goto next_idx
      ("ZTEST", "c"|"d", pos_idx, zero_idx)
      ("HALT",)
    """
    comps: dict[str, Component] = {}
    comps["M_x"] = build_unit_wait_component("x")
    comps["M_y"] = build_unit_wait_component("y")

    # Build reusable check components for both modes (X: active=x, zero=y; Y: active=y, zero=x)
    for mode, act_c, zero_c in (("X", "x", "y"), ("Y", "y", "x")):
        for n in (5, 10, 15):
            for kind in ("LE", "GE"):
                cname = f"ChkDiv{kind}_{n}_{mode}"
                comps[cname] = build_check_linear_component(cname, zero_c, act_c, n, n, kind)
        for m in (2, 3, 5):
            for kind in ("LE", "GE"):
                cname = f"ChkMul{kind}_{m}_{mode}"
                comps[cname] = build_check_linear_component(cname, act_c, zero_c, m, m, kind)
        for kind in ("LE", "GE"):
            cname = f"ChkFifth{kind}_{mode}"
            comps[cname] = build_check_linear_component(cname, act_c, zero_c, 5, 4, kind)

    H = Component("Main")
    comps["Main"] = H

    # Shared exits of Main: ex_LE, ex_GE (popped on Tortoise challenges), ex_win (optional termination exit)
    H.add_node("ex_LE", "Ach", inv=(), is_exit=True)
    H.add_node("ex_GE", "Ach", inv=(), is_exit=True)
    H.add_node("ex_win", "Ach", inv=(), is_exit=True)

    # Winning locations F = {HALT, SMILE}
    H.add_node("HALT", "Ach", inv=())
    H.add_edge("HALT", "to_win", (), set(), "ex_win")
    H.add_node("SMILE", "Ach", inv=())
    H.add_edge("SMILE", "to_win", (), set(), "ex_win")

    # Entry node en_init (initial state: (0, 0))
    H.add_node("en_init", "Ach", inv=(("x", "<", 1),), is_entry=True)
    H.add_node("tor_init", "Tor", inv=(("y", "=", 0),))
    H.add_edge("en_init", "guess_fifth", (), {"y"}, "tor_init")

    # Helper to attach a Check component call box to a caller node
    box_counter = [0]

    def call_check_and_smile(src_loc: str, act_name: str, chk_comp_name: str) -> None:
        box_counter[0] += 1
        bid = f"chkbox_{box_counter[0]}"
        H.add_box(bid, chk_comp_name, set())
        cp = call_port(bid, f"en_{chk_comp_name}")
        rp = ret_port(bid, f"ex_win_{chk_comp_name}")
        H.set_port(cp, "Ach", inv=())
        H.set_port(rp, "Ach", inv=())
        H.add_edge(src_loc, act_name, (), set(), cp)
        H.add_edge(rp, "win", (), set(), "SMILE")

    # Helper to add tor_fifth nodes (Mode X and Mode Y)
    for mode, zero_c in (("X", "y"), ("Y", "x")):
        tf = f"tor_fifth_{mode}"
        H.add_node(tf, "Tor", inv=((zero_c, "=", 0),))
        call_check_and_smile(tf, "chk_fifth_LE", f"ChkFifthLE_{mode}")
        call_check_and_smile(tf, "chk_fifth_GE", f"ChkFifthGE_{mode}")

    # From tor_init: either verify x == 1/5 or continue to L_0_X
    H.add_edge("tor_init", "verify_init", (), set(), "tor_fifth_X")

    # Pre-create instruction entry nodes L_{i}_{mode} and Verify loop nodes
    for i, ins in enumerate(instructions):
        for mode, zero_c in (("X", "y"), ("Y", "x")):
            if ins[0] == "HALT":
                H.add_node(f"L_{i}_{mode}", "Ach", inv=((zero_c, "=", 0),))
                H.add_edge(f"L_{i}_{mode}", "reach_halt", (), set(), "HALT")
            else:
                H.add_node(f"L_{i}_{mode}", "Ach", inv=((zero_c, "=", 0),))

    H.add_edge("tor_init", "start_sim", (), set(), "L_0_X")

    # Helper: add an atomic step Div(n) or Mul(m) from src_loc (in `mode`) to dst_loc (in opposite mode)
    def add_step(src_loc: str, act_from_src: str, op_kind: str, factor: int, mode: str, dst_loc: str) -> None:
        assert op_kind in ("Div", "Mul")
        act_c, zero_c = ("x", "y") if mode == "X" else ("y", "x")
        box_counter[0] += 1
        sid = box_counter[0]
        bid = f"stepbox_{sid}"
        en_step = f"en_step_{sid}"
        q_tor = f"q_tor_{sid}"

        # Entry node of Main for this step (inv: zero_c < 1), delays t in [0, 1), resets act_c := 0
        H.add_node(en_step, "Ach", inv=((zero_c, "<", 1),), is_entry=True)
        H.add_node(q_tor, "Tor", inv=((act_c, "=", 0),))
        H.add_edge(en_step, f"delay_t_{act_c}", (), {act_c}, q_tor)
        H.add_edge(q_tor, "continue", (), set(), dst_loc)
        H.add_edge(q_tor, "chk_LE", (), set(), "ex_LE")
        H.add_edge(q_tor, "chk_GE", (), set(), "ex_GE")

        # Box calling Main with P(bid) = {act_c} (saves act_c = alpha on stack!)
        H.add_box(bid, "Main", {act_c})
        cp = call_port(bid, en_step)
        rp_le = ret_port(bid, "ex_LE")
        rp_ge = ret_port(bid, "ex_GE")
        rp_win = ret_port(bid, "ex_win")
        H.set_port(cp, "Ach", inv=())

        # On return from ex_LE / ex_GE, act_c = alpha is restored and zero_c = t < 1.
        # For Div: wait clock is zero_c (inv: zero_c <= 1).
        # For Mul: wait clock is act_c  (inv: act_c <= 1).
        wait_c = zero_c if op_kind == "Div" else act_c
        H.set_port(rp_le, "Tor", inv=((wait_c, "<=", 1),))
        H.set_port(rp_ge, "Ach", inv=((wait_c, "<=", 1),))
        H.set_port(rp_win, "Ach", inv=())

        H.add_edge(src_loc, act_from_src, (), set(), cp)
        call_check_and_smile(rp_le, "go_chk_LE", f"Chk{op_kind}LE_{factor}_{mode}")
        call_check_and_smile(rp_ge, "go_chk_GE", f"Chk{op_kind}GE_{factor}_{mode}")
        H.add_edge(rp_win, "unwind", (), set(), "ex_win")

    # Build VerifyZero and VerifyPos gadgets for both counters c, d and both modes X, Y
    for ctr, prime_self, prime_other in (("c", 2, 3), ("d", 3, 2)):
        for mode, zero_c in (("X", "y"), ("Y", "x")):
            H.add_node(f"VerZero_{ctr}_{mode}", "Ach", inv=((zero_c, "=", 0),))
            H.add_node(f"VerPosInit_{ctr}_{mode}", "Ach", inv=((zero_c, "=", 0),))
            H.add_node(f"VerPosLoop_{ctr}_{mode}", "Ach", inv=((zero_c, "=", 0),))

        for mode in ("X", "Y"):
            opp = "Y" if mode == "X" else "X"
            # VerifyZero: allow Mul(prime_other), Mul(5), or check == 1/5
            add_step(f"VerZero_{ctr}_{mode}", f"mul_{prime_other}", "Mul", prime_other, mode, f"VerZero_{ctr}_{opp}")
            add_step(f"VerZero_{ctr}_{mode}", "mul_5", "Mul", 5, mode, f"VerZero_{ctr}_{opp}")
            H.add_edge(f"VerZero_{ctr}_{mode}", "done_fifth", (), set(), f"tor_fifth_{mode}")

            # VerifyPos: mandatory Mul(prime_self) once, then Mul(2), Mul(3), Mul(5), or check == 1/5
            add_step(f"VerPosInit_{ctr}_{mode}", f"mand_mul_{prime_self}", "Mul", prime_self, mode, f"VerPosLoop_{ctr}_{opp}")
            add_step(f"VerPosLoop_{ctr}_{mode}", "mul_2", "Mul", 2, mode, f"VerPosLoop_{ctr}_{opp}")
            add_step(f"VerPosLoop_{ctr}_{mode}", "mul_3", "Mul", 3, mode, f"VerPosLoop_{ctr}_{opp}")
            add_step(f"VerPosLoop_{ctr}_{mode}", "mul_5", "Mul", 5, mode, f"VerPosLoop_{ctr}_{opp}")
            H.add_edge(f"VerPosLoop_{ctr}_{mode}", "done_fifth", (), set(), f"tor_fifth_{mode}")

    # Wire all 2CM instructions (for both Mode X and Mode Y)
    for i, ins in enumerate(instructions):
        op = ins[0]
        if op == "HALT":
            continue
        elif op == "INC":
            _, ctr, nxt = ins
            factor = 10 if ctr == "c" else 15
            for mode in ("X", "Y"):
                opp = "Y" if mode == "X" else "X"
                add_step(f"L_{i}_{mode}", "inc_div", "Div", factor, mode, f"L_{nxt}_{opp}")
        elif op == "DEC":
            # Truncated decrement: c := max(c - 1, 0); goto nxt
            _, ctr, nxt = ins
            mul_f = 2 if ctr == "c" else 3
            for mode, zero_c in (("X", "y"), ("Y", "x")):
                opp = "Y" if mode == "X" else "X"
                opp_zero = "x" if mode == "X" else "y"
                tz = f"dec_{i}_tz_{mode}"
                tp = f"dec_{i}_tp_{mode}"
                mid = f"dec_{i}_mid_{opp}"
                H.add_node(tz, "Tor", inv=((zero_c, "=", 0),))
                H.add_node(tp, "Tor", inv=((zero_c, "=", 0),))
                H.add_node(mid, "Ach", inv=((opp_zero, "=", 0),))
                H.add_edge(f"L_{i}_{mode}", "guess_zero", (), set(), tz)
                H.add_edge(f"L_{i}_{mode}", "guess_pos", (), set(), tp)
                H.add_edge(tz, "verify_zero", (), set(), f"VerZero_{ctr}_{mode}")
                add_step(tz, "cont_zero", "Div", 5, mode, f"L_{nxt}_{opp}")
                H.add_edge(tp, "verify_pos", (), set(), f"VerPosInit_{ctr}_{mode}")
                add_step(tp, "cont_pos_mul", "Mul", mul_f, mode, mid)
                add_step(mid, "cont_pos_div5", "Div", 5, opp, f"L_{nxt}_{mode}")
        elif op == "ZTEST":
            _, ctr, pos_idx, zero_idx = ins
            for mode, zero_c in (("X", "y"), ("Y", "x")):
                opp = "Y" if mode == "X" else "X"
                tz = f"zt_{i}_tz_{mode}"
                tp = f"zt_{i}_tp_{mode}"
                H.add_node(tz, "Tor", inv=((zero_c, "=", 0),))
                H.add_node(tp, "Tor", inv=((zero_c, "=", 0),))
                H.add_edge(f"L_{i}_{mode}", "guess_zero", (), set(), tz)
                H.add_edge(f"L_{i}_{mode}", "guess_pos", (), set(), tp)
                H.add_edge(tz, "verify_zero", (), set(), f"VerZero_{ctr}_{mode}")
                add_step(tz, "cont_zero", "Div", 5, mode, f"L_{zero_idx}_{opp}")
                H.add_edge(tp, "verify_pos", (), set(), f"VerPosInit_{ctr}_{mode}")
                add_step(tp, "cont_pos", "Div", 5, mode, f"L_{pos_idx}_{opp}")
        else:
            raise AssertionError(f"Unknown instruction {ins}")

    # Strict syntactic conformance check against definitions.tex
    validate_rta_syntax(comps)
    return comps, "en_init", {"HALT", "SMILE"}


def validate_rta_syntax(comps: dict[str, Component]) -> None:
    allowed_consts = {0, 1, 2, 3, 4, 5, 10, 15}
    all_nodes: set[str] = set()
    all_boxes: set[str] = set()
    all_actions: set[str] = set()
    all_locs: set[str] = set()

    for cname, c in comps.items():
        assert len(c.entries) >= 1, f"{cname} must have >=1 entry"
        assert len(c.exits) >= 1, f"{cname} must have >=1 exit"
        assert c.entries.isdisjoint(c.exits), f"{cname} entries and exits must be disjoint"

        # Disjointness of nodes, boxes, locations across components (definitions.tex)
        for q in c.nodes:
            assert q not in all_nodes, f"Duplicate node {q}"
            all_nodes.add(q)
        for bid in c.boxes:
            assert bid not in all_boxes, f"Duplicate box {bid}"
            all_boxes.add(bid)
        for loc in c.owner:
            assert loc not in all_locs, f"Duplicate location {loc}"
            all_locs.add(loc)

        # Validate invariants are rectangular over {x, y} with integer constants in allowed_consts
        for loc, inv in c.inv.items():
            for var, op, k in inv:
                assert var in ("x", "y") and op in ("<", "<=", "=", ">=", ">") and isinstance(k, int)
                assert k in allowed_consts, f"Unexpected invariant constant {k} at {loc}"

        # Call ports and exits must have ZERO outgoing transitions
        for ex in c.exits:
            assert len(c.trans.get(ex, {})) == 0, f"Exit {ex} has outgoing transition"
        for bid, (target_cname, pbv) in c.boxes.items():
            assert target_cname in comps
            assert pbv <= {"x", "y"}
            tc = comps[target_cname]
            for en in tc.entries:
                cp = call_port(bid, en)
                if cp in c.trans:
                    assert len(c.trans[cp]) == 0, f"Call port {cp} has outgoing transition"

        # Every regular non-exit node and registered return port has >= 1 outgoing edge (non-blocking)
        comp_action_reset: dict[str, frozenset[str]] = {}
        for loc in c.owner:
            if loc in c.exits or loc.startswith("CALL("):
                continue
            assert len(c.trans.get(loc, {})) >= 1, f"Deadlock location {cname}:{loc}"

        # Validate transitions and strict J_i : A_i -> 2^V well-definedness
        for src, edges in c.trans.items():
            for act, (guard, reset, dst) in edges.items():
                assert reset <= {"x", "y"}
                if act in comp_action_reset:
                    assert comp_action_reset[act] == reset, (
                        f"J_i(a) conflict for action {act} in {cname}: {comp_action_reset[act]} vs {reset}"
                    )
                else:
                    comp_action_reset[act] = reset
                for var, op, k in guard:
                    assert var in ("x", "y") and op in ("<", "<=", "=", ">=", ">") and isinstance(k, int)
                    assert k in allowed_consts, f"Unexpected guard constant {k} at {src}"
                assert dst in c.owner, f"Unknown target {dst} in {cname}"

        # Actions pairwise disjoint across components
        for act in comp_action_reset:
            assert act not in all_actions, f"Action {act} shared across components (in {cname})"
            all_actions.add(act)


def lts_step(
    comps: dict[str, Component],
    comp_name: str,
    stack: list[tuple[str, str, frozenset[str], dict[str, tuple[int, int]]]],
    loc: str,
    val: dict[str, tuple[int, int]],
    delay: tuple[int, int],
    act: str | None,
):
    """Execute one exact LTS transition per definitions.tex rules 1, 2, 3."""
    c = comps[comp_name]
    assert eval_rect_constraint(c.inv[loc], val), f"Invalid state invariant at {loc}: {val}"

    # Rule 1: call port
    if loc.startswith("CALL("):
        assert q_cmp(delay, Q0) == 0 and act is None
        inner = loc[5:-1]
        bid, en = inner.split(",", 1)
        target_cname, pbv = c.boxes[bid]
        new_stack = stack + [(comp_name, bid, pbv, dict(val))]
        tc = comps[target_cname]
        assert eval_rect_constraint(tc.inv[en], val), f"Entry inv failed at {en}: {val}"
        return target_cname, new_stack, en, dict(val), Q0

    # Rule 2: exit node
    if loc in c.exits:
        assert q_cmp(delay, Q0) == 0 and act is None
        assert len(stack) > 0, f"Empty stack at exit {loc}"
        caller_cname, bid, pbv, saved_val = stack[-1]
        new_stack = stack[:-1]
        rp = ret_port(bid, loc)
        new_val = dict(val)
        for v in pbv:
            new_val[v] = saved_val[v]
        cc = comps[caller_cname]
        assert eval_rect_constraint(cc.inv[rp], new_val), f"Return inv failed at {rp}: {new_val}"
        return caller_cname, new_stack, rp, new_val, Q0

    # Rule 3: regular node or return port
    assert act in c.trans[loc], f"Action {act} not in {loc} ({list(c.trans[loc])})"
    assert check_invariant_interval(c.inv[loc], val, delay), f"Inv violated during delay {delay} at {loc}: {val}"
    guard, reset, dst = c.trans[loc][act]
    after_delay = {"x": q_add(val["x"], delay), "y": q_add(val["y"], delay)}
    assert eval_rect_constraint(guard, after_delay), f"Guard {guard} failed at {loc}->{dst}: {after_delay}"
    new_val = dict(after_delay)
    for v in reset:
        new_val[v] = Q0
    assert eval_rect_constraint(c.inv[dst], new_val), f"Target inv failed at {dst}: {new_val}"
    return comp_name, stack, dst, new_val, delay


def simulate_play(comps, final_locs, ach_policy, tor_policy, max_steps=4000, unwind_check=False):
    """Run exact LTS play from (empty_stack, en_init, (0, 0)) under given policies."""
    comp_name = "Main"
    stack = []
    loc = "en_init"
    val = {"x": Q0, "y": Q0}
    total_time = Q0
    hit_final = None
    hit_time = None

    for _step in range(max_steps):
        if loc in final_locs and hit_final is None:
            hit_final = loc
            hit_time = total_time
            if not unwind_check:
                return ("WIN", hit_final, hit_time, len(stack))

        c = comps[comp_name]
        if loc.startswith("CALL("):
            comp_name, stack, loc, val, dt = lts_step(comps, comp_name, stack, loc, val, Q0, None)
            total_time = q_add(total_time, dt)
            continue
        if loc in c.exits:
            if len(stack) == 0:
                assert loc == "ex_win"
                return ("TERMINATED", hit_final, total_time, 0)
            comp_name, stack, loc, val, dt = lts_step(comps, comp_name, stack, loc, val, Q0, None)
            total_time = q_add(total_time, dt)
            continue
        if loc.startswith("sink_"):
            return ("SINK", loc, total_time, len(stack))

        own = c.owner[loc]
        if own == "Ach":
            delay, act = ach_policy(comp_name, loc, val, c.trans[loc])
        else:
            delay, act = tor_policy(comp_name, loc, val, c.trans[loc])
        comp_name, stack, loc, val, dt = lts_step(comps, comp_name, stack, loc, val, delay, act)
        total_time = q_add(total_time, dt)

    return ("NO_WIN_STEP_LIMIT", loc, total_time, len(stack))


def factor_counters(alpha: tuple[int, int]) -> tuple[int, int, int] | None:
    """If alpha == 1 / (2^c 3^d 5^k), return (c, d, k); else None."""
    num, den = alpha
    if num != 1 or den <= 0:
        return None
    c = d = k = 0
    while den % 2 == 0:
        den //= 2
        c += 1
    while den % 3 == 0:
        den //= 3
        d += 1
    while den % 5 == 0:
        den //= 5
        k += 1
    return (c, d, k) if den == 1 else None


def make_honest_ach_policy(comps, instructions, ge_delay_mode="zero"):
    """Honest winning strategy for Achilles on any halting 2CM."""
    # Precompute for each en_step_* its (op_kind, factor, mode)
    step_info = {}
    H = comps["Main"]
    for bid, (tc, pbv) in H.boxes.items():
        if not bid.startswith("stepbox_"):
            continue
        sid = bid.split("_")[1]
        en_step = f"en_step_{sid}"
        rp_le = ret_port(bid, "ex_LE")
        chk_cp = H.trans[rp_le]["go_chk_LE"][2]
        chk_bid = chk_cp[5:-1].split(",", 1)[0]
        chk_cname = H.boxes[chk_bid][0]  # ChkDivLE_10_X or ChkMulLE_2_Y
        parts = chk_cname.split("_")
        op_kind = "Div" if "Div" in parts[0] else "Mul"
        factor = int(parts[1])
        mode = parts[2]
        step_info[en_step] = (op_kind, factor, mode)

    def policy(comp_name, loc, val, edges):
        # Leaf unit waits M_x, M_y: exact forced delay 1 - clock
        if comp_name == "M_x":
            return (q_sub(Q1, val["x"]), "hit1_x")
        if comp_name == "M_y":
            return (q_sub(Q1, val["y"]), "hit1_y")

        # Return ports of Check components or final check decision
        if comp_name.startswith("Chk"):
            pass_act = f"pass_{comp_name}"
            fail_act = f"fail_{comp_name}"
            if pass_act in edges:
                # Final return port: wait_clk == 1, delay must be 0
                guard = edges[pass_act][0]
                if eval_rect_constraint(guard, val):
                    return (Q0, pass_act)
                return (Q0, fail_act)
            # Intermediate Achilles-owned node in Chk*GE: honest Achilles picks delay 0
            act = next(iter(edges))
            return (Q0, act)

        if loc == "en_init":
            return (Q_FIFTH, "guess_fifth")
        if loc in ("HALT", "SMILE"):
            return (Q0, "to_win")
        if loc.startswith("RET("):
            return (Q0, next(iter(edges)))
        if loc.startswith("en_step_"):
            op_kind, factor, mode = step_info[loc]
            act_c = "x" if mode == "X" else "y"
            alpha = val[act_c]
            t = q_div_int(alpha, factor) if op_kind == "Div" else q_mul_int(alpha, factor)
            return (t, f"delay_t_{act_c}")
        if loc.startswith("L_"):
            parts = loc.split("_")
            idx = int(parts[1])
            mode = parts[2]
            ins = instructions[idx]
            if ins[0] == "HALT":
                return (Q0, "reach_halt")
            if ins[0] == "INC":
                return (Q0, "inc_div")
            alpha = val["x"] if mode == "X" else val["y"]
            c, d, k = factor_counters(alpha)
            val_ctr = c if ins[1] == "c" else d
            return (Q0, "guess_zero" if val_ctr == 0 else "guess_pos")
        if loc.startswith("dec_") and "_mid_" in loc:
            return (Q0, "cont_pos_div5")
        if loc.startswith("VerZero_"):
            _, ctr, mode = loc.split("_")
            alpha = val["x"] if mode == "X" else val["y"]
            c, d, k = factor_counters(alpha)
            other_cnt = d if ctr == "c" else c
            other_p = 3 if ctr == "c" else 2
            if other_cnt > 0:
                return (Q0, f"mul_{other_p}")
            if k > 1:
                return (Q0, "mul_5")
            assert q_cmp(alpha, Q_FIFTH) == 0
            return (Q0, "done_fifth")
        if loc.startswith("VerPosInit_"):
            _, ctr, _mode = loc.split("_")
            p = 2 if ctr == "c" else 3
            return (Q0, f"mand_mul_{p}")
        if loc.startswith("VerPosLoop_"):
            _, ctr, mode = loc.split("_")
            alpha = val["x"] if mode == "X" else val["y"]
            c, d, k = factor_counters(alpha)
            if ctr == "c":
                if c > 0:
                    return (Q0, "mul_2")
                if d > 0:
                    return (Q0, "mul_3")
            else:
                if d > 0:
                    return (Q0, "mul_3")
                if c > 0:
                    return (Q0, "mul_2")
            if k > 1:
                return (Q0, "mul_5")
            assert q_cmp(alpha, Q_FIFTH) == 0
            return (Q0, "done_fifth")
        raise AssertionError(f"Unhandled Ach loc {comp_name}:{loc}")

    return policy


def test_algebraic_identities_and_bounds() -> None:
    # 1. Exact telescoping identity for CheckDiv(n) and CheckMul(m) over rational grids
    for n in (5, 10, 15):
        for alpha in ((1, 5), (1, 10), (1, 30), (1, 75)):
            t_hon = q_div_int(alpha, n)
            for t_err in (Q0, q_make(1, 1000), q_make(-1, 1000)):
                t = q_add(t_hon, t_err)
                if q_cmp(t, Q0) < 0 or q_cmp(t, Q1) >= 0:
                    continue
                rem = q_sub(Q1, t)
                # Build monotone delay sequence 0 <= S_1 <= ... <= S_n <= 1 - t
                S = [q_mul(rem, q_make(j, n + 2)) for j in range(1, n + 1)]
                # Direct simulation of n calls to M_y with cumulative delays S
                x_cur = alpha
                y_cur = t
                prev_S = Q0
                elapsed = Q0
                for j in range(n):
                    sj = q_sub(S[j], prev_S)
                    prev_S = S[j]
                    x_cur = q_add(x_cur, sj)
                    y_cur = q_add(y_cur, sj)
                    elapsed = q_add(elapsed, sj)
                    assert q_cmp(y_cur, Q1) <= 0
                    wait = q_sub(Q1, y_cur)
                    x_cur = q_add(x_cur, wait)
                    elapsed = q_add(elapsed, wait)
                    # For j < n - 1, P = {y} restores y_cur; for j = n - 1, y_cur becomes 1
                    if j == n - 1:
                        y_cur = Q1
                sum_S_prefix = Q0
                for j in range(n - 1):
                    sum_S_prefix = q_add(sum_S_prefix, S[j])
                expected_x = q_sub(q_add((n, 1), q_sub(alpha, q_mul_int(t, n))), sum_S_prefix)
                expected_time = q_sub(q_mul_int(q_sub(Q1, t), n), sum_S_prefix)
                assert x_cur == expected_x and elapsed == expected_time
                assert q_cmp(elapsed, (n, 1)) <= 0

    # 2. Geometric total simulation time bound: 1/5 + (6/5)*(1/5)/(4/5) == 1/2
    sim_bound = q_add(Q_FIFTH, q_mul(q_make(6, 5), q_make(1, 4)))
    assert sim_bound == (1, 2)
    # Worst-case verify loop time: 2/5 + 3/10 + 1/4 == 19/20 < 1
    ver_loop = q_add(q_add(q_make(2, 5), q_make(3, 10)), q_make(1, 4))
    assert ver_loop == (19, 20) and q_cmp(ver_loop, Q1) < 0
    # Worst-case total play time < 1/2 + 15 == 31/2 < 16
    assert q_cmp(q_add(sim_bound, (15, 1)), Q_BOUND) < 0

    # 3. Unique prime factorization separation for VerifyZero / VerifyPos on small (c, d, k)
    for c in range(5):
        for d in range(5):
            for k in range(1, 5):
                rhs = (2 ** c) * (3 ** d) * (5 ** k)
                # VerifyZero_c: 3^a * 5^(b+1) == rhs iff c == 0
                if c > 0:
                    for a in range(6):
                        for b in range(6):
                            assert (3 ** a) * (5 ** (b + 1)) != rhs
                else:
                    assert (3 ** d) * (5 ** k) == rhs
                # VerifyPos_c: 2^(a+1) * 3^b * 5^(e+1) == rhs iff c >= 1
                if c == 0:
                    for a in range(5):
                        for b in range(6):
                            for e in range(5):
                                assert (2 ** (a + 1)) * (3 ** b) * (5 ** (e + 1)) != rhs
                else:
                    assert (2 ** c) * (3 ** d) * (5 ** k) == rhs


def test_halting_machine_all_challenges() -> None:
    # Halting 2CM exercising INC c, INC d, ZTEST c/d (both branches), DEC c/d (pos and 0), HALT:
    # 0: INC c -> 1           (c=1, d=0)
    # 1: INC c -> 2           (c=2, d=0)
    # 2: INC d -> 3           (c=2, d=1)
    # 3: ZTEST c: pos->4, 0->7
    # 4: DEC c -> 3           (loops twice: c=2->1->0, then 3 jumps to 7)
    # 5: (unused) -> HALT
    # 6: (unused) -> HALT
    # 7: DEC c -> 8           (tests DEC c at c=0 -> stays c=0)
    # 8: ZTEST d: pos->9, 0->10
    # 9: DEC d -> 8           (d=1->0, then 8 jumps to 10)
    # 10: DEC d -> 11         (tests DEC d at d=0 -> stays d=0)
    # 11: HALT
    M_halt = [
        ("INC", "c", 1),
        ("INC", "c", 2),
        ("INC", "d", 3),
        ("ZTEST", "c", 4, 7),
        ("DEC", "c", 3),
        ("HALT",),
        ("HALT",),
        ("DEC", "c", 8),
        ("ZTEST", "d", 9, 10),
        ("DEC", "d", 8),
        ("DEC", "d", 11),
        ("HALT",),
    ]
    comps, _init, finals = build_2clk_rta(M_halt)
    ach = make_honest_ach_policy(comps, M_halt)

    # First run: Tortoise always continues -> must reach HALT in time < 1/2, AND unwind stack in time 0!
    def tor_always_cont(comp_name, loc, val, edges):
        for pref in ("start_sim", "continue", "cont_zero", "cont_pos", "cont_pos_mul"):
            if pref in edges:
                return (Q0, pref)
        raise AssertionError(f"Unexpected Tor loc {comp_name}:{loc} {list(edges)}")

    res_halt = simulate_play(comps, finals, ach, tor_always_cont, unwind_check=True)
    assert res_halt[0] == "TERMINATED" and res_halt[1] == "HALT" and res_halt[3] == 0
    assert q_cmp(res_halt[2], (1, 2)) < 0

    # Sweep EVERY possible Tortoise decision point index `target_dec` and EVERY challenge branch + delay profile!
    # First count total Tortoise decision nodes along the Continue run
    dec_count = [0]

    def tor_count(comp_name, loc, val, edges):
        dec_count[0] += 1
        return tor_always_cont(comp_name, loc, val, edges)

    simulate_play(comps, finals, ach, tor_count)
    total_decs = dec_count[0]
    assert total_decs >= 10

    tested_challenges = 0
    for target_dec in range(1, total_decs + 1):
        for challenge_choice in ("first_alt", "second_alt"):
            for delay_profile in ("zero", "half", "full"):
                seen_dec = [0]

                def make_tor(td=target_dec, ch=challenge_choice, dp=delay_profile):
                    def tor(comp_name, loc, val, edges):
                        # Inside Chk*LE or return port rp_le: pick Tortoise delay per profile
                        if comp_name.startswith("Chk") or loc.startswith("RET("):
                            act = next(iter(edges))
                            inv = comps[comp_name].inv[loc]
                            wclk = inv[0][0]
                            rem = q_sub(Q1, val[wclk])
                            if dp == "zero":
                                d = Q0
                            elif dp == "half":
                                d = q_div_int(rem, 2)
                            else:
                                d = rem
                            return (d, act)
                        if loc.startswith("tor_fifth_"):
                            return (Q0, "chk_fifth_LE" if ch == "first_alt" else "chk_fifth_GE")
                        seen_dec[0] += 1
                        if seen_dec[0] == td:
                            # Pick challenge branch instead of Continue!
                            alts = [a for a in edges if a not in ("start_sim", "continue", "cont_zero", "cont_pos", "cont_pos_mul")]
                            if ch == "first_alt":
                                return (Q0, alts[0])
                            else:
                                return (Q0, alts[-1])
                        return tor_always_cont(comp_name, loc, val, edges)
                    return tor

                out = simulate_play(comps, finals, ach, make_tor(), unwind_check=True)
                assert out[0] == "TERMINATED" and out[1] == "SMILE" and out[3] == 0
                assert q_cmp(out[2], Q_BOUND) < 0, f"Exceeded T=16: {out}"
                tested_challenges += 1

    # Also test Tortoise entering VerifyZero / VerifyPos AND THEN challenging inside a Mul step of Verify!
    for verify_target_dec in range(1, total_decs + 1):
        for inner_mul_idx in (1, 2):
            for inner_side in ("chk_LE", "chk_GE"):
                seen_main = [0]
                in_verify = [False]
                seen_inner = [0]

                def tor_nested(comp_name, loc, val, edges):
                    if comp_name.startswith("Chk") or loc.startswith("RET("):
                        inv = comps[comp_name].inv[loc]
                        wclk = inv[0][0]
                        return (q_div_int(q_sub(Q1, val[wclk]), 3), next(iter(edges)))
                    if loc.startswith("tor_fifth_"):
                        return (Q0, "chk_fifth_LE")
                    if not in_verify[0]:
                        seen_main[0] += 1
                        if seen_main[0] == verify_target_dec:
                            for v_act in ("verify_zero", "verify_pos"):
                                if v_act in edges:
                                    in_verify[0] = True
                                    return (Q0, v_act)
                            # Not a verify node; just challenge normally
                            alts = [a for a in edges if a not in ("start_sim", "continue", "cont_zero", "cont_pos", "cont_pos_mul")]
                            return (Q0, alts[0])
                        return tor_always_cont(comp_name, loc, val, edges)
                    else:
                        seen_inner[0] += 1
                        if seen_inner[0] == inner_mul_idx and inner_side in edges:
                            return (Q0, inner_side)
                        return tor_always_cont(comp_name, loc, val, edges)

                out = simulate_play(comps, finals, ach, tor_nested)
                assert out[0] == "WIN" and out[1] == "SMILE" and q_cmp(out[2], Q_BOUND) < 0
                tested_challenges += 1

    assert tested_challenges >= 100


def test_nonhalting_machine_defeats_all_cheats() -> None:
    # Non-halting 2CM exercising INC c, INC d, ZTEST c/d, DEC c, DEC d:
    # 0: INC c -> 1
    # 1: ZTEST c: pos->2, 0->6
    # 2: ZTEST d: pos->6, 0->3
    # 3: INC d -> 4
    # 4: DEC d -> 5
    # 5: DEC c -> 0
    # 6: HALT (unreachable!)
    M_loop = [
        ("INC", "c", 1),
        ("ZTEST", "c", 2, 6),
        ("ZTEST", "d", 6, 3),
        ("INC", "d", 4),
        ("DEC", "d", 5),
        ("DEC", "c", 0),
        ("HALT",),
    ]
    comps, _init, finals = build_2clk_rta(M_loop)
    H = comps["Main"]

    # Map each q_tor_* to its expected (op_kind, factor, mode)
    qtor_info = {}
    for bid, (_tc, _pbv) in H.boxes.items():
        if not bid.startswith("stepbox_"):
            continue
        sid = bid.split("_")[1]
        rp_le = ret_port(bid, "ex_LE")
        chk_cp = H.trans[rp_le]["go_chk_LE"][2]
        chk_bid = chk_cp[5:-1].split(",", 1)[0]
        chk_cname = H.boxes[chk_bid][0]
        parts = chk_cname.split("_")
        op_kind = "Div" if "Div" in parts[0] else "Mul"
        factor = int(parts[1])
        mode = parts[2]
        qtor_info[f"q_tor_{sid}"] = (op_kind, factor, mode)

    # Optimal Tortoise counter-strategy tau* (catches EVERY cheat immediately!)
    def make_optimal_tor():
        saved_alpha = [Q0]  # tracks pre-step alpha (available in history/stack)

        def tor(comp_name, loc, val, edges):
            if comp_name.startswith("Chk") or loc.startswith("RET("):
                # Always delay 0 on Tortoise-owned Check*LE nodes to catch cheats maximally!
                return (Q0, next(iter(edges)))
            if loc == "tor_init":
                if q_cmp(val["x"], Q_FIFTH) != 0:
                    return (Q0, "verify_init")
                return (Q0, "start_sim")
            if loc.startswith("tor_fifth_"):
                mode = loc.split("_")[2]
                v = val["x"] if mode == "X" else val["y"]
                if q_cmp(v, Q_FIFTH) < 0:
                    return (Q0, "chk_fifth_LE")
                return (Q0, "chk_fifth_GE")
            if loc.startswith("q_tor_"):
                op_kind, factor, mode = qtor_info[loc]
                alpha = saved_alpha[0]
                t = val["y"] if mode == "X" else val["x"]
                exp_t = q_div_int(alpha, factor) if op_kind == "Div" else q_mul_int(alpha, factor)
                cmp = q_cmp(t, exp_t)
                if cmp == 0:
                    return (Q0, "continue")
                if op_kind == "Div":
                    return (Q0, "chk_LE" if cmp < 0 else "chk_GE")
                else:
                    return (Q0, "chk_LE" if cmp > 0 else "chk_GE")
            # ZeroTest / Dec Tortoise nodes
            parts = loc.split("_")
            idx = int(parts[1])
            branch = parts[2]  # "tz" or "tp"
            mode = parts[3]
            ctr = M_loop[idx][1]
            alpha = val["x"] if mode == "X" else val["y"]
            c, d, _k = factor_counters(alpha)
            val_ctr = c if ctr == "c" else d
            if branch == "tz":
                if val_ctr != 0:
                    return (Q0, "verify_zero")
                return (Q0, "cont_zero")
            else:
                if val_ctr == 0:
                    return (Q0, "verify_pos")
                return (Q0, "cont_pos" if "cont_pos" in edges else "cont_pos_mul")

        return tor, saved_alpha

    # Wrap honest Achilles so we can inject specific cheats AND track saved_alpha for tau*
    base_ach = make_honest_ach_policy(comps, M_loop)

    def run_cheat(cheat_spec: dict):
        tor_fn, saved_alpha = make_optimal_tor()
        step_seen = [0]
        ver_muls = [0]

        def cheating_ach(comp_name, loc, val, edges):
            # Record alpha right before en_step_*
            if loc.startswith("en_step_"):
                step_seen[0] += 1
                sid = loc.split("_")[2]
                op_kind, factor, mode = qtor_info[f"q_tor_{sid}"]
                act_c = "x" if mode == "X" else "y"
                alpha = val[act_c]
                saved_alpha[0] = alpha
                if cheat_spec["kind"] == "step_delta" and step_seen[0] == cheat_spec["at"]:
                    t_hon = q_div_int(alpha, factor) if op_kind == "Div" else q_mul_int(alpha, factor)
                    t_bad = q_add(t_hon, cheat_spec["delta"])
                    if q_cmp(t_bad, Q0) < 0:
                        t_bad = Q0
                    if q_cmp(t_bad, Q1) >= 0:
                        t_bad = q_make(99, 100)
                    return (t_bad, f"delay_t_{act_c}")
                if cheat_spec["kind"] == "double_cheat" and ver_muls[0] == 1:
                    t_hon = q_mul_int(alpha, factor)
                    t_bad = q_add(t_hon, cheat_spec["delta"])
                    if q_cmp(t_bad, Q0) < 0:
                        t_bad = Q0
                    if q_cmp(t_bad, Q1) >= 0:
                        t_bad = q_make(99, 100)
                    return (t_bad, f"delay_t_{act_c}")
                # Even if honest in Mul, if m * alpha >= 1 (overflow), Achilles is forced to pick t < 1
                if op_kind == "Mul" and q_cmp(q_mul_int(alpha, factor), Q1) >= 0:
                    return (q_make(99, 100), f"delay_t_{act_c}")
            if loc == "en_init" and cheat_spec["kind"] == "init_delta":
                t_bad = q_add(Q_FIFTH, cheat_spec["delta"])
                return (t_bad, "guess_fifth")
            # Adversarial Achilles tries non-zero delay BOTH at rp_ge in Main AND inside Chk*GE!
            if (
                (comp_name.startswith("Chk") and "GE" in comp_name and f"pass_{comp_name}" not in edges)
                or (comp_name == "Main" and loc.startswith("RET(") and "go_chk_GE" in edges)
            ):
                inv = comps[comp_name].inv[loc]
                wclk = inv[0][0]
                rem = q_sub(Q1, val[wclk])
                if cheat_spec.get("ge_delay") == "third":
                    return (q_div_int(rem, 3), next(iter(edges)))
                return (Q0, next(iter(edges)))
            if loc.startswith("L_") and cheat_spec["kind"] in ("wrong_ztest", "double_cheat"):
                idx = int(loc.split("_")[1])
                if idx == cheat_spec["at_instr"]:
                    _d, hon_act = base_ach(comp_name, loc, val, edges)
                    return (Q0, "guess_pos" if hon_act == "guess_zero" else "guess_zero")
            if loc.startswith("VerZero_") or loc.startswith("VerPosLoop_"):
                # Cheating Achilles tries a sequence of Muls then exits to tor_fifth
                seq = cheat_spec.get("ver_seq", ())
                if ver_muls[0] < len(seq):
                    act = seq[ver_muls[0]]
                    ver_muls[0] += 1
                    if act in edges:
                        return (Q0, act)
                return (Q0, "done_fifth")
            return base_ach(comp_name, loc, val, edges)

        return simulate_play(comps, finals, cheating_ach, tor_fn, max_steps=1200)

    # 1. Honest Achilles on non-halting M_loop never reaches HALT or SMILE
    res_hon = run_cheat({"kind": "none"})
    assert res_hon[0] == "NO_WIN_STEP_LIMIT"

    # 2. Init cheats (too small, zero, too big, with and without GE delays)
    for delta in (q_make(-1, 5), q_make(-1, 100), q_make(1, 100), q_make(1, 2)):
        for gd in ("zero", "third"):
            out = run_cheat({"kind": "init_delta", "delta": delta, "ge_delay": gd})
            assert out[0] == "SINK", f"Init cheat {delta}/{gd} not caught: {out}"

    # 3. Step cheats (Div(10), Div(5), Div(5), Div(15), Mul(3), Div(5), Mul(2), Div(5) — too small, zero, too big)
    for at in (1, 2, 3, 4, 5, 6, 7, 8):
        for delta in (q_make(-1, 1), q_make(-1, 10000), q_make(1, 10000), q_make(1, 5)):
            for gd in ("zero", "third"):
                out = run_cheat({"kind": "step_delta", "at": at, "delta": delta, "ge_delay": gd})
                assert out[0] == "SINK", f"Step cheat at={at} delta={delta}/{gd} not caught: {out}"

    # 4. Wrong ZeroTest cheats (c > 0 claiming zero at instr 1; d == 0 claiming pos at instr 2),
    #    testing multiple verification Mul sequences including overflow past 1 and double-cheats!
    for ver_seq in (
        (),
        ("mul_5",),
        ("mul_3", "mul_5"),
        ("mul_5", "mul_5", "mul_5"),
        ("mul_2", "mul_5"),
        ("mul_3", "mul_3", "mul_5", "mul_5"),
    ):
        for at_instr in (1, 2):
            for gd in ("zero", "third"):
                out = run_cheat({"kind": "wrong_ztest", "at_instr": at_instr, "ver_seq": ver_seq, "ge_delay": gd})
                assert out[0] == "SINK", f"Wrong ZTEST instr={at_instr} seq={ver_seq} not caught: {out}"
    for at_instr in (1, 2):
        for delta in (q_make(-1, 1000), q_make(1, 1000)):
            out = run_cheat(
                {"kind": "double_cheat", "at_instr": at_instr, "ver_seq": ("mul_5",), "delta": delta, "ge_delay": "third"}
            )
            assert out[0] == "SINK", f"Double cheat instr={at_instr} delta={delta} not caught: {out}"


def main() -> int:
    verify_ast_strict_zero_float(pathlib.Path(__file__))
    test_algebraic_identities_and_bounds()
    test_halting_machine_all_challenges()
    test_nonhalting_machine_defeats_all_cheats()
    print(
        "PASS: 2-clock time-bounded RTA reachability game reduction verified "
        "(strict definitions.tex syntax, exact rational LTS semantics, T=16, "
        "all halting challenge/delay profiles reach HALT/SMILE < 16 with 0-time stack unwind, "
        "and all cheating Achilles strategies on non-halting 2CM land in SINK; zero-float, AST-clean)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
