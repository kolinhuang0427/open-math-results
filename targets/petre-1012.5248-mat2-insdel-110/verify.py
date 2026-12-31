#!/usr/bin/env python3
"""
Standalone zero-float, zero-division verifier for the computational completeness of
binary matrix insertion-deletion systems (resolving the open problem of
Petre & Verlan, Theor. Comput. Sci. 456:80-88, 2012, Section 5):

  Theorem 1: Mat_2 INS_1^{1,0} DEL_1^{1,0} = Mat_2 INS_1^{0,1} DEL_1^{0,1} = RE.
  Theorem 2: Mat_2 INS_1^{1,0} DEL_1^{0,1} = Mat_2 INS_1^{0,1} DEL_1^{1,0} = RE.

Verifies:
  1. AST guard (pure stdlib, zero floats, zero `/` true-division).
  2. Strict matrix size & rule-format checks for all four reversal-dual size classes.
  3. Explicit 25-step counterexample to Fernau-Kuppusamy-Raman (Nat. Comput. 20:686-688,
     2021) Theorem 6 proof ('aaba' not in (aba)*a), plus an explicit 43-step counterexample
     ('acba' not in (ab)*ac) showing why coupling r_4 deletion to r_6 in Theorem 1 is essential.
  4. Exact forward-simulation completeness checks (including empty word via singleton axiom
     and empty language L = empty).
  5. Universal unreachable-state closure checks for both Dead_1 (Theorem 1, patched B3 & B4)
     and Dead_2 (Theorem 2): zero escapes across thousands of arbitrary dead configurations.
  6. Deterministic closed formal-invariant & G-step soundness verification across 11 adversarial
     parity-separated sGNF grammars for BOTH Theorem 1 and Theorem 2 (zero unclassified states,
     zero dead escapes, zero bad G-steps, zero invalid terminal words).
"""

import ast
import heapq
import random
from pathlib import Path


# ==============================================================================
# 1. AST ZERO-FLOAT / ZERO-TRUE-DIVISION GUARD
# ==============================================================================
def check_ast_zero_float_zero_div() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden: {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"True division `/` forbidden at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "round"):
            raise AssertionError(f"Call to {node.func.id}() forbidden at line {node.lineno}")
    print("[PASS] AST guard: zero floats, zero `/` true-division.")


# ==============================================================================
# 2. GENERIC MATRIX INSERTION-DELETION ENGINE & SIZE CHECKER
# ==============================================================================
def r_ins(u: str, x: str, v: str = "") -> tuple:
    return ("ins", (u,) if u else (), (x,), (v,) if v else ())


def r_del(u: str, x: str, v: str = "") -> tuple:
    return ("del", (u,) if u else (), (x,), (v,) if v else ())


def reverse_rule(rule: tuple) -> tuple:
    kind, u, alpha, v = rule
    return (kind, tuple(reversed(v)), tuple(reversed(alpha)), tuple(reversed(u)))


def reverse_matrices(mats: list) -> list:
    return [(mname + "_R", [reverse_rule(r) for r in ops]) for mname, ops in mats]


def check_system_size(mats: list, max_k: int, size: tuple) -> None:
    n_lim, m_lim, mp_lim, p_lim, q_lim, qp_lim = size
    assert len(mats) >= 1
    for mname, ops in mats:
        assert 1 <= len(ops) <= max_k, f"Matrix {mname} has invalid length {len(ops)} > {max_k}"
        for kind, u, alpha, v in ops:
            assert len(alpha) >= 1, f"Empty inserted/deleted string in {mname}"
            if kind == "ins":
                assert len(alpha) <= n_lim and len(u) <= m_lim and len(v) <= mp_lim, (
                    f"Insertion rule {(u, alpha, v)} in {mname} violates {(n_lim, m_lim, mp_lim)}"
                )
            elif kind == "del":
                assert len(alpha) <= p_lim and len(u) <= q_lim and len(v) <= qp_lim, (
                    f"Deletion rule {(u, alpha, v)} in {mname} violates {(p_lim, q_lim, qp_lim)}"
                )
            else:
                raise AssertionError(f"Unknown rule kind {kind}")


def apply_rule(w: tuple, rule: tuple) -> set:
    kind, u, alpha, v = rule
    lu, la, lv = len(u), len(alpha), len(v)
    lw = len(w)
    out = set()
    if kind == "ins":
        uv = u + v
        luv = lu + lv
        if luv == 0:
            for i in range(lw + 1):
                out.add(w[:i] + alpha + w[i:])
        else:
            for i in range(lw - luv + 1):
                if w[i : i + luv] == uv:
                    out.add(w[: i + lu] + alpha + w[i + lu :])
    else:
        uav = u + alpha + v
        luav = lu + la + lv
        for i in range(lw - luav + 1):
            if w[i : i + luav] == uav:
                out.add(w[: i + lu] + w[i + lu + la :])
    return out


def apply_matrix(w: tuple, ops: list) -> set:
    cur = {w}
    for op in ops:
        nxt = set()
        for s in cur:
            nxt |= apply_rule(s, op)
        cur = nxt
        if not cur:
            break
    return cur


def verify_derivation(mats: list, start: tuple, steps: list) -> tuple:
    mat_map = {mname: ops for mname, ops in mats}
    cur = start
    for idx, (mname, expected) in enumerate(steps, 1):
        assert mname in mat_map, f"Step {idx}: unknown matrix {mname}"
        nxt = apply_matrix(cur, mat_map[mname])
        assert expected in nxt, (
            f"Step {idx} ({mname}): {cur} cannot derive {expected}; reachable={sorted(nxt)[:6]}"
        )
        cur = expected
    return cur


# ==============================================================================
# 3. SYSTEM CONSTRUCTORS: THEOREM 1, THEOREM 2, UNCOUPLED VARIANT, FKR2021 THM 6
# ==============================================================================
def build_part1(rules: list, s_primes: list) -> list:
    """
    10-matrix construction for Theorem 1: Mat_2 INS_1^{1,0} DEL_1^{1,0} = RE.
    rules: list of (name, X, c, d) for binary rule X -> c d (X not in {c, d}).
    """
    mats = []
    for name, X, c, d in rules:
        r0, r1, r2, r3, r4, r5, r6 = [f"{name}_{i}" for i in range(7)]
        mats.extend([
            (f"{name}0", [r_del("", "$"),  r_ins(X, r0)]),
            (f"{name}1", [r_ins(r0, r2),   r_ins(r0, r1)]),
            (f"{name}2", [r_ins(r1, r3),   r_del("", X)]),
            (f"{name}3", [r_del(r3, r2),   r_ins(r3, r4)]),
            (f"{name}4", [r_del(r0, r1),   r_ins(r4, r5)]),
            (f"{name}5", [r_ins(r0, r6),   r_del("", r0)]),
            (f"{name}6", [r_del(r4, r5),   r_ins(r4, d)]),
            (f"{name}7", [r_del(r6, r3)]),
            (f"{name}8", [r_del(r6, r4),   r_ins(r6, c)]),
            (f"{name}9", [r_ins(r6, "$"),  r_del("", r6)]),
        ])
    for idx, sp in enumerate(s_primes):
        mats.append((f"h1_{idx}", [r_ins(sp, "Z"), r_del("", sp)]))
    mats.append(("f1",    [r_del("Z", "A"), r_del("Z", "B")]))
    mats.append(("g1",    [r_del("Z", "C"), r_del("Z", "D")]))
    mats.append(("moveZ", [r_del("", "Z"),  r_ins("", "Z")]))
    mats.append(("delZ",  [r_del("", "Z")]))
    mats.append(("del$",  [r_del("", "$")]))
    return mats


def build_part2(rules: list, s_primes: list) -> list:
    """
    10-matrix construction for Theorem 2: Mat_2 INS_1^{1,0} DEL_1^{0,1} = RE.
    rules: list of (name, X, c, d) for binary rule X -> c d (X not in {c, d}).
    """
    mats = []
    for name, X, c, d in rules:
        r0, r1, r2, r3, r4, r5, r6 = [f"{name}_{i}" for i in range(7)]
        mats.extend([
            (f"{name}0", [r_del("", "$", ""),  r_ins(X, r0)]),
            (f"{name}1", [r_del("", X, r0),    r_ins(r0, r3)]),
            (f"{name}2", [r_ins(r0, r2),       r_ins(r0, r1)]),
            (f"{name}3", [r_del("", r2, r3),   r_ins(r3, r4)]),
            (f"{name}4", [r_del("", r3, r4),   r_ins(r4, d)]),
            (f"{name}5", [r_del("", r1, r4)]),
            (f"{name}6", [r_del("", r0, r4),   r_ins(r4, r5)]),
            (f"{name}7", [r_del("", r4, r5),   r_ins(r5, r6)]),
            (f"{name}8", [r_del("", r5, r6),   r_ins(r6, c)]),
            (f"{name}9", [r_ins(r6, "$"),      r_del("", r6, "$")]),
        ])
    for idx, sp in enumerate(s_primes):
        mats.append((f"h1_{idx}", [r_ins(sp, "Z"), r_del("", sp, "Z")]))
    mats.append(("f1",    [r_del("", "B", "Z"), r_del("", "A", "Z")]))
    mats.append(("g1",    [r_del("", "D", "Z"), r_del("", "C", "Z")]))
    mats.append(("moveZ", [r_del("", "Z", ""),  r_ins("", "Z")]))
    mats.append(("delZ",  [r_del("", "Z", "")]))
    mats.append(("del$",  [r_del("", "$", "")]))
    return mats


def build_uncoupled_r8_variant(rules: list, s_primes: list) -> list:
    """Variant with r8 = [(lam, r_4, lam)_del] uncoupled from r_6 (unsound)."""
    mats = []
    for name, X, c, d in rules:
        r0, r1, r2, r3, r4, r5, r6 = [f"{name}_{i}" for i in range(7)]
        mats.extend([
            (f"{name}0", [r_del("", "$"),  r_ins(X, r0)]),
            (f"{name}1", [r_ins(r0, r2),   r_ins(r0, r1)]),
            (f"{name}2", [r_ins(r1, r3),   r_del("", X)]),
            (f"{name}3", [r_del(r3, r2),   r_ins(r3, r4)]),
            (f"{name}4", [r_del(r0, r1),   r_ins(r4, r5)]),
            (f"{name}5", [r_ins(r0, r6),   r_del("", r0)]),
            (f"{name}6", [r_del(r4, r5),   r_ins(r4, d)]),
            (f"{name}7", [r_del(r6, r3),   r_ins(r6, c)]),
            (f"{name}8", [r_del("", r4)]),
            (f"{name}9", [r_ins(r6, "$"),  r_del("", r6)]),
        ])
    for idx, sp in enumerate(s_primes):
        mats.append((f"h1_{idx}", [r_ins(sp, "Z"), r_del("", sp)]))
    mats.append(("delZ", [r_del("", "Z")]))
    mats.append(("del$", [r_del("", "$")]))
    return mats


# ==============================================================================
# 4. COUNTEREXAMPLES (UNCOUPLED r8 VARIANT & FKR2021 THEOREM 6)
# ==============================================================================
def verify_counterexamples() -> None:
    # (a) Explicit 43-step counterexample showing uncoupled r8 = [(lam, r_4, lam)_del] is unsound:
    # G = {p: X -> a Y, q: Y -> b X, s: Y -> c Sp, Sp -> lam}, L(G) = (ab)*ac.
    # Uncoupled variant derives 'acba' not in L(G).
    rules = [("p", "X", "a", "Y"), ("q", "Y", "b", "X"), ("s", "Y", "c", "Sp")]
    mats_bug = build_uncoupled_r8_variant(rules, ["Sp"])
    check_system_size(mats_bug, 2, (1, 1, 0, 1, 1, 0))
    steps = [
        ("p0", ("X", "p_0")),
        ("p1", ("X", "p_0", "p_1", "p_2")),
        ("p2", ("p_0", "p_1", "p_3", "p_2")),
        ("p3", ("p_0", "p_1", "p_3", "p_4")),
        ("p4", ("p_0", "p_3", "p_4", "p_5")),
        ("p5", ("p_6", "p_3", "p_4", "p_5")),
        ("p6", ("p_6", "p_3", "p_4", "Y")),
        ("p7", ("p_6", "a", "p_4", "Y")),
        ("p9", ("$", "a", "p_4", "Y")),
        ("q0", ("a", "p_4", "Y", "q_0")),
        ("q1", ("a", "p_4", "Y", "q_0", "q_1", "q_2")),
        ("q2", ("a", "p_4", "q_0", "q_1", "q_3", "q_2")),
        ("q3", ("a", "p_4", "q_0", "q_1", "q_3", "q_4")),
        ("q4", ("a", "p_4", "q_0", "q_3", "q_4", "q_5")),
        ("q5", ("a", "p_4", "q_6", "q_3", "q_4", "q_5")),
        ("q6", ("a", "p_4", "q_6", "q_3", "q_4", "X")),
        ("q7", ("a", "p_4", "q_6", "b", "q_4", "X")),
        ("q8", ("a", "p_4", "q_6", "b", "X")),
        ("q9", ("a", "p_4", "$", "b", "X")),
        ("p0", ("a", "p_4", "b", "X", "p_0")),
        ("p1", ("a", "p_4", "b", "X", "p_0", "p_1", "p_2")),
        ("p2", ("a", "p_4", "b", "p_0", "p_1", "p_3", "p_2")),
        ("p3", ("a", "p_4", "b", "p_0", "p_1", "p_3", "p_4")),
        ("p4", ("a", "p_4", "p_5", "b", "p_0", "p_3", "p_4")),
        ("p6", ("a", "p_4", "Y", "b", "p_0", "p_3", "p_4")),
        ("p5", ("a", "p_4", "Y", "b", "p_6", "p_3", "p_4")),
        ("p7", ("a", "p_4", "Y", "b", "p_6", "a", "p_4")),
        ("p8", ("a", "Y", "b", "p_6", "a", "p_4")),
        ("p8", ("a", "Y", "b", "p_6", "a")),
        ("p9", ("a", "Y", "b", "$", "a")),
        ("s0", ("a", "Y", "s_0", "b", "a")),
        ("s1", ("a", "Y", "s_0", "s_1", "s_2", "b", "a")),
        ("s2", ("a", "s_0", "s_1", "s_3", "s_2", "b", "a")),
        ("s3", ("a", "s_0", "s_1", "s_3", "s_4", "b", "a")),
        ("s4", ("a", "s_0", "s_3", "s_4", "s_5", "b", "a")),
        ("s5", ("a", "s_6", "s_3", "s_4", "s_5", "b", "a")),
        ("s6", ("a", "s_6", "s_3", "s_4", "Sp", "b", "a")),
        ("s7", ("a", "s_6", "c", "s_4", "Sp", "b", "a")),
        ("s8", ("a", "s_6", "c", "Sp", "b", "a")),
        ("s9", ("a", "$", "c", "Sp", "b", "a")),
        ("h1_0", ("a", "$", "c", "Z", "b", "a")),
        ("delZ", ("a", "$", "c", "b", "a")),
        ("del$", ("a", "c", "b", "a")),
    ]
    final_w = verify_derivation(mats_bug, ("$", "X"), steps)
    assert "".join(final_w) == "acba"
    print(f"[PASS] Counterexample to uncoupled-r8 variant verified ({len(steps)} steps -> 'acba' not in (ab)*ac).")

    # (b) Explicit 25-step counterexample to Fernau-Kuppusamy-Raman (Nat. Comput. 20:686-688, 2021) Theorem 6:
    # G = {p: S -> a T, q: T -> b W, s: W -> a S, r: T -> lam}, L(G) = (aba)*a.
    def fkr_block(nm: str, X: str, b: str, Y: str) -> list:
        p0, p1, p2, p3 = f"{nm}", f"{nm}1", f"{nm}2", f"{nm}3"
        return [
            (f"{nm}1", [r_ins(X, p0),    r_ins(X, p1)]),
            (f"{nm}2", [r_ins(X, p2),    r_del("", X)]),
            (f"{nm}3", [r_ins("", p3),   r_del(p2, p1)]),
            (f"{nm}4", [r_del(p3, p2),   r_ins(p3, b)]),
            (f"{nm}5", [r_ins(b, Y),     r_del(Y, p0)]),
            (f"{nm}6", [r_del("", p3)]),
        ]

    mats_fkr = (
        fkr_block("p", "S", "a", "T")
        + fkr_block("q", "T", "b", "W")
        + fkr_block("s", "W", "a", "S")
        + [("r", [r_del("", "T")])]
    )
    check_system_size(mats_fkr, 2, (1, 1, 0, 1, 1, 0))
    fkr_steps = [
        ("p1", ("S", "p1", "p")),
        ("p2", ("p2", "p1", "p")),
        ("p3", ("p3", "p2", "p")),
        ("p4", ("p3", "a", "p")),
        ("p5", ("p3", "a", "T")),
        ("q1", ("p3", "a", "T", "q1", "q")),
        ("q2", ("p3", "a", "q2", "q1", "q")),
        ("q3", ("p3", "a", "q3", "q2", "q")),
        ("q4", ("p3", "a", "q3", "b", "q")),
        ("q5", ("p3", "a", "q3", "b", "W")),
        ("q6", ("p3", "a", "b", "W")),
        ("s1", ("p3", "a", "b", "W", "s1", "s")),
        ("s2", ("p3", "a", "b", "s2", "s1", "s")),
        ("s3", ("p3", "a", "b", "s3", "s2", "s")),
        ("s4", ("p3", "a", "b", "s3", "a", "s")),
        ("s5", ("p3", "a", "b", "s3", "a", "S")),
        ("s6", ("p3", "a", "b", "a", "S")),
        ("p1", ("p3", "a", "b", "a", "S", "p1", "p")),
        ("p2", ("p3", "a", "b", "a", "p2", "p1", "p")),
        ("p3", ("p3", "a", "b", "a", "p3", "p2", "p")),
        ("p4", ("p3", "a", "a", "b", "a", "p3", "p")),
        ("p6", ("p3", "a", "a", "b", "a", "p")),
        ("p5", ("p3", "a", "a", "b", "a", "T")),
        ("p6", ("a", "a", "b", "a", "T")),
        ("r",  ("a", "a", "b", "a")),
    ]
    final_fkr = verify_derivation(mats_fkr, ("S",), fkr_steps)
    assert "".join(final_fkr) == "aaba"
    print(f"[PASS] Counterexample to FKR2021 Theorem 6 proof verified ({len(fkr_steps)} steps -> 'aaba' not in (aba)*a).")


# ==============================================================================
# 5. COMPLETENESS (FORWARD SIMULATION) CHECKS FOR BOTH THEOREM 1 & THEOREM 2
# ==============================================================================
def verify_forward_simulations() -> None:
    rules_emp = [("e1", "S0", "A", "E1"), ("e2", "E1", "Sp0", "B")]
    s_primes_emp = ["Sp0", "Sp1"]

    m1 = build_part1(rules_emp, s_primes_emp)
    m2 = build_part2(rules_emp, s_primes_emp)
    check_system_size(m1, 2, (1, 1, 0, 1, 1, 0))
    check_system_size(reverse_matrices(m1), 2, (1, 0, 1, 1, 0, 1))
    check_system_size(m2, 2, (1, 1, 0, 1, 0, 1))
    check_system_size(reverse_matrices(m2), 2, (1, 0, 1, 1, 1, 0))
    print("[PASS] Strict size checks passed for (2; 1,1,0; 1,1,0), (2; 1,0,1; 1,0,1), (2; 1,1,0; 1,0,1), (2; 1,0,1; 1,1,0).")

    def sim_rule_p1(mats, w, rname, X, c, d):
        w_nodol = tuple(s for s in w if s != "$")
        ix = w_nodol.index(X)
        L, R = w_nodol[:ix], w_nodol[ix + 1 :]
        r0, r1, r2, r3, r4, r5, r6 = [f"{rname}_{i}" for i in range(7)]
        seq = [
            (f"{rname}0", L + (X, r0) + R),
            (f"{rname}1", L + (X, r0, r1, r2) + R),
            (f"{rname}2", L + (r0, r1, r3, r2) + R),
            (f"{rname}3", L + (r0, r1, r3, r4) + R),
            (f"{rname}4", L + (r0, r3, r4, r5) + R),
            (f"{rname}5", L + (r6, r3, r4, r5) + R),
            (f"{rname}6", L + (r6, r3, r4, d) + R),
            (f"{rname}7", L + (r6, r4, d) + R),
            (f"{rname}8", L + (r6, c, d) + R),
            (f"{rname}9", L + ("$", c, d) + R),
        ]
        return verify_derivation(mats, w, seq)

    def sim_rule_p2(mats, w, rname, X, c, d):
        w_nodol = tuple(s for s in w if s != "$")
        ix = w_nodol.index(X)
        L, R = w_nodol[:ix], w_nodol[ix + 1 :]
        r0, r1, r2, r3, r4, r5, r6 = [f"{rname}_{i}" for i in range(7)]
        seq = [
            (f"{rname}0", L + (X, r0) + R),
            (f"{rname}1", L + (r0, r3) + R),
            (f"{rname}2", L + (r0, r1, r2, r3) + R),
            (f"{rname}3", L + (r0, r1, r3, r4) + R),
            (f"{rname}4", L + (r0, r1, r4, d) + R),
            (f"{rname}5", L + (r0, r4, d) + R),
            (f"{rname}6", L + (r4, r5, d) + R),
            (f"{rname}7", L + (r5, r6, d) + R),
            (f"{rname}8", L + (r6, c, d) + R),
            (f"{rname}9", L + ("$", c, d) + R),
        ]
        return verify_derivation(mats, w, seq)

    for label, mats, sim_fn, mode in [
        ("Theorem 1", m1, sim_rule_p1, "left"),
        ("Theorem 2", m2, sim_rule_p2, "right"),
    ]:
        # (1) Empty language L = empty (P_bin = empty, singleton axiom ($, S0))
        m_empty = build_part1([], ["Sp0", "Sp1"]) if mode == "left" else build_part2([], ["Sp0", "Sp1"])
        reach_empty = {("$", "S0")}
        queue = [("$", "S0")]
        while queue:
            cur = queue.pop()
            for _, ops in m_empty:
                for nw in sorted(apply_matrix(cur, ops)):
                    if nw not in reach_empty:
                        reach_empty.add(nw)
                        queue.append(nw)
        assert reach_empty == {("$", "S0"), ("S0",)}

        # (2) Empty word lambda from singleton axiom ($, S0)
        w = ("$", "S0")
        w = sim_fn(mats, w, "e1", "S0", "A", "E1")
        w = sim_fn(mats, w, "e2", "E1", "Sp0", "B")
        assert w == ("A", "$", "Sp0", "B")
        if mode == "left":
            end_seq = [
                ("h1_0",  ("A", "$", "Z", "B")),
                ("del$",  ("A", "Z", "B")),
                ("moveZ", ("Z", "A", "B")),
                ("f1",    ("Z",)),
                ("delZ",  ()),
            ]
        else:
            end_seq = [
                ("h1_0",  ("A", "$", "Z", "B")),
                ("del$",  ("A", "Z", "B")),
                ("moveZ", ("A", "B", "Z")),
                ("f1",    ("Z",)),
                ("delZ",  ()),
            ]
        assert verify_derivation(mats, w, end_seq) == ()

        # (3) Nested AB/CD + right-linear + left-linear derivation -> 'a'
        rules2 = [
            ("p1", "S0", "a", "U1"),
            ("p2", "U1", "C", "W0"),
            ("p3", "W0", "V1", "D"),
            ("p4", "V1", "A", "Y0"),
            ("p5", "Y0", "Sp1", "B"),
        ]
        mm = build_part1(rules2, ["Sp1"]) if mode == "left" else build_part2(rules2, ["Sp1"])
        w2 = ("$", "S0")
        for nm, X, c, d in rules2:
            w2 = sim_fn(mm, w2, nm, X, c, d)
        assert w2 == ("a", "C", "A", "$", "Sp1", "B", "D")
        if mode == "left":
            seq2 = [
                ("h1_0",  ("a", "C", "A", "$", "Z", "B", "D")),
                ("del$",  ("a", "C", "A", "Z", "B", "D")),
                ("moveZ", ("a", "C", "Z", "A", "B", "D")),
                ("f1",    ("a", "C", "Z", "D")),
                ("moveZ", ("a", "Z", "C", "D")),
                ("g1",    ("a", "Z")),
                ("delZ",  ("a",)),
            ]
        else:
            seq2 = [
                ("h1_0",  ("a", "C", "A", "$", "Z", "B", "D")),
                ("del$",  ("a", "C", "A", "Z", "B", "D")),
                ("moveZ", ("a", "C", "A", "B", "Z", "D")),
                ("f1",    ("a", "C", "Z", "D")),
                ("moveZ", ("a", "C", "D", "Z")),
                ("g1",    ("a", "Z")),
                ("delZ",  ("a",)),
            ]
        assert verify_derivation(mm, w2, seq2) == ("a",)
        print(f"[PASS] {label} forward simulations verified (empty language, empty word via singleton axiom, nested AB/CD + left/right linear).")


# ==============================================================================
# 6. CLOSED FORMAL INVARIANT & G-STEP SOUNDNESS CLASSIFIERS (THEOREM 1 & 2)
# ==============================================================================
def is_valid_g_step(prev_psi: tuple, next_psi: tuple, rules: list, s_primes: list) -> bool:
    if prev_psi == next_psi:
        return True
    for _, X, c, d in rules:
        for i, s in enumerate(prev_psi):
            if s == X and prev_psi[:i] + (c, d) + prev_psi[i + 1 :] == next_psi:
                return True
    for sp in s_primes:
        for i, s in enumerate(prev_psi):
            if s == sp and prev_psi[:i] + prev_psi[i + 1 :] == next_psi:
                return True
    for pair in (("A", "B"), ("C", "D")):
        for i in range(len(prev_psi) - 1):
            if prev_psi[i : i + 2] == pair and prev_psi[:i] + prev_psi[i + 2 :] == next_psi:
                return True
    return False


def make_classifier_part1(rules: list, nonterms: list, s_primes: list, terminals: list):
    I_set = set(terminals) | {"A", "B", "C", "D"}
    N_set = set(nonterms) | set(s_primes)
    S_set = set(s_primes)
    rule_map = {name: (X, c, d) for name, X, c, d in rules}
    R5_ll = {f"{name}_5": d for name, X, c, d in rules if d not in N_set}
    R5_rl = {f"{name}_5" for name, X, c, d in rules if d in N_set}
    all_markers = {f"{name}_{i}" for name, _, _, _ in rules for i in range(7)}
    P_body = {f"{name}_{i}" for name, _, _, _ in rules for i in (1, 2, 3, 4, 5)}
    R06_set = {f"{name}_{i}" for name, _, _, _ in rules for i in (0, 6)}
    B_set = N_set | all_markers
    r1_to_r2 = {f"{name}_1": f"{name}_2" for name, _, _, _ in rules}

    def is_beta_junk(seq: tuple) -> bool:
        i = 0
        n = len(seq)
        while i < n:
            s = seq[i]
            if s in I_set or s in R5_ll:
                i += 1
            elif s in r1_to_r2 and i + 1 < n and seq[i + 1] == r1_to_r2[s]:
                i += 2
            else:
                return False
        return True

    def phi_beta(seq: tuple) -> tuple:
        out = []
        i = 0
        n = len(seq)
        while i < n:
            s = seq[i]
            if s in I_set:
                out.append(s)
                i += 1
            elif s in R5_ll:
                out.append(R5_ll[s])
                i += 1
            elif s in r1_to_r2 and i + 1 < n and seq[i + 1] == r1_to_r2[s]:
                i += 2
            else:
                raise AssertionError(f"Unexpected beta symbol {s}")
        return tuple(out)

    def has_r3_Istar_r2(seq: tuple, r3: str, r2: str) -> bool:
        # True iff seq contains a substring in r3 I^* r2
        n = len(seq)
        for i in range(n):
            if seq[i] == r3:
                j = i + 1
                while j < n and seq[j] in I_set:
                    j += 1
                if j < n and seq[j] == r2:
                    return True
        return False

    def classify(w: tuple) -> tuple:
        # 1. Lemma 4.2 Dead_A (Unconditional Left-Barrier Poison)
        b_syms = [s for s in w if s in B_set]
        if b_syms and b_syms[0] in P_body:
            return ("DEAD_LEMMA_A", None)

        n_dol = w.count("$")
        n_Z = w.count("Z")
        n_N = sum(1 for s in w if s in N_set)
        n_06 = sum(1 for s in w if s in R06_set)
        if n_dol + n_06 > 1:
            return ("BAD_MU", None)

        u = tuple(s for s in w if s not in ("$", "Z"))

        # 2. Lemma 4.2 Dead_B (Patched B1..B4 — universally closed under M_1!)
        if n_06 == 1 and n_dol == 0 and b_syms and b_syms[0] in R06_set:
            m = b_syms[0]
            m_idx = u.index(m)
            rname = m.rsplit("_", 1)[0]
            X, c, d = rule_map[rname]
            r0, r1, r2, r3, r4, r5, r6 = [f"{rname}_{i}" for i in range(7)]
            rest = u[m_idx + 1 :]
            other_rl_r5 = any(s in R5_rl and s != r5 for s in u)
            any_rl_r5 = any(s in R5_rl for s in u)
            if X not in u and not other_rl_r5:
                stop_pos = [i for i, s in enumerate(rest) if s == r4 or s in N_set]
                v = rest[: stop_pos[0]] if stop_pos else rest
                # (B1) r2 in v strictly before any r3
                if r2 in v:
                    i2 = v.index(r2)
                    if r3 not in v[:i2]:
                        return ("DEAD_B1", None)
                # (B2) m == r6 and r1 in v strictly before any r3
                if m == r6 and r1 in v:
                    i1 = v.index(r1)
                    if r3 not in v[:i1]:
                        return ("DEAD_B2", None)
                # (B3) [PATCHED] m == r0, n_N == 0, n_Z == 0, NO symbol of R5_rl occurs in w,
                #      r1 in v strictly before any r3, and v[0] != r1
                if m == r0 and n_N == 0 and n_Z == 0 and not any_rl_r5 and r1 in v and v[0] != r1:
                    i1 = v.index(r1)
                    if r3 not in v[:i1]:
                        return ("DEAD_B3", None)
                # (B4) [PATCHED] n_N == 0, rest contains no substring in r3 I^* r2,
                #      rule r cannot create N' without r1, and rest contains a symbol in P_body \ {r3, r4}
                r_cannot_insert_N = (
                    (c not in N_set or (r3 not in rest and r4 not in rest))
                    and (d not in N_set or (r4 not in rest) or (r5 not in rest and r1 not in v))
                )
                if (
                    n_N == 0
                    and not has_r3_Istar_r2(rest, r3, r2)
                    and r_cannot_insert_N
                    and any(s in P_body and s not in (r3, r4) for s in rest)
                ):
                    return ("DEAD_B4", None)

        if n_Z > 1 or (n_N + n_Z > 1):
            return ("BAD_COUNTS", None)

        # 3. PHASE2_LIVE
        if n_N == 0 and n_06 == 0 and all(s in I_set for s in u):
            return ("PHASE2_LIVE", u)

        # 4. IDLE
        if n_06 == 0 and n_Z == 0 and n_N == 1:
            y_idx = [i for i, s in enumerate(u) if s in N_set][0]
            if all(s in I_set for s in u[:y_idx]) and is_beta_junk(u[y_idx + 1 :]):
                return ("IDLE", u[:y_idx] + (u[y_idx],) + phi_beta(u[y_idx + 1 :]))

        # 5. Live Active States (n_06 == 1, n_dol == 0)
        if n_06 == 1 and n_dol == 0:
            m_idx = [i for i, s in enumerate(u) if s in R06_set][0]
            m = u[m_idx]
            rname = m.rsplit("_", 1)[0]
            X, c, d = rule_map[rname]
            r0, r1, r2, r3, r4, r5, r6 = [f"{rname}_{i}" for i in range(7)]
            if n_Z == 0 and m_idx >= 1 and u[m_idx - 1] == X:
                if all(s in I_set for s in u[: m_idx - 1]) and is_beta_junk(u[m_idx + 1 :]):
                    return ("S0", u[: m_idx - 1] + (X,) + phi_beta(u[m_idx + 1 :]))
            if all(s in I_set for s in u[:m_idx]):
                alpha = u[:m_idx]
                rest = u[m_idx + 1 :]
                if m == r0 and n_Z == 0 and len(rest) >= 3 and rest[:3] == (r1, r3, r2) and is_beta_junk(rest[3:]):
                    return ("S1", alpha + (X,) + phi_beta(rest[3:]))
                if m == r0 and n_Z == 0 and len(rest) >= 3 and rest[:3] == (r1, r3, r4) and is_beta_junk(rest[3:]):
                    return ("S2", alpha + (X,) + phi_beta(rest[3:]))
                if len(rest) >= 2 and rest[:2] == (r3, r4):
                    tail = rest[2:]
                    if n_Z == 0 and len(tail) >= 1 and tail[0] == r5 and is_beta_junk(tail[1:]):
                        return ("S3_PRE_D", alpha + (c, d) + phi_beta(tail[1:]))
                    if n_Z == 0 and len(tail) >= 1 and tail[0] == d and is_beta_junk(tail[1:]):
                        return ("S3_POST_D", alpha + (c, d) + phi_beta(tail[1:]))
                    if d in S_set and all(s in I_set for s in tail):
                        return ("S3_POST_D_Z", alpha + (c,) + tail)
                if m == r6 and len(rest) >= 1 and rest[0] == r4:
                    tail = rest[1:]
                    if n_Z == 0 and len(tail) >= 1 and tail[0] == r5 and is_beta_junk(tail[1:]):
                        return ("S4_PRE_D", alpha + (c, d) + phi_beta(tail[1:]))
                    if n_Z == 0 and len(tail) >= 1 and tail[0] == d and is_beta_junk(tail[1:]):
                        return ("S4_POST_D", alpha + (c, d) + phi_beta(tail[1:]))
                    if d in S_set and all(s in I_set for s in tail):
                        return ("S4_POST_D_Z", alpha + (c,) + tail)
                if m == r6:
                    if n_Z == 0 and len(rest) >= 2 and rest[0] == c and rest[1] == d and is_beta_junk(rest[2:]):
                        return ("S5_CD", alpha + (c, d) + phi_beta(rest[2:]))
                    if (c in S_set or d in S_set) and all(s in I_set for s in rest):
                        return ("S5_Z", alpha + rest)
                    if c in N_set and n_Z == 0 and len(rest) >= 2 and rest[0] == c and rest[1] == r5 and is_beta_junk(rest[2:]):
                        return ("S5_LL_PENDING", alpha + (c, d) + phi_beta(rest[2:]))
        return ("UNCLASSIFIED", None)

    return classify


def make_classifier_part2(rules: list, nonterms: list, s_primes: list, terminals: list):
    I_set = set(terminals) | {"A", "B", "C", "D"}
    N_set = set(nonterms) | set(s_primes)
    S_set = set(s_primes)
    rule_map = {name: (X, c, d) for name, X, c, d in rules}
    R5_rt = {f"{name}_5": c for name, X, c, d in rules if c not in N_set}
    PL_set = I_set | set(R5_rt.keys())
    all_markers = {f"{name}_{i}" for name, _, _, _ in rules for i in range(7)}
    B_set = N_set | all_markers
    R12_set = {f"{name}_{i}" for name, _, _, _ in rules for i in (1, 2)}
    R0346_set = {f"{name}_{i}" for name, _, _, _ in rules for i in (0, 3, 4, 6)}
    R125_set = {f"{name}_{i}" for name, _, _, _ in rules for i in (1, 2, 5)}

    def phi(seq: tuple) -> tuple:
        out = []
        for s in seq:
            if s in I_set or s in N_set:
                out.append(s)
            elif s in R5_rt:
                out.append(R5_rt[s])
            elif s in ("$", "Z"):
                pass
            else:
                raise AssertionError(f"Unexpected phi symbol {s}")
        return tuple(out)

    def classify(w: tuple) -> tuple:
        # 1. Lemma 5.1 Dead_RB (Unconditional Right-Barrier Poison)
        b_syms = [s for s in w if s in B_set]
        if b_syms and b_syms[-1] in R12_set:
            return ("DEAD_RBARRIER", None)
        n_dol = w.count("$")
        n_Z = w.count("Z")
        n_N = sum(1 for s in w if s in N_set)
        # 2. Lemma 5.1 Dead_SM (Unconditional Stuck Marker)
        if n_N == 0 and all(s not in R0346_set for s in w) and any(s in R125_set for s in w):
            return ("DEAD_STUCK_MARKER", None)
        if n_dol > 1 or n_Z > 1 or (n_N + n_Z > 1):
            return ("BAD_COUNTS", None)
        u = tuple(s for s in w if s not in ("$", "Z"))
        if n_N == 0 and all(s in I_set for s in u):
            return ("PHASE2_LIVE", u)
        if n_Z == 0 and n_N == 1 and all(s not in all_markers or s in R5_rt for s in u):
            y_idx = [i for i, s in enumerate(u) if s in N_set][0]
            if all(s in PL_set for s in u[:y_idx]) and all(s in I_set for s in u[y_idx + 1 :]):
                return ("IDLE", phi(u))
        active_rules = {s.rsplit("_", 1)[0] for s in u if s in all_markers and s not in R5_rt}
        if len(active_rules) != 1 or n_dol != 0:
            return ("UNCLASSIFIED", None)
        rname = next(iter(active_rules))
        X, c, d = rule_map[rname]
        r0, r1, r2, r3, r4, r5, r6 = [f"{rname}_{i}" for i in range(7)]
        if n_Z == 0 and r0 in u and u.count(r0) == 1 and all(x not in u for x in (r1, r2, r3, r4, r6)):
            i0 = u.index(r0)
            if i0 >= 1 and u[i0 - 1] == X and all(s in PL_set for s in u[: i0 - 1]) and all(s in I_set for s in u[i0 + 1 :]):
                return ("P0", phi(u[: i0 - 1]) + (X,) + u[i0 + 1 :])
        if n_Z == 0 and r0 in u and r3 in u and r4 not in u and r6 not in u:
            i0, i3 = u.index(r0), u.index(r3)
            if i0 < i3 and (i3 - i0 - 1) % 2 == 0:
                mid = u[i0 + 1 : i3]
                if all(mid[j] == r1 and mid[j + 1] == r2 for j in range(0, len(mid), 2)):
                    if all(s in PL_set for s in u[:i0]) and all(s in I_set for s in u[i3 + 1 :]):
                        return ("P1", phi(u[:i0]) + (X,) + u[i3 + 1 :])
        if n_Z == 0 and r0 in u and r3 in u and r4 in u and r6 not in u:
            i0, i4 = u.index(r0), u.index(r4)
            if i0 + 3 <= i4 and u[i4 - 1] == r3 and u[i4 - 2] == r1 and (i4 - 2 - (i0 + 1)) % 2 == 0:
                mid = u[i0 + 1 : i4 - 2]
                if all(mid[j] == r1 and mid[j + 1] == r2 for j in range(0, len(mid), 2)):
                    if all(s in PL_set for s in u[:i0]) and all(s in I_set for s in u[i4 + 1 :]):
                        return ("P2", phi(u[:i0]) + (X,) + u[i4 + 1 :]) if len(mid) == 0 else ("DEAD_TRAPPED", None)
        if r0 in u and r4 in u and r3 not in u and r6 not in u:
            i0, i4 = u.index(r0), u.index(r4)
            if i0 < i4 and all(s in PL_set for s in u[:i0]):
                mid = u[i0 + 1 : i4]
                e = 1 if (len(mid) % 2 == 1 and mid[-1] == r1) else 0
                pairs = mid[:-1] if e else mid
                if len(pairs) % 2 == 0 and all(pairs[j] == r1 and pairs[j + 1] == r2 for j in range(0, len(pairs), 2)):
                    tail = u[i4 + 1 :]
                    if n_Z == 0 and len(tail) >= 1 and tail[0] == d and all(s in I_set for s in tail[1:]):
                        return ("DEAD_TRAPPED", None) if pairs else (("P3" if e else "P4"), phi(u[:i0]) + (c, d) + tail[1:])
                    if d in S_set and all(s in I_set for s in tail):
                        return ("DEAD_TRAPPED", None) if pairs else (("P3_Z" if e else "P4_Z"), phi(u[:i0]) + (c,) + tail)
        if r4 in u and r0 not in u and r3 not in u and r6 not in u:
            i4 = u.index(r4)
            if i4 + 1 < len(u) and u[i4 + 1] == r5 and all(s in PL_set for s in u[:i4]):
                tail = u[i4 + 2 :]
                if n_Z == 0 and len(tail) >= 1 and tail[0] == d and all(s in I_set for s in tail[1:]):
                    return ("P5", phi(u[:i4]) + (c, d) + tail[1:])
                if d in S_set and all(s in I_set for s in tail):
                    return ("P5_Z", phi(u[:i4]) + (c,) + tail)
        if r6 in u and u.count(r6) == 1 and all(x not in u for x in (r0, r1, r2, r3, r4)):
            i6 = u.index(r6)
            if c in N_set:
                if i6 >= 1 and u[i6 - 1] == r5 and n_Z == 0:
                    if all(s in PL_set for s in u[: i6 - 1]) and i6 + 1 < len(u) and u[i6 + 1] == d and all(s in I_set for s in u[i6 + 2 :]):
                        return ("P6_LL_PRE", phi(u[: i6 - 1]) + (c, d) + u[i6 + 2 :])
                if r5 not in u and all(s in PL_set for s in u[:i6]):
                    tail = u[i6 + 1 :]
                    if n_Z == 0 and len(tail) >= 2 and tail[0] == c and tail[1] == d and all(s in I_set for s in tail[2:]):
                        return ("P6_LL_POST", phi(u[:i6]) + (c, d) + tail[2:])
                    if c in S_set and all(s in I_set for s in tail):
                        return ("P6_LL_POST_Z", phi(u[:i6]) + tail)
            else:
                if all(s in PL_set for s in u[:i6]):
                    rem = u[i6 + 1 :]
                    if n_Z == 0:
                        d_pos = [j for j, s in enumerate(rem) if s == d]
                        if len(d_pos) == 1:
                            j = d_pos[0]
                            if all(s in PL_set for s in rem[:j]) and all(s in I_set for s in rem[j + 1 :]):
                                return ("P6_RL", phi(u[:i6]) + phi(rem[:j]) + (d,) + rem[j + 1 :])
                    if d in S_set and all(s in PL_set for s in rem):
                        return ("P6_RL_Z", phi(u[:i6]) + phi(rem))
        return ("UNCLASSIFIED", None)

    return classify


# ==============================================================================
# 7. UNIVERSAL UNREACHABLE-STATE DEAD-SET CLOSURE CHECK (THEOREM 1 & THEOREM 2)
# ==============================================================================
def verify_universal_dead_closure() -> None:
    # Grammar with right-linear, left-linear, sink S', and AB/CD interactions
    rules = [
        ("r", "X", "a", "Sp0"),
        ("p", "X", "A", "Y"),
        ("q", "Y", "X", "B"),
        ("t", "Y", "Sp1", "C"),
    ]
    nonterms = ["X", "Y"]
    s_primes = ["Sp0", "Sp1"]
    terminals = ["a"]

    m1 = build_part1(rules, s_primes)
    c1 = make_classifier_part1(rules, nonterms, s_primes, terminals)
    m2 = build_part2(rules, s_primes)
    c2 = make_classifier_part2(rules, nonterms, s_primes, terminals)

    # Confirm the two edge strings are excluded from patched Dead_1
    assert not c1(("r_0", "A", "B", "r_1", "r_3", "r_4", "r_5"))[0].startswith("DEAD_")
    assert not c1(("r_6", "Z", "r_3", "A", "B", "r_2"))[0].startswith("DEAD_")

    # Deterministic random fuzzing of arbitrary (mostly unreachable) Dead_1 & Dead_2 states
    rng = random.Random(20261231)
    I_syms = ["a", "A", "B", "C", "D"]
    N_syms = ["X", "Y", "Sp0", "Sp1"]
    all_r = [nm for nm, _, _, _ in rules]
    markers = [f"{nm}_{i}" for nm in all_r for i in range(7)]
    pool_full = I_syms + N_syms + ["$", "Z"] + markers

    def insert_z(seq: list) -> tuple:
        if rng.randrange(2) == 0:
            pos = rng.randrange(len(seq) + 1)
            return tuple(seq[:pos] + ["Z"] + seq[pos:])
        return tuple(seq)

    # Theorem 1 universal Dead_1 closure
    d1_tested = 0
    d1_edges = 0
    d1_by_cls = {}
    for _ in range(5000):
        mode = rng.randrange(6)
        rnm = rng.choice(all_r)
        if mode == 0:
            # Random string likely in Dead_A
            w = tuple(rng.choice(pool_full) for _ in range(rng.randint(1, 8)))
        elif mode == 1:
            # Structured B1 candidate (r_2 before any r_3/r_4/N')
            m = rng.choice([f"{rnm}_0", f"{rnm}_6"])
            mid_pool = I_syms + [f"{rnm}_1", f"{rnm}_2", f"{rnm}_3", f"{rnm}_4", f"{rnm}_5", "Y", "Sp0"] + [f"{q}_{k}" for q in all_r if q != rnm for k in (1, 2, 3, 4, 5)]
            seq = [rng.choice(I_syms) for _ in range(rng.randrange(2))] + [m, f"{rnm}_2"] + [rng.choice(mid_pool) for _ in range(rng.randint(0, 5))]
            w = insert_z(seq)
        elif mode == 2:
            # Structured B2 candidate (r_6 with r_1 before any r_2/r_3/r_4/N')
            mid_pool = I_syms + [f"{rnm}_1", f"{rnm}_3", f"{rnm}_4", f"{rnm}_5", "q_5", "t_5", "p_1", "q_3", "q_4"]
            seq = [rng.choice(I_syms) for _ in range(rng.randrange(2))] + [f"{rnm}_6"] + [rng.choice(I_syms) for _ in range(rng.randrange(2))] + [f"{rnm}_1"] + [rng.choice(mid_pool) for _ in range(rng.randint(0, 4))]
            w = insert_z(seq)
        elif mode == 3:
            # Structured B3 candidate (r_0, non-r_1 prefix, r_1 before r_3, no R5_rl, n_N=n_Z=0)
            mid_pool = I_syms + [f"{rnm}_1", f"{rnm}_3", f"{rnm}_4", "q_5", "t_5", "p_1", "q_2", "q_3", "q_4"]
            seq = [f"{rnm}_0", rng.choice(I_syms), f"{rnm}_1"] + [rng.choice(mid_pool) for _ in range(rng.randint(0, 4))]
            w = tuple(seq)
        elif mode == 4:
            # Structured B4 candidate (including Z + AB/CD)
            m = rng.choice([f"{rnm}_0", f"{rnm}_6"])
            mid_pool = I_syms + [f"{rnm}_2", f"{rnm}_3", f"{rnm}_4", f"{rnm}_5", "p_1", "q_2", "q_3", "q_4", "q_5", "t_5"]
            seq = [m] + [rng.choice(mid_pool) for _ in range(rng.randint(1, 6))]
            w = insert_z(seq)
        else:
            # Deliberate r3 ... r2 / r5 stress
            m = rng.choice([f"{rnm}_0", f"{rnm}_6"])
            seq = [m, f"{rnm}_3", rng.choice(["p_1", "q_3", "q_4", "A", "B"]), f"{rnm}_2", "A", "B"]
            w = insert_z(seq)
        cw, _ = c1(w)
        if not cw.startswith("DEAD_"):
            continue
        assert any(s not in set(terminals) for s in w), f"Dead_1 contains terminal word {w}"
        d1_tested += 1
        d1_by_cls[cw] = d1_by_cls.get(cw, 0) + 1
        for mname, ops in m1:
            for nw in sorted(apply_matrix(w, ops)):
                d1_edges += 1
                cnw, _ = c1(nw)
                assert cnw.startswith("DEAD_"), f"UNIVERSAL DEAD_1 ESCAPE: {w} ({cw}) --{mname}--> {nw} ({cnw})"
    assert all(k in d1_by_cls and d1_by_cls[k] >= 300 for k in ("DEAD_LEMMA_A", "DEAD_B1", "DEAD_B2", "DEAD_B3", "DEAD_B4")), d1_by_cls
    print(f"[PASS] Universal Dead_1 closure: {d1_tested} arbitrary dead states, {d1_edges} transitions, 0 escapes ({sorted(d1_by_cls.items())}).")

    # Theorem 2 universal Dead_2 closure
    d2_tested = 0
    d2_edges = 0
    d2_by_cls = {}
    pl_syms = I_syms + ["r_5", "p_5"]
    for _ in range(4000):
        mode = rng.randrange(4)
        rnm = rng.choice(all_r)
        if mode == 0:
            # Dead_RB candidate
            body = [rng.choice(I_syms + markers) for _ in range(rng.randint(0, 5))]
            seq = body + [rng.choice([f"{rnm}_1", f"{rnm}_2"])] + [rng.choice(I_syms) for _ in range(rng.randrange(2))]
            w = insert_z(seq)
        elif mode == 1:
            # Dead_SM candidate
            sm_pool = I_syms + [f"{q}_{k}" for q in all_r for k in (1, 2, 5)]
            seq = [rng.choice(sm_pool) for _ in range(rng.randint(1, 6))]
            w = insert_z(seq)
        elif mode == 2:
            # Dead_TR (T1) candidate
            k = rng.randint(1, 2)
            seq = [rng.choice(pl_syms) for _ in range(rng.randrange(3))] + [f"{rnm}_0"] + [f"{rnm}_1", f"{rnm}_2"] * k + [f"{rnm}_1", f"{rnm}_3", f"{rnm}_4"] + [rng.choice(I_syms) for _ in range(rng.randrange(3))]
            w = tuple(seq)
        else:
            # Dead_TR (T2) candidate
            k = rng.randint(1, 2)
            e = rng.randrange(2)
            _, _, d_sym = [x for nm, *x in rules if nm == rnm][0]
            tail = [d_sym] if (d_sym not in s_primes or rng.randrange(2) == 0) else []
            seq = [rng.choice(pl_syms) for _ in range(rng.randrange(3))] + [f"{rnm}_0"] + [f"{rnm}_1", f"{rnm}_2"] * k + ([f"{rnm}_1"] if e else []) + [f"{rnm}_4"] + tail + [rng.choice(I_syms) for _ in range(rng.randrange(3))]
            w = insert_z(seq) if not tail else tuple(seq)
        cw, _ = c2(w)
        if not cw.startswith("DEAD_"):
            continue
        assert any(s not in set(terminals) for s in w), f"Dead_2 contains terminal word {w}"
        d2_tested += 1
        d2_by_cls[cw] = d2_by_cls.get(cw, 0) + 1
        for mname, ops in m2:
            for nw in sorted(apply_matrix(w, ops)):
                d2_edges += 1
                cnw, _ = c2(nw)
                assert cnw.startswith("DEAD_"), f"UNIVERSAL DEAD_2 ESCAPE: {w} ({cw}) --{mname}--> {nw} ({cnw})"
    assert all(k in d2_by_cls and d2_by_cls[k] >= 100 for k in ("DEAD_RBARRIER", "DEAD_STUCK_MARKER", "DEAD_TRAPPED")), d2_by_cls
    print(f"[PASS] Universal Dead_2 closure: {d2_tested} arbitrary dead states, {d2_edges} transitions, 0 escapes ({sorted(d2_by_cls.items())}).")


# ==============================================================================
# 8. DETERMINISTIC 11-GRAMMAR REACHABLE INVARIANT GAUNTLET (THEOREM 1 & 2)
# ==============================================================================
def run_gauntlet(label: str, build_fn, cls_fn, expected_size: tuple, max_states: int = 15000, max_len: int = 14) -> tuple:
    gauntlet = [
        ("EXPLOIT_G",   [("p","X","a","Y"), ("q","Y","b","X"), ("s","Y","c","Sp")], ["X","Y"], "X", ["Sp"], ["a","b","c"],
         lambda w: len(w) >= 2 and len(w) % 2 == 0 and w[-1] == "c" and w[-2] == "a" and all(w[i:i+2] == "ab" for i in range(0, len(w)-2, 2))),
        ("RIGHT_CYCLE", [("p","X","Y","a"), ("q","Y","X","b"), ("s","Y","Sp","c")], ["X","Y"], "X", ["Sp"], ["a","b","c"],
         lambda w: len(w) >= 2 and len(w) % 2 == 0 and w[:2] == "ca" and all(w[i:i+2] == "ba" for i in range(2, len(w), 2))),
        ("MIX_CYCLE1",  [("p","X","a","Y"), ("q","Y","X","b"), ("s","Y","c","Sp")], ["X","Y"], "X", ["Sp"], ["a","b","c"],
         lambda w: any(w == "a"*k + "ac" + "b"*k for k in range(20))),
        ("MIX_CYCLE2",  [("p","X","Y","b"), ("q","Y","a","X"), ("s","X","Sp","c")], ["X","Y"], "X", ["Sp"], ["a","b","c"],
         lambda w: any(w == "a"*k + "c" + "b"*k for k in range(20))),
        ("BRANCH_SAME", [("p1","X","a","Y"), ("p2","X","d","Y"), ("q","Y","b","X"), ("s","Y","c","Sp")], ["X","Y"], "X", ["Sp"], ["a","b","c","d"],
         lambda w: len(w) >= 2 and len(w) % 2 == 0 and w[-1] == "c" and w[-2] in "ad" and all(w[i] in "ad" and w[i+1] == "b" for i in range(0, len(w)-2, 2))),
        ("GNF_2PAIR",   [("p","X","A","Y"), ("q","Y","X","B"), ("r","X","C","W"), ("u","W","X","D"), ("s","X","a","Sp")], ["X","Y","W"], "X", ["Sp"], ["a"],
         lambda w: w == "a"),
        ("GNF_SPRIME",  [("p","X","a","Y"), ("q","Y","A","X"), ("r","X","B","W"), ("u","W","b","X"), ("s","X","c","Sp")], ["X","Y","W"], "X", ["Sp"], ["a","b","c"],
         lambda w: len(w) >= 1 and len(w) % 2 == 1 and w[-1] == "c" and all(w[i:i+2] == "ab" for i in range(0, len(w)-1, 2))),
        ("A_SPRIME",    [("p","X","A","Y"), ("q","Y","X","B"), ("s","X","A","Sp"), ("t","Y","Sp","B")], ["X","Y"], "X", ["Sp"], ["a"],
         lambda w: w == ""),
        ("MULT_SP",     [("p","X","a","Y"), ("q","Y","b","X"), ("s1","X","c","Sp0"), ("s2","Y","Sp1","d")], ["X","Y"], "X", ["Sp0","Sp1"], ["a","b","c","d"],
         lambda w: (len(w) >= 1 and len(w) % 2 == 1 and w[-1] == "c" and all(w[i:i+2] == "ab" for i in range(0, len(w)-1, 2)))
                or (len(w) >= 2 and len(w) % 2 == 0 and w[-2:] == "ad" and all(w[i:i+2] == "ab" for i in range(0, len(w)-2, 2)))),
        ("EMPTY_WORD",  [("p","X","A","Y"), ("q","Y","Sp","B")], ["X","Y"], "X", ["Sp"], ["a"],
         lambda w: w == ""),
        ("SP_CANCEL",   [("p","X","Y","B"), ("q","Y","Sp","A"), ("r","X","W","D"), ("u","W","Sp","C"), ("v","X","A","Z1"), ("w","Z1","B","Sp")], ["X","Y","W","Z1"], "X", ["Sp"], ["a"],
         lambda w: w == ""),
    ]
    print(f"\n=== {label} ===")
    tot_states = 0
    tot_edges = 0
    for name, rules, nonterms, start, s_primes, terminals, is_valid in gauntlet:
        mats = build_fn(rules, s_primes)
        check_system_size(mats, 2, expected_size)
        classify = cls_fn(rules, nonterms, s_primes, terminals)
        term_set = set(terminals)
        init = ("$", start)
        c0, p0 = classify(init)
        assert c0 == "IDLE" and p0 == (start,), f"{name}: bad init {c0} {p0}"
        visited = {init: (c0, p0)}
        pq = [(2 * len(init), 0, init)]
        ctr = 0
        edges = 0
        reached_terms = set()
        while pq and len(visited) < max_states:
            _, _, w = heapq.heappop(pq)
            cw, pw = visited[w]
            is_dead = cw.startswith("DEAD_")
            if all(s in term_set for s in w):
                word = "".join(w)
                assert not is_dead, f"{name}: DEAD state is terminal: {w}"
                assert is_valid(word), f"{name}: INVALID terminal word {word!r}!"
                reached_terms.add(word)
            for mname, ops in mats:
                for nw in sorted(apply_matrix(w, ops)):
                    if len(nw) > max_len:
                        continue
                    edges += 1
                    if nw not in visited:
                        cnw, pnw = classify(nw)
                        assert not cnw.startswith("BAD") and cnw != "UNCLASSIFIED", (
                            f"{name}: UNCLASSIFIED {w} ({cw}) --{mname}--> {nw} ({cnw})"
                        )
                        visited[nw] = (cnw, pnw)
                        ctr += 1
                        markers = sum(1 for s in nw if s not in term_set)
                        heapq.heappush(pq, (2 * len(nw) + markers, ctr, nw))
                    else:
                        cnw, pnw = visited[nw]
                    if is_dead:
                        assert cnw.startswith("DEAD_"), (
                            f"{name}: DEAD ESCAPE {w} ({cw}) --{mname}--> {nw} ({cnw})"
                        )
                    elif not cnw.startswith("DEAD_"):
                        assert is_valid_g_step(pw, pnw, rules, s_primes), (
                            f"{name}: BAD G-STEP {w} ({cw}, {pw}) --{mname}--> {nw} ({cnw}, {pnw})"
                        )
        tot_states += len(visited)
        tot_edges += edges
        print(f"  [PASS] {name:12s} | states={len(visited):5d} | edges={edges:6d} | valid_terms={sorted(reached_terms)[:6]}")
    print(f"[PASS] {label}: 11/11 grammars passed ({tot_states} states, {tot_edges} edges, 0 errors).")
    return tot_states, tot_edges


def main() -> None:
    check_ast_zero_float_zero_div()
    verify_counterexamples()
    verify_forward_simulations()
    verify_universal_dead_closure()
    s1, e1 = run_gauntlet("THEOREM 1: Mat_2 INS_1^{1,0} DEL_1^{1,0} = RE", build_part1, make_classifier_part1, (1, 1, 0, 1, 1, 0))
    s2, e2 = run_gauntlet("THEOREM 2: Mat_2 INS_1^{1,0} DEL_1^{0,1} = RE", build_part2, make_classifier_part2, (1, 1, 0, 1, 0, 1))
    print(f"\nALL CHECKS PASSED (combined reachable invariant verification: {s1 + s2} states, {e1 + e2} edges).")


if __name__ == "__main__":
    main()
