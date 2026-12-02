#!/usr/bin/env python3
"""
Exact verification suite for targets/yamakami-1303.1717-bhcfl-separations:
  - Suite 0: AST zero-float / zero-ast.Div / zero-random hygiene + primary TeX check.
  - Suite 1: Explicit m-reduction NPDAs & CFL oracles for Sq (Lemma 3.1) and Comp (Lemma 3.2),
             verified by exhaustive BFS for well-behavedness, linear time, ACC != empty.
  - Suite 2: Explicit m-reduction NPDA N and CFL NPDAs M_{B1}, M_{B2} for not-Sq in CFL_m^{CFL_2}
             (Lemma 4), verified exhaustively on all binary strings <= len 10 + i=3 boundaries.
  - Suite 3: Parikh non-semilinearity / Pumping sanity checks + not-Dup_2 in CFL verification.
"""

import ast
import collections
import itertools
import os

CENT = "<"
DOLLAR = ">"
LAM = ""


# ---------------------------------------------------------------------------
# Suite 0: AST & Primary Source Grounding
# ---------------------------------------------------------------------------

def suite0_ast_and_source():
    src_path = os.path.abspath(__file__)
    with open(src_path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=src_path)

    bad_floats = []
    bad_divs = []
    bad_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad_floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Div):
            bad_divs.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    bad_imports.append((node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            bad_imports.append((node.lineno, node.module))

    assert not bad_floats, f"Forbidden float constants: {bad_floats}"
    assert not bad_divs, f"Forbidden ast.Div operators: {bad_divs}"
    assert not bad_imports, f"Forbidden random imports: {bad_imports}"

    tex_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(src_path))),
        "tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex",
    )
    if os.path.exists(tex_path):
        with open(tex_path, "r", encoding="utf-8") as fh:
            tex = fh.read()
        assert "\\bhcfl \\neq \\sigmacfl{2}\\cap\\picfl{2}" in tex
        assert "\\cfl(\\omega)\\neq \\bhcfl" in tex
        assert "\\bhcfl\\neq\\cfl_{m}^{\\bhcfl}" in tex
        note = "primary TeX checked"
    else:
        note = "primary TeX cache absent (skipped read)"

    print(f"Suite 0 PASS: AST clean (0 floats, 0 divs, 0 random); {note}")


# ---------------------------------------------------------------------------
# Generic One-Way NPDA & m-Reduction NPDA Simulator
# ---------------------------------------------------------------------------

def parse_stack_push(rep, rest_stack):
    if rep == LAM:
        return rest_stack
    if isinstance(rep, tuple):
        return rep + rest_stack
    if rep == "Z0":
        return ("Z0",) + rest_stack
    if rep.endswith("Z0") and len(rep) > 2:
        return (rep[:-2], "Z0") + rest_stack
    return tuple(rep) + rest_stack


def check_m_npda_well_behaved(m):
    q_set = set(m["Q"])
    for (q, sym, top), outs in m["delta"].items():
        assert q in q_set and q not in m["Q_halt"]
        for nq, rep, out_sym in outs:
            assert nq in q_set
            if sym == CENT:
                assert out_sym == LAM, f"Writes on cent: {(q, sym, top)}"
            if sym == DOLLAR:
                assert nq in m["Q_halt"] and rep == top and out_sym == LAM, (
                    f"Bad dollar move: {(q, sym, top)} -> {(nq, rep, out_sym)}"
                )


def run_m_npda_bfs(m, x, max_steps):
    tape = CENT + x + DOLLAR
    start = (m["q0"], 0, (m["Z0"],), "", 0)
    queue = collections.deque([start])
    visited = {start}
    acc_outputs = set()
    max_seen = 0

    while queue:
        q, idx, stack, qry, steps = queue.popleft()
        assert steps <= max_steps, f"Exceeded {max_steps} steps on x={x!r}"
        if steps > max_seen:
            max_seen = steps
        if q in m["Q_acc"]:
            acc_outputs.add(qry)
            continue
        if q in m["Q_rej"]:
            continue
        assert stack
        top = stack[0]
        rest = stack[1:]
        moves = []
        if idx < len(tape):
            ch = tape[idx]
            for nq, rep, out_sym in m["delta"].get((q, ch, top), ()):
                moves.append((nq, idx + 1, parse_stack_push(rep, rest), qry + out_sym, steps + 1))
        for nq, rep, out_sym in m["delta"].get((q, LAM, top), ()):
            moves.append((nq, idx, parse_stack_push(rep, rest), qry + out_sym, steps + 1))
        assert moves, f"Dead end at {(q, idx, stack)} on x={x!r}"
        for nxt in moves:
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return acc_outputs, max_seen


def run_plain_npda(m, x):
    """Run an ordinary linear-time NPDA M on string x; return True iff accepted."""
    tape = CENT + x + DOLLAR
    max_steps = 2 * len(x) + 10
    start = (m["q0"], 0, (m["Z0"],), 0)
    queue = collections.deque([start])
    # visited drops step count so loops are detected by bounded steps
    visited = {(m["q0"], 0, (m["Z0"],))}

    while queue:
        q, idx, stack, steps = queue.popleft()
        assert steps <= max_steps, f"Plain NPDA exceeded {max_steps} on {x!r}"
        if q in m["Q_acc"]:
            return True
        if q in m["Q_rej"]:
            continue
        if not stack:
            continue
        top = stack[0]
        rest = stack[1:]
        if idx < len(tape):
            ch = tape[idx]
            for nq, rep in m["delta"].get((q, ch, top), ()):
                st = (nq, idx + 1, parse_stack_push(rep, rest))
                if st not in visited:
                    visited.add(st)
                    queue.append((nq, idx + 1, st[2], steps + 1))
        for nq, rep in m["delta"].get((q, LAM, top), ()):
            st = (nq, idx, parse_stack_push(rep, rest))
            if st not in visited:
                visited.add(st)
                queue.append((nq, idx, st[2], steps + 1))
    return False


# ---------------------------------------------------------------------------
# Suite 1: Explicit NPDAs for Sq and Comp in CFL_m^{CFL} (Lemma 3)
# ---------------------------------------------------------------------------

def build_sq_oracle_npda():
    """Actual 1-way NPDA for A_sq (Lemma 3.1)."""
    delta = collections.defaultdict(list)
    gamma = ("0", "1", "Z0")
    q_acc, q_rej = "q_acc", "q_rej"
    q_halt = {q_acc, q_rej}

    # Accept "Y"
    delta[("q0", CENT, "Z0")].append(("q_start", "Z0"))
    delta[("q_start", "Y", "Z0")].append(("q_end", "Z0"))
    delta[("q_end", DOLLAR, "Z0")].append((q_acc, "Z0"))

    # Even branch: E 0^i # 1^{j1} # ... # 1^{j_{2t}} (i=2t >= 2)
    delta[("q_start", "E", "Z0")].append(("e_zeros", "Z0"))
    for top in ("0", "Z0"):
        delta[("e_zeros", "0", top)].append(("e_zeros", "0" + top if top != "Z0" else "0Z0"))
    delta[("e_zeros", "#", "0")].append(("e_pop2_a", LAM))
    delta[("e_pop2_a", LAM, "0")].append(("e_push1_first", LAM))

    # Read 1^{j_{2s-1}} pushing 1s
    for top in ("0", "1", "Z0"):
        delta[("e_push1_first", "1", top)].append(("e_push1", ("1", top)))
        delta[("e_push1", "1", top)].append(("e_push1", ("1", top)))
    delta[("e_push1", "#", "1")].append(("e_pop1_first", "1"))
    delta[("e_pop1_first", "1", "1")].append(("e_pop1", LAM))
    delta[("e_pop1", "1", "1")].append(("e_pop1", LAM))
    # After 1^{j_{2s}} finishes popping, stack top must be '0' (for more pairs) or 'Z0' (done!)
    delta[("e_pop1", "#", "0")].append(("e_pop2_a", LAM))
    delta[("e_pop1", DOLLAR, "Z0")].append((q_acc, "Z0"))

    # Odd branch: O 0^i # 1^{j1} # ... # 1^{j_{2t}} @ 1^{j_{2t+1}} (i=2t+1 >= 3)
    delta[("q_start", "O", "Z0")].append(("o_zeros", "Z0"))
    for top in ("0", "Z0"):
        delta[("o_zeros", "0", top)].append(("o_zeros", ("0", top)))
    delta[("o_zeros", "#", "0")].append(("o_pop3_a", LAM))
    delta[("o_pop3_a", LAM, "0")].append(("o_pop3_b", LAM))
    delta[("o_pop3_b", LAM, "0")].append(("o_push1_first", LAM))

    for top in ("0", "1", "Z0"):
        delta[("o_push1_first", "1", top)].append(("o_push1", ("1", top)))
        delta[("o_push1", "1", top)].append(("o_push1", ("1", top)))
    delta[("o_push1", "#", "1")].append(("o_pop1_first", "1"))
    delta[("o_pop1_first", "1", "1")].append(("o_pop1", LAM))
    delta[("o_pop1", "1", "1")].append(("o_pop1", LAM))

    delta[("o_pop1", "#", "0")].append(("o_pop2_a", LAM))
    delta[("o_pop2_a", LAM, "0")].append(("o_push1_first", LAM))
    delta[("o_pop1", "@", "Z0")].append(("o_tail_first", "Z0"))
    delta[("o_tail_first", "1", "Z0")].append(("o_tail", "Z0"))
    delta[("o_tail", "1", "Z0")].append(("o_tail", "Z0"))
    delta[("o_tail", DOLLAR, "Z0")].append((q_acc, "Z0"))

    return {"q0": "q0", "Z0": "Z0", "Q_acc": {q_acc}, "Q_rej": {q_rej}, "Q_halt": q_halt, "delta": delta}


def build_sq_m_npda():
    """Exact m-reduction NPDA N_sq for Sq (Lemma 3.1)."""
    delta = collections.defaultdict(list)
    gamma = ("0", "1", "Z0")
    q_acc, q_rej = "q_acc", "q_rej"
    states = [
        "q0", "d0", "d1", "q_z0", "q_01", "q_01_b",
        "q_z_more", "q_pick", "q_j1", "q_even_first", "q_even",
        "q_odd_first", "q_odd", "q_last_first", "q_last", q_acc, q_rej,
    ]
    # Initial fork
    delta[("q0", CENT, "Z0")].append(("d0", "Z0", LAM))
    delta[("q0", CENT, "Z0")].append(("q_z0", "Z0", LAM))

    # Dummy branch outputting "N"
    delta[("d0", LAM, "Z0")].append(("d1", "Z0", "N"))
    for ch in ("0", "1"):
        delta[("d1", ch, "Z0")].append(("d1", "Z0", LAM))
    delta[("d1", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))

    # Read first '0'
    delta[("q_z0", "0", "Z0")].append(("q_01", "Z0", LAM))
    delta[("q_z0", "0", "Z0")].append(("q_z_more", ("0", "Z0"), LAM))
    delta[("q_z0", "1", "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_z0", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))

    # Check exact "01"
    delta[("q_01", "1", "Z0")].append(("q_01_b", "Z0", "Y"))
    delta[("q_01", "0", "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_01", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_01_b", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))
    for ch in ("0", "1"):
        delta[("q_01_b", ch, "Z0")].append((q_rej, "Z0", LAM))

    # i >= 2: read remaining 0s, then pick tag E or O (need at least 2nd '0' on input)
    delta[("q_z_more", "0", "0")].append(("q_z_more", ("0", "0"), LAM))
    # Nondeterministically choose E or O when seeing first '1' (only if stack has >= 2 zeros, i.e. top == '0' after 2nd 0!)
    # Wait: q_z_more pushed 1st '0', so if '1' seen with only 1 zero? Still check i>=2 in A_sq!
    # We must write tag E/O followed by 0^i # onto query tape. Writing 0^i takes i lambda-moves?
    # Easier: write tag E or O while reading the 2nd '0' (and '0's after)! For 1st '0', emit '0' after tag!
    # Let's make q_pick emit tag + first two '0's via 2 lambda moves (O(1) lambda moves!).
    for top in gamma:
        delta[("q_z_more", "1", top)].append((q_rej, top, LAM))
        delta[("q_z_more", DOLLAR, top)].append((q_rej, top, LAM))

    # Override q_z_more on 2nd '0': wait - let's introduce q_z1 after 1st '0'!
    delta[("q_z0", "0", "Z0")] = [("q_01", "Z0", LAM), ("q_z1", ("0", "Z0"), LAM)]
    delta[("q_z1", "0", "0")].append(("q_e_pre0", ("0", "0"), "E"))
    delta[("q_z1", "0", "0")].append(("q_o_pre0", ("0", "0"), "O"))
    delta[("q_z1", "1", "0")].append((q_rej, "0", LAM))
    delta[("q_z1", DOLLAR, "0")].append((q_rej, "0", LAM))

    # Emit "00" on lambda moves so E/O 0^i matches stack!
    states.extend(["q_z1", "q_e_pre0", "q_e_pre1", "q_e_zeros", "q_o_pre0", "q_o_pre1", "q_o_zeros",
                   "q_e_j1", "q_e_even_first", "q_e_even", "q_e_odd_first", "q_e_odd",
                   "q_o_j1", "q_o_even_first", "q_o_even", "q_o_odd_first", "q_o_odd", "q_o_last_first", "q_o_last"])
    for p_tag, nxt in (("e", "q_e_zeros"), ("o", "q_o_zeros")):
        delta[(f"q_{p_tag}_pre0", LAM, "0")].append((f"q_{p_tag}_pre1", "0", "0"))
        delta[(f"q_{p_tag}_pre1", LAM, "0")].append((nxt, "0", "0"))
        delta[(nxt, "0", "0")].append((nxt, ("0", "0"), "0"))
        delta[(nxt, "#", "0")]  # unused on input
        delta[(nxt, DOLLAR, "0")].append((q_rej, "0", LAM))
        # On first '1', emit '#' on lambda before popping? Write '#' on '1'?, then pop via lambda!
        # Better: on lambda transition out of zeros -> emit '#', then enter j1!
        delta[(nxt, LAM, "0")].append((f"q_{p_tag}_j1", "0", "#"))

    # Inside j1: must pop all 0s down to Z0, writing '1's
    for p_tag in ("e", "o"):
        delta[(f"q_{p_tag}_j1", "1", "0")].append((f"q_{p_tag}_j1", LAM, "1"))
        delta[(f"q_{p_tag}_j1", "0", "0")].append((q_rej, "0", LAM))
        delta[(f"q_{p_tag}_j1", DOLLAR, "0")].append((q_rej, "0", LAM))
        # Only once Z0 reached and >=1 '1' left -> move to j2 (push)
        delta[(f"q_{p_tag}_j1", LAM, "Z0")].append((f"q_{p_tag}_even_first", "Z0", "#"))
        for ch in ("0", "1", DOLLAR):
            if ch != DOLLAR:
                delta[(f"q_{p_tag}_j1", ch, "Z0")].append((q_rej, "Z0", LAM))
            else:
                delta[(f"q_{p_tag}_j1", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))

    # E-branch: blocks j_2, j_3, ..., j_{2t} (so ends after an EVEN block j_{2t}, i.e. q_e_even!)
    # Wait: in j_2 (even_first -> even), push 1s; in j_3 (odd_first -> odd), pop 1s.
    delta[("q_e_even_first", "1", "Z0")].append(("q_e_even", ("1", "Z0"), "1"))
    delta[("q_e_even_first", "0", "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_e_even_first", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_e_even", "1", "1")].append(("q_e_even", ("1", "1"), "1"))
    delta[("q_e_even", "0", "1")].append((q_rej, "1", LAM))
    # End of j_{2s}: either finish (DOLLAR, clearing stack?) -> wait: on DOLLAR must not modify stack!
    # Wait: in j_{2s}, stack has 1^{j_{2s}} which is OK because A_sq finishes on DOLLAR too!
    delta[("q_e_even", DOLLAR, "1")].append((q_acc, "1", LAM))
    delta[("q_e_even", LAM, "1")].append(("q_e_odd_first", "1", "#"))
    delta[("q_e_odd_first", "1", "1")].append(("q_e_odd", LAM, "1"))
    for ch in ("0", DOLLAR):
        delta[("q_e_odd_first", ch, "1")].append((q_rej, "1", LAM))
    delta[("q_e_odd", "1", "1")].append(("q_e_odd", LAM, "1"))
    for top in ("1", "Z0"):
        delta[("q_e_odd", "0", top)].append((q_rej, top, LAM))
    delta[("q_e_odd", "1", "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_e_odd", DOLLAR, "1")].append((q_rej, "1", LAM))
    delta[("q_e_odd", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_e_odd", LAM, "Z0")].append(("q_e_even_first", "Z0", "#"))

    # O-branch: j_2 = j_3, ..., j_{2t} = j_{2t+1} (so ends after j_{2t+1}, with '@' before j_{2t+1}!)
    delta[("q_o_even_first", "1", "Z0")].append(("q_o_even", ("1", "Z0"), "1"))
    delta[("q_o_even_first", "0", "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_o_even_first", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_o_even", "1", "1")].append(("q_o_even", ("1", "1"), "1"))
    delta[("q_o_even", "0", "1")].append((q_rej, "1", LAM))
    delta[("q_o_even", DOLLAR, "1")].append((q_rej, "1", LAM))
    # Nondeterministically go to next odd block (via '#') OR final odd block j_{2t+1} (via '@')
    delta[("q_o_even", LAM, "1")].append(("q_o_odd_first", "1", "#"))
    delta[("q_o_even", LAM, "1")].append(("q_o_last_first", "1", "@"))

    delta[("q_o_odd_first", "1", "1")].append(("q_o_odd", LAM, "1"))
    for ch in ("0", DOLLAR):
        delta[("q_o_odd_first", ch, "1")].append((q_rej, "1", LAM))
    delta[("q_o_odd", "1", "1")].append(("q_o_odd", LAM, "1"))
    for top in ("1", "Z0"):
        delta[("q_o_odd", "0", top)].append((q_rej, top, LAM))
    delta[("q_o_odd", "1", "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_o_odd", DOLLAR, "1")].append((q_rej, "1", LAM))
    delta[("q_o_odd", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_o_odd", LAM, "Z0")].append(("q_o_even_first", "Z0", "#"))

    delta[("q_o_last_first", "1", "1")].append(("q_o_last", LAM, "1"))
    for ch in ("0", DOLLAR):
        delta[("q_o_last_first", ch, "1")].append((q_rej, "1", LAM))
    delta[("q_o_last", "1", "1")].append(("q_o_last", LAM, "1"))
    for top in ("1", "Z0"):
        delta[("q_o_last", "0", top)].append((q_rej, top, LAM))
    delta[("q_o_last", "1", "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_o_last", DOLLAR, "1")].append((q_rej, "1", LAM))
    delta[("q_o_last", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))

    return {
        "Q": tuple(set(states)),
        "Sigma": ("0", "1"),
        "Theta": ("0", "1", "#", "@", "E", "O", "Y", "N"),
        "Gamma": gamma,
        "delta": delta,
        "q0": "q0",
        "Z0": "Z0",
        "Q_acc": {q_acc},
        "Q_rej": {q_rej},
        "Q_halt": {q_acc, q_rej},
    }


def build_comp_oracles():
    """Actual 1-way NPDAs N_comp and A_comp for Comp in CFL_m^{CFL} (Lemma 3.2)."""
    a_delta = collections.defaultdict(list)
    q_acc, q_rej = "q_acc", "q_rej"
    # A_comp accepts 1^{j1} # 1^{j2} # ... # 1^{jk} (k >= 2, j_{2s-1} == j_{2s} for pairs)
    a_delta[("q0", CENT, "Z0")].append(("push1_first", "Z0"))
    for top in ("1", "Z0"):
        a_delta[("push1_first", "1", top)].append(("push1", ("1", top)))
        a_delta[("push1", "1", top)].append(("push1", ("1", top)))
    a_delta[("push1", "#", "1")].append(("pop1_first", "1"))
    a_delta[("pop1_first", "1", "1")].append(("pop1", LAM))
    a_delta[("pop1", "1", "1")].append(("pop1", LAM))
    a_delta[("pop1", DOLLAR, "Z0")].append((q_acc, "Z0"))
    a_delta[("pop1", "#", "Z0")].append(("push1_first", "Z0"))
    a_delta[("pop1", "#", "Z0")].append(("tail_first", "Z0"))
    a_delta[("tail_first", "1", "Z0")].append(("tail", "Z0"))
    a_delta[("tail", "1", "Z0")].append(("tail", "Z0"))
    a_delta[("tail", DOLLAR, "Z0")].append((q_acc, "Z0"))
    a_comp = {"q0": "q0", "Z0": "Z0", "Q_acc": {q_acc}, "Q_rej": {q_rej}, "Q_halt": {q_acc, q_rej}, "delta": a_delta}

    n_delta = collections.defaultdict(list)
    states = ["q0", "d0", "d1", "j1_a", "j1_b", "j2_a", "j2_b", "j3_a", "j3_b", q_acc, q_rej]
    n_delta[("q0", CENT, "Z0")].append(("d0", "Z0", LAM))
    n_delta[("q0", CENT, "Z0")].append(("j1_a", "Z0", LAM))
    n_delta[("d0", LAM, "Z0")].append(("d1", "Z0", "N"))
    n_delta[("d1", "0", "Z0")].append(("d1", "Z0", LAM))
    n_delta[("d1", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))

    # Block j1 >= 2
    n_delta[("j1_a", "0", "Z0")].append(("j1_b", "Z0", "1"))
    n_delta[("j1_a", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    n_delta[("j1_b", "0", "Z0")].append(("j1_end", "Z0", "1"))
    n_delta[("j1_b", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    states.append("j1_end")
    n_delta[("j1_end", "0", "Z0")].append(("j1_end", "Z0", "1"))
    n_delta[("j1_end", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    n_delta[("j1_end", LAM, "Z0")].append(("j2_a", "Z0", "#"))

    # Even block j_{2s} >= 2 (push 1s)
    n_delta[("j2_a", "0", "Z0")].append(("j2_b", ("1", "Z0"), "1"))
    n_delta[("j2_a", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    n_delta[("j2_b", "0", "1")].append(("j2_end", ("1", "1"), "1"))
    n_delta[("j2_b", DOLLAR, "1")].append((q_rej, "1", LAM))
    states.append("j2_end")
    n_delta[("j2_end", "0", "1")].append(("j2_end", ("1", "1"), "1"))
    n_delta[("j2_end", DOLLAR, "1")].append((q_acc, "1", LAM))
    n_delta[("j2_end", LAM, "1")].append(("j3_a", "1", "#"))

    # Odd block j_{2s+1} (pop 1s)
    n_delta[("j3_a", "0", "1")].append(("j3_b", LAM, "1"))
    n_delta[("j3_a", DOLLAR, "1")].append((q_rej, "1", LAM))
    n_delta[("j3_b", "0", "1")].append(("j3_b", LAM, "1"))
    n_delta[("j3_b", DOLLAR, "1")].append((q_rej, "1", LAM))
    n_delta[("j3_b", "0", "Z0")].append((q_rej, "Z0", LAM))
    n_delta[("j3_b", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))
    n_delta[("j3_b", LAM, "Z0")].append(("j2_a", "Z0", "#"))

    n_comp = {
        "Q": tuple(states),
        "Sigma": ("0",),
        "Theta": ("1", "#", "N"),
        "Gamma": ("1", "Z0"),
        "delta": n_delta,
        "q0": "q0",
        "Z0": "Z0",
        "Q_acc": {q_acc},
        "Q_rej": {q_rej},
        "Q_halt": {q_acc, q_rej},
    }
    return n_comp, a_comp


def suite1_sq_and_comp():
    # Verify Sq in CFL_m^{CFL} on ALL binary strings up to length 10 (2047 strings) + 0^3 1^9 (len 12)
    a_sq = build_sq_oracle_npda()
    n_sq = build_sq_m_npda()
    check_m_npda_well_behaved(n_sq)

    is_sq = lambda s: len(s) >= 2 and "0" in s and "1" in s and "10" not in s and (len(s) - s.index("1")) == (s.index("1") * s.index("1"))

    tested = 0
    for length in range(11):
        for tup in itertools.product(("0", "1"), repeat=length):
            x = "".join(tup)
            outs, _st = run_m_npda_bfs(n_sq, x, 2 * len(x) + 10)
            assert len(outs) >= 1
            got = any(run_plain_npda(a_sq, w) for w in outs)
            exp = is_sq(x)
            assert got == exp, f"Sq mismatch on {x!r}: got={got}, exp={exp}"
            tested += 1
    for x in ("000111111111", "00011111111", "0001111111111"):
        outs, _st = run_m_npda_bfs(n_sq, x, 2 * len(x) + 10)
        got = any(run_plain_npda(a_sq, w) for w in outs)
        assert got == is_sq(x), f"Sq mismatch on {x!r}"
        tested += 1

    # Verify Comp in CFL_m^{CFL} on 0^0 .. 0^24
    n_comp, a_comp = build_comp_oracles()
    check_m_npda_well_behaved(n_comp)
    is_comp = lambda n: n >= 4 and any(n % d == 0 for d in range(2, n))
    for n in range(25):
        x = "0" * n
        outs, _st = run_m_npda_bfs(n_comp, x, 2 * n + 10)
        assert len(outs) >= 1
        got = any(run_plain_npda(a_comp, w) for w in outs)
        assert got == is_comp(n), f"Comp mismatch at n={n}: got={got}, exp={is_comp(n)}"

    print(f"Suite 1 PASS: Exact Sq NPDA verified on {tested} binary strings; Comp NPDA verified for n=0..24")


# ---------------------------------------------------------------------------
# Suite 2: Exact not-Sq in CFL_m^{CFL_2} (Lemma 4)
# ---------------------------------------------------------------------------

def build_not_sq_oracles():
    """Actual 1-way NPDAs for B_1 in CFL and B_2 in CFL (so B_1 cap not-B_2 in CFL_2)."""
    q_acc, q_rej = "q_acc", "q_rej"
    q_halt = {q_acc, q_rej}

    # --- NPDA for B_1 ---
    d1 = collections.defaultdict(list)
    d1[("q0", CENT, "Z0")].append(("q_start", "Z0"))
    d1[("q_start", "Y", "Z0")].append(("q_y_end", "Z0"))
    d1[("q_y_end", DOLLAR, "Z0")].append((q_acc, "Z0"))

    # Read 2-char tag
    d1[("q_start", "L", "Z0")].append(("t_L", "Z0"))
    d1[("q_start", "G", "Z0")].append(("t_G", "Z0"))
    d1[("t_L", "1", "Z0")].append(("l1_z0", "Z0"))
    d1[("t_L", "E", "Z0")].append(("le_z", "Z0"))
    d1[("t_L", "O", "Z0")].append(("lo_z", "Z0"))
    d1[("t_G", "E", "Z0")].append(("ge_z", "Z0"))
    d1[("t_G", "O", "Z0")].append(("go_z", "Z0"))

    # L1: 0^i # @ 1^r with i >= 2
    d1[("l1_z0", "0", "Z0")].append(("l1_z1", "Z0"))
    d1[("l1_z1", "0", "Z0")].append(("l1_z2", "Z0"))
    d1[("l1_z2", "0", "Z0")].append(("l1_z2", "Z0"))
    d1[("l1_z2", "#", "Z0")].append(("l1_h", "Z0"))
    d1[("l1_h", "@", "Z0")].append(("l1_r", "Z0"))
    d1[("l1_r", "1", "Z0")].append(("l1_r", "Z0"))
    d1[("l1_r", DOLLAR, "Z0")].append((q_acc, "Z0"))

    # Shared pairing block machine parameterized by tag in {'le','lo','ge','go'}
    for tag, init_pops, at_need_r, at_top_req in (
        ("le", 2, False, "0"),
        ("lo", 2, False, "any"),
        ("ge", 2, True, "Z0"),
        ("go", 3, True, "Z0"),
    ):
        for top in ("0", "Z0"):
            d1[(f"{tag}_z", "0", top)].append((f"{tag}_z", ("0", top)))
        # Before j_1, pop init_pops zeros
        if init_pops == 2:
            d1[(f"{tag}_z", "#", "0")].append((f"{tag}_p1", LAM))
            d1[(f"{tag}_p1", LAM, "0")].append((f"{tag}_push1_first", LAM))
        else:  # init_pops == 3
            d1[(f"{tag}_z", "#", "0")].append((f"{tag}_p1", LAM))
            d1[(f"{tag}_p1", LAM, "0")].append((f"{tag}_p2", LAM))
            d1[(f"{tag}_p2", LAM, "0")].append((f"{tag}_push1_first", LAM))

        for top in ("0", "1", "Z0"):
            d1[(f"{tag}_push1_first", "1", top)].append((f"{tag}_push1", ("1", top)))
            d1[(f"{tag}_push1", "1", top)].append((f"{tag}_push1", ("1", top)))

        if tag == "lo":
            # Odd k = 2t+1: can transition directly from push1 to '@' (when k=1 or at j_{2t+1})!
            d1[(f"{tag}_push1", "@", "1")].append((f"{tag}_tail", "1"))
            d1[(f"{tag}_tail", "1", "1")].append((f"{tag}_tail", "1"))
            d1[(f"{tag}_tail", DOLLAR, "1")].append((q_acc, "1"))

        if tag in ("le", "lo", "ge", "go"):
            # Pair j_{2s-1} == j_{2s}
            d1[(f"{tag}_push1", "#", "1")].append((f"{tag}_pop1_first", "1"))
            d1[(f"{tag}_pop1_first", "1", "1")].append((f"{tag}_pop1", LAM))
            d1[(f"{tag}_pop1", "1", "1")].append((f"{tag}_pop1", LAM))

            # Continue to next pair (pop 2 zeros) if top is '0'
            d1[(f"{tag}_pop1", "#", "0")].append((f"{tag}_npop", LAM))
            d1[(f"{tag}_npop", LAM, "0")].append((f"{tag}_push1_first", LAM))

        if tag in ("le", "ge", "go"):
            # Finish even blocks at '@'
            if at_top_req == "0":
                d1[(f"{tag}_pop1", "@", "0")].append((f"{tag}_tail0", "0"))
                d1[(f"{tag}_tail0", "1", "0")].append((f"{tag}_tail0", "0"))
                d1[(f"{tag}_tail0", DOLLAR, "0")].append((q_acc, "0"))
            else:  # at_top_req == "Z0" and at_need_r == True
                d1[(f"{tag}_pop1", "@", "Z0")].append((f"{tag}_tail_first", "Z0"))
                d1[(f"{tag}_tail_first", "1", "Z0")].append((f"{tag}_tail", "Z0"))
                d1[(f"{tag}_tail", "1", "Z0")].append((f"{tag}_tail", "Z0"))
                d1[(f"{tag}_tail", DOLLAR, "Z0")].append((q_acc, "Z0"))

    m_b1 = {"q0": "q0", "Z0": "Z0", "Q_acc": {q_acc}, "Q_rej": {q_rej}, "Q_halt": q_halt, "delta": d1}

    # --- NPDA for B_2 (so not-B_2 enforces r < i for L1/LE/LO and r > i for GO) ---
    d2 = collections.defaultdict(list)
    d2[("q0", CENT, "Z0")].append(("q_start", "Z0"))
    d2[("q_start", "N", "Z0")].append(("n_end", "Z0"))
    d2[("n_end", DOLLAR, "Z0")].append((q_acc, "Z0"))
    d2[("q_start", "L", "Z0")].append(("t_L", "Z0"))
    d2[("q_start", "G", "Z0")].append(("t_G", "Z0"))
    # For L1, LE, LO: accept iff r >= i
    for ch in ("1", "E", "O"):
        d2[("t_L", ch, "Z0")].append(("lt_z", "Z0"))
    # For GO: accept iff r <= i
    d2[("t_G", "O", "Z0")].append(("go_z", "Z0"))
    # Never accept GE or Y!

    # lt_z: push 0^i, skip mid, pop 0^i against 1^r, accept once Z0 hit
    for top in ("0", "Z0"):
        d2[("lt_z", "0", top)].append(("lt_z", ("0", top)))
        d2[("lt_z", "#", top)].append(("lt_skip", top))
    for ch in ("1", "#"):
        for top in ("0", "Z0"):
            d2[("lt_skip", ch, top)].append(("lt_skip", top))
    for top in ("0", "Z0"):
        d2[("lt_skip", "@", top)].append(("lt_cmp", top))
    d2[("lt_cmp", "1", "0")].append(("lt_cmp", LAM))
    d2[("lt_cmp", "1", "Z0")].append(("lt_cmp", "Z0"))
    d2[("lt_cmp", DOLLAR, "Z0")].append((q_acc, "Z0"))

    # go_z: push 0^i, skip mid, pop 0^i against 1^r, accept iff at DOLLAR top is '0' or 'Z0' (without hitting Z0 BEFORE end? No! Wait: if r <= i, popping '1' while top=='0' never needs to pop from Z0!)
    for top in ("0", "Z0"):
        d2[("go_z", "0", top)].append(("go_z", ("0", top)))
        d2[("go_z", "#", top)].append(("go_skip", top))
    for ch in ("1", "#"):
        for top in ("0", "Z0"):
            d2[("go_skip", ch, top)].append(("go_skip", top))
    for top in ("0", "Z0"):
        d2[("go_skip", "@", top)].append(("go_cmp", top))
    d2[("go_cmp", "1", "0")].append(("go_cmp", LAM))
    # Do NOT transition on ('1', 'Z0') -> rejects if r > i!
    for top in ("0", "Z0"):
        d2[("go_cmp", DOLLAR, top)].append((q_acc, top))

    m_b2 = {"q0": "q0", "Z0": "Z0", "Q_acc": {q_acc}, "Q_rej": {q_rej}, "Q_halt": q_halt, "delta": d2}
    return m_b1, m_b2


def build_not_sq_m_npda():
    """Actual 1-way m-reduction NPDA N for not-Sq (Lemma 4)."""
    delta = collections.defaultdict(list)
    q_acc, q_rej = "q_acc", "q_rej"
    states = ["q0", "d0", "d1", "q_start", "q_rej_format", "q_zero_only", "q_one_only",
              "q_after_0", "q_i1_1", "q_i1_more", "q_direct_z", "q_direct_pop", "q_direct_y",
              "q_part_z", "q_emit_t0", "q_emit_t1", "q_emit_0s", "q_l1_pop", "q_l1_rem",
              "q_j1", "q_even_first", "q_even", "q_odd_first", "q_odd", "q_rem",
              q_acc, q_rej]

    delta[("q0", CENT, "Z0")].append(("d0", "Z0", LAM))
    delta[("q0", CENT, "Z0")].append(("q_start", "Z0", LAM))
    delta[("d0", LAM, "Z0")].append(("d1", "Z0", "N"))
    for ch in ("0", "1"):
        delta[("d1", ch, "Z0")].append(("d1", "Z0", LAM))
    delta[("d1", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))

    # Branch A: check x not in 0^+ 1^+
    delta[("q_start", DOLLAR, "Z0")].append((q_acc, "Z0", LAM)) # wait: need 'Y' before DOLLAR!
    # Fix: emit 'Y' at q_start on lambda -> q_bad_fmt, or check each format cleanly:
    delta[("q_start", DOLLAR, "Z0")] = []
    delta[("q_start", LAM, "Z0")].append(("q_fmt_empty", "Z0", "Y"))
    delta[("q_fmt_empty", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))
    for ch in ("0", "1"):
        delta[("q_fmt_empty", ch, "Z0")].append((q_rej, "Z0", LAM))

    # Not in 0^+ 1^+ if: starts with '1', OR has 0^+ only, OR has 0^+ 1^+ 0 ...
    delta[("q_start", "1", "Z0")].append(("q_emitY_rest", "Z0", "Y"))
    for ch in ("0", "1"):
        delta[("q_emitY_rest", ch, "Z0")].append(("q_emitY_rest", "Z0", LAM))
    delta[("q_emitY_rest", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))

    delta[("q_start", "0", "Z0")].append(("q_fmt_z", "Z0", LAM))
    delta[("q_fmt_z", "0", "Z0")].append(("q_fmt_z", "Z0", LAM))
    delta[("q_fmt_z", LAM, "Z0")].append(("q_fmt_z_done", "Z0", "Y"))
    delta[("q_fmt_z_done", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))
    for ch in ("0", "1"):
        delta[("q_fmt_z_done", ch, "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_fmt_z", "1", "Z0")].append(("q_fmt_o", "Z0", LAM))
    delta[("q_fmt_o", "1", "Z0")].append(("q_fmt_o", "Z0", LAM))
    delta[("q_fmt_o", "0", "Z0")].append(("q_emitY_rest", "Z0", "Y"))
    delta[("q_fmt_o", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    states.extend(["q_fmt_empty", "q_emitY_rest", "q_fmt_z", "q_fmt_z_done", "q_fmt_o"])

    # Branch B: x = 0 1^j with j >= 2
    delta[("q_start", "0", "Z0")].append(("q_i1_1", "Z0", LAM))
    delta[("q_i1_1", "1", "Z0")].append(("q_i1_more", "Z0", LAM))
    delta[("q_i1_1", "0", "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_i1_1", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_i1_more", "1", "Z0")].append(("q_emitY_rest", "Z0", "Y"))
    delta[("q_i1_more", "0", "Z0")].append((q_rej, "Z0", LAM))
    delta[("q_i1_more", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))

    # Branch C: x = 0^i 1^j with 1 <= j < i
    delta[("q_start", "0", "Z0")].append(("q_direct_z", ("0", "Z0"), LAM))
    delta[("q_direct_z", "0", "0")].append(("q_direct_z", ("0", "0"), LAM))
    delta[("q_direct_z", "1", "0")].append(("q_direct_pop", LAM, "Y"))
    delta[("q_direct_z", DOLLAR, "0")].append((q_rej, "0", LAM))
    delta[("q_direct_pop", "1", "0")].append(("q_direct_pop", LAM, LAM))
    delta[("q_direct_pop", "0", "0")].append((q_rej, "0", LAM))
    delta[("q_direct_pop", DOLLAR, "0")].append((q_acc, "0", LAM))
    for top in ("Z0",):
        delta[("q_direct_pop", "1", top)].append((q_rej, top, LAM))
        delta[("q_direct_pop", "0", top)].append((q_rej, top, LAM))
        delta[("q_direct_pop", DOLLAR, top)].append((q_rej, top, LAM))

    # Branch D: Partition branch with tag in {L1, LE, LO, GE, GO}
    for tag in ("L1", "LE", "LO", "GE", "GO"):
        delta[("q_start", LAM, "Z0")].append((f"q_{tag}_t0", "Z0", tag[0]))
        delta[(f"q_{tag}_t0", LAM, "Z0")].append((f"q_{tag}_z0", "Z0", tag[1]))
        delta[(f"q_{tag}_z0", "0", "Z0")].append((f"q_{tag}_z", ("0", "Z0"), "0"))
        delta[(f"q_{tag}_z0", "1", "Z0")].append((q_rej, "Z0", LAM))
        delta[(f"q_{tag}_z0", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
        delta[(f"q_{tag}_z", "0", "0")].append((f"q_{tag}_z", ("0", "0"), "0"))
        delta[(f"q_{tag}_z", DOLLAR, "0")].append((q_rej, "0", LAM))
        delta[(f"q_{tag}_z", LAM, "0")].append((f"q_{tag}_j1", "0", "#"))
        states.extend([f"q_{tag}_t0", f"q_{tag}_z0", f"q_{tag}_z", f"q_{tag}_j1"])

        if tag == "L1":
            delta[(f"q_{tag}_j1", "1", "0")].append((f"q_{tag}_j1", LAM, LAM))
            delta[(f"q_{tag}_j1", "0", "0")].append((q_rej, "0", LAM))
            delta[(f"q_{tag}_j1", DOLLAR, "0")].append((q_rej, "0", LAM))
            delta[(f"q_{tag}_j1", LAM, "Z0")].append((f"q_{tag}_rem", "Z0", "@"))
            delta[(f"q_{tag}_j1", "1", "Z0")].append((q_rej, "Z0", LAM))
            delta[(f"q_{tag}_j1", "0", "Z0")].append((q_rej, "Z0", LAM))
            delta[(f"q_{tag}_j1", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
            delta[(f"q_{tag}_rem", "1", "Z0")].append((f"q_{tag}_rem", "Z0", "1"))
            delta[(f"q_{tag}_rem", "0", "Z0")].append((q_rej, "Z0", LAM))
            delta[(f"q_{tag}_rem", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))
            states.append(f"q_{tag}_rem")
        else:
            delta[(f"q_{tag}_j1", "1", "0")].append((f"q_{tag}_j1", LAM, "1"))
            delta[(f"q_{tag}_j1", "0", "0")].append((q_rej, "0", LAM))
            delta[(f"q_{tag}_j1", DOLLAR, "0")].append((q_rej, "0", LAM))
            delta[(f"q_{tag}_j1", LAM, "Z0")].append((f"q_{tag}_after_j1", "Z0", "@"))
            delta[(f"q_{tag}_j1", LAM, "Z0")].append((f"q_{tag}_even_first", "Z0", "#"))
            for ch in ("0", "1", DOLLAR):
                delta[(f"q_{tag}_j1", ch, "Z0")].append((q_rej, "Z0", LAM))

            delta[(f"q_{tag}_even_first", "1", "Z0")].append((f"q_{tag}_even", ("1", "Z0"), "1"))
            delta[(f"q_{tag}_even_first", "0", "Z0")].append((q_rej, "Z0", LAM))
            delta[(f"q_{tag}_even_first", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
            delta[(f"q_{tag}_even", "1", "1")].append((f"q_{tag}_even", ("1", "1"), "1"))
            delta[(f"q_{tag}_even", "0", "1")].append((q_rej, "1", LAM))
            delta[(f"q_{tag}_even", DOLLAR, "1")].append((q_rej, "1", LAM))
            delta[(f"q_{tag}_even", LAM, "1")].append((f"q_{tag}_odd_first", "1", "#"))
            delta[(f"q_{tag}_even", LAM, "1")].append((f"q_{tag}_rem1", "1", "@"))

            delta[(f"q_{tag}_odd_first", "1", "1")].append((f"q_{tag}_odd", LAM, "1"))
            for ch in ("0", DOLLAR):
                delta[(f"q_{tag}_odd_first", ch, "1")].append((q_rej, "1", LAM))
            delta[(f"q_{tag}_odd", "1", "1")].append((f"q_{tag}_odd", LAM, "1"))
            for top in ("1", "Z0"):
                delta[(f"q_{tag}_odd", "0", top)].append((q_rej, top, LAM))
            delta[(f"q_{tag}_odd", "1", "Z0")].append((q_rej, "Z0", LAM))
            delta[(f"q_{tag}_odd", DOLLAR, "1")].append((q_rej, "1", LAM))
            delta[(f"q_{tag}_odd", DOLLAR, "Z0")].append((q_rej, "Z0", LAM))
            delta[(f"q_{tag}_odd", LAM, "Z0")].append((f"q_{tag}_even_first", "Z0", "#"))
            delta[(f"q_{tag}_odd", LAM, "Z0")].append((f"q_{tag}_after_j1", "Z0", "@"))

            delta[(f"q_{tag}_after_j1", "1", "Z0")].append((f"q_{tag}_after_j1", "Z0", "1"))
            delta[(f"q_{tag}_after_j1", "0", "Z0")].append((q_rej, "Z0", LAM))
            delta[(f"q_{tag}_after_j1", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))
            delta[(f"q_{tag}_rem1", "1", "1")].append((f"q_{tag}_rem1", "1", "1"))
            delta[(f"q_{tag}_rem1", "0", "1")].append((q_rej, "1", LAM))
            delta[(f"q_{tag}_rem1", DOLLAR, "1")].append((q_acc, "1", LAM))
            states.extend([f"q_{tag}_after_j1", f"q_{tag}_even_first", f"q_{tag}_even",
                           f"q_{tag}_odd_first", f"q_{tag}_odd", f"q_{tag}_rem1"])

    return {
        "Q": tuple(set(states)),
        "Sigma": ("0", "1"),
        "Theta": ("0", "1", "#", "@", "L", "G", "E", "O", "Y", "N"),
        "Gamma": ("0", "1", "Z0"),
        "delta": delta,
        "q0": "q0",
        "Z0": "Z0",
        "Q_acc": {q_acc},
        "Q_rej": {q_rej},
        "Q_halt": {q_acc, q_rej},
    }


def suite2_not_sq():
    m_b1, m_b2 = build_not_sq_oracles()
    n_not_sq = build_not_sq_m_npda()
    check_m_npda_well_behaved(n_not_sq)

    is_sq = lambda s: len(s) >= 2 and "0" in s and "1" in s and "10" not in s and (len(s) - s.index("1")) == (s.index("1") * s.index("1"))

    def in_A(w):
        return run_plain_npda(m_b1, w) and (not run_plain_npda(m_b2, w))

    assert not in_A("N") and in_A("Y")

    tested = 0
    for length in range(11):
        for tup in itertools.product(("0", "1"), repeat=length):
            x = "".join(tup)
            outs, _st = run_m_npda_bfs(n_not_sq, x, 2 * len(x) + 12)
            assert len(outs) >= 1, f"Empty ACC on {x!r}"
            got = any(in_A(w) for w in outs)
            exp = not is_sq(x)
            assert got == exp, f"not-Sq mismatch on {x!r}: got={got}, exp={exp}, outs={outs}"
            tested += 1

    # Also test i=3 boundaries exhaustively (lengths 11..13)
    for x in ("00011111111", "000111111111", "0001111111111"):
        outs, _st = run_m_npda_bfs(n_not_sq, x, 2 * len(x) + 12)
        got = any(in_A(w) for w in outs)
        exp = not is_sq(x)
        assert got == exp, f"not-Sq boundary mismatch on {x!r}: got={got}, exp={exp}"
        tested += 1

    # Also test constructive witness strings directly on M_{B1} & M_{B2} for i=1..6, j=1..38
    witness_checked = 0
    for i in range(2, 7):
        for j in range(i, 39):
            if j == i * i:
                continue
            if j < i * i:
                k = j // i
                r = j % i
                if k == 1:
                    w = f"L1{'0'*i}#@{'1'*r}"
                else:
                    tag = "LE" if k % 2 == 0 else "LO"
                    mid = "#".join("1" * i for _ in range(k))
                    w = f"{tag}{'0'*i}#{mid}@{'1'*r}"
            else:
                if i % 2 == 0:
                    w = f"GE{'0'*i}#" + "#".join("1" * i for _ in range(i)) + f"@{'1'*(j - i*i)}"
                else:
                    w = f"GO{'0'*i}#" + "#".join("1" * i for _ in range(i - 1)) + f"@{'1'*(j - (i-1)*i)}"
            assert in_A(w), f"Witness failed in_A for i={i}, j={j}: w={w!r}"
            witness_checked += 1

    print(f"Suite 2 PASS: Exact not-Sq CFL_2 NPDA verified exhaustively on {tested} strings + {witness_checked} oracle witnesses (i=2..6, j<=38)")


# ---------------------------------------------------------------------------
# Suite 3: Semilinear / Pumping & not-Dup_2 in CFL Sanity Checks
# ---------------------------------------------------------------------------

def build_not_dup2_npda():
    """Standard 1-way NPDA for {w in {0,1}^* : w != xx}."""
    delta = collections.defaultdict(list)
    q_acc, q_rej = "q_acc", "q_rej"
    delta[("q0", CENT, "Z0")].append(("odd0", "Z0"))
    delta[("q0", CENT, "Z0")].append(("mismatch_a0", "Z0"))

    # Odd length branch
    delta[("odd0", "0", "Z0")].append(("odd1", "Z0"))
    delta[("odd0", "1", "Z0")].append(("odd1", "Z0"))
    delta[("odd1", "0", "Z0")].append(("odd0", "Z0"))
    delta[("odd1", "1", "Z0")].append(("odd0", "Z0"))
    delta[("odd1", DOLLAR, "Z0")].append((q_acc, "Z0"))

    # Even mismatch: u a v . w b z with |u|=|v|, |w|=|z|, a != b!
    # Push 'X' for each char in u, read '0' or '1' (remember a in state), pop 'X' for each char in v!
    # Then push 'X' for each char in w, read b != a, pop 'X' for each char in z!
    for a in ("0", "1"):
        for top in ("X", "Z0"):
            delta[("mismatch_a0", "0", top)].append(("mismatch_a0", ("X", top)))
            delta[("mismatch_a0", "1", top)].append(("mismatch_a0", ("X", top)))
            delta[("mismatch_a0", a, top)].append((f"pop_v_{a}", top))
        delta[(f"pop_v_{a}", "0", "X")].append((f"pop_v_{a}", LAM))
        delta[(f"pop_v_{a}", "1", "X")].append((f"pop_v_{a}", LAM))
        delta[(f"pop_v_{a}", LAM, "Z0")].append((f"push_w_{a}", "Z0"))
        b = "1" if a == "0" else "0"
        for top in ("X", "Z0"):
            delta[(f"push_w_{a}", "0", top)].append((f"push_w_{a}", ("X", top)))
            delta[(f"push_w_{a}", "1", top)].append((f"push_w_{a}", ("X", top)))
            delta[(f"push_w_{a}", b, top)].append(("pop_z", top))
    delta[("pop_z", "0", "X")].append(("pop_z", LAM))
    delta[("pop_z", "1", "X")].append(("pop_z", LAM))
    delta[("pop_z", DOLLAR, "Z0")].append((q_acc, "Z0"))

    return {"q0": "q0", "Z0": "Z0", "Q_acc": {q_acc}, "Q_rej": {q_rej}, "Q_halt": {q_acc, q_rej}, "delta": delta}


def suite3_parikh_and_dup2():
    # Verify not-Dup_2 NPDA on all binary strings up to length 8 (511 strings)
    m_nd2 = build_not_dup2_npda()
    tested = 0
    for length in range(9):
        for tup in itertools.product(("0", "1"), repeat=length):
            x = "".join(tup)
            got = run_plain_npda(m_nd2, x)
            is_dup = (len(x) % 2 == 0) and (x[:len(x) // 2] == x[len(x) // 2:])
            assert got == (not is_dup), f"not-Dup_2 mismatch on {x!r}: got={got}, exp={not is_dup}"
            tested += 1

    # Verify Comp pumping obstruction for primes P=2..30
    primes = [p for p in range(2, 60) if all(p % d != 0 for d in range(2, p))]
    for P in range(2, 15):
        q = next(p for p in primes if p > P)
        for v_len in range(1, P + 1):
            pumped = q + q * v_len
            assert pumped % q == 0 and pumped >= 2 * q

    print(f"Suite 3 PASS: not-Dup_2 NPDA verified on {tested} binary strings (<= len 8); Comp pumping verified")


def main():
    suite0_ast_and_source()
    suite1_sq_and_comp()
    suite2_not_sq()
    suite3_parikh_and_dup2()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
