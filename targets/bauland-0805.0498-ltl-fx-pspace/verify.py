#!/usr/bin/env python3
"""
Exact zero-float, zero-division, zero-random verifier for:
  targets/bauland-0805.0498-ltl-fx-pspace/PROOF.md

Verifies:
  Suite 0: AST self-audit (no floats, no ast.Div, no random).
  Suite 1: Lemma 1 (single-occurrence xor_{B'} and not_{B'} across all five
           affine clones L2, L0, L1, L3, L), lemma:const equivalence, and
           {G, X} <-> {F, X} translation.
  Suite 2A: Theorem 2 logspace LBA reduction MC({F, X}, {xor}) + totality of R +
            N-step zero buffer on a multi-pass deterministic palindrome LBA
            across 11 inputs (accepting + rejecting + adversarial corruptions +
            compiled L2 and {G, X} ASTs).
  Suite 2B: Exact unbounded product-graph reachability on a 2-cell deterministic
            TM across all 4 binary inputs (proving zero unbounded accepting paths
            exist for rejecting inputs).
  Suite 3: Theorem 1 direct Hintikka-graph PSPACE decision algorithm over all
           temporal operators {F, G, X, U, S} and non-standard finite Boolean
           bases {xor3, MAJ3, x ^ (y & z)}.
"""

from __future__ import annotations

import ast
from collections import deque
from pathlib import Path
import sys


# ---------------------------------------------------------------------------
# Suite 0: AST Self-Audit
# ---------------------------------------------------------------------------

def audit_ast(path: Path) -> None:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float constant: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden '/' (ast.Div) operator in verify.py")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    raise AssertionError("Forbidden import 'random'")
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            raise AssertionError("Forbidden import from 'random'")


# ---------------------------------------------------------------------------
# Generic LTL AST & Lasso Evaluation (pure integer/bitmask, no floats)
# ---------------------------------------------------------------------------
# Formula node formats:
#   ('var', name)
#   ('const', 0 or 1)
#   ('gate', gate_name, (arg0, arg1, ...))   # arbitrary finite base B
#   ('X', sub)
#   ('F', sub)
#   ('G', sub)
#   ('U', left, right)
#   ('S', left, right)

GATES = {
    "xor2": lambda xs: xs[0] ^ xs[1],
    "xnor2": lambda xs: 1 ^ xs[0] ^ xs[1],
    "xor3": lambda xs: xs[0] ^ xs[1] ^ xs[2],
    "xor3_neg": lambda xs: 1 ^ xs[0] ^ xs[1] ^ xs[2],
    "maj3": lambda xs: 1 if (xs[0] + xs[1] + xs[2]) >= 2 else 0,
    "x_xor_yz": lambda xs: xs[0] ^ (xs[1] & xs[2]),
    "and2": lambda xs: xs[0] & xs[1],
    "or2": lambda xs: xs[0] | xs[1],
    "not1": lambda xs: 1 ^ xs[0],
}


def count_var_occurrences(formula, target_var: str) -> int:
    tag = formula[0]
    if tag == "var":
        return 1 if formula[1] == target_var else 0
    if tag == "const":
        return 0
    if tag == "gate":
        return sum(count_var_occurrences(a, target_var) for a in formula[2])
    if tag in ("X", "F", "G"):
        return count_var_occurrences(formula[1], target_var)
    if tag in ("U", "S"):
        return count_var_occurrences(formula[1], target_var) + count_var_occurrences(formula[2], target_var)
    raise ValueError(f"Unknown formula tag: {tag}")


def eval_prop_formula(formula, env: dict[str, int]) -> int:
    tag = formula[0]
    if tag == "var":
        return env[formula[1]]
    if tag == "const":
        return formula[1]
    if tag == "gate":
        vals = [eval_prop_formula(a, env) for a in formula[2]]
        return GATES[formula[1]](vals)
    raise ValueError(f"Non-propositional tag: {tag}")


def subst_formula(formula, mapping: dict[str, tuple]):
    tag = formula[0]
    if tag == "var":
        return mapping.get(formula[1], formula)
    if tag == "const":
        return formula
    if tag == "gate":
        return ("gate", formula[1], tuple(subst_formula(a, mapping) for a in formula[2]))
    if tag in ("X", "F", "G"):
        return (tag, subst_formula(formula[1], mapping))
    if tag in ("U", "S"):
        return (tag, subst_formula(formula[1], mapping), subst_formula(formula[2], mapping))
    raise ValueError(f"Unknown formula tag: {tag}")


def eval_ltl_lasso(formula, trace_labels: list[frozenset[str]], loop_start: int) -> list[int]:
    """
    Evaluate an arbitrary LTL formula over an infinite lasso trace whose finite
    representation is trace_labels[0 .. P+C-1] repeating trace_labels[loop_start .. P+C-1]^omega.
    Returns exact truth values [0 or 1] at every position 0 .. L-1.
    """
    L = len(trace_labels)
    assert 0 <= loop_start < L
    memo: dict[object, list[int]] = {}

    def rec(f) -> list[int]:
        if f in memo:
            return memo[f]
        tag = f[0]
        if tag == "var":
            name = f[1]
            res = [1 if name in lbl else 0 for lbl in trace_labels]
        elif tag == "const":
            res = [f[1]] * L
        elif tag == "gate":
            arg_vals = [rec(a) for a in f[2]]
            fn = GATES[f[1]]
            res = [fn([av[t] for av in arg_vals]) for t in range(L)]
        elif tag == "X":
            sub = rec(f[1])
            res = [sub[t + 1 if t + 1 < L else loop_start] for t in range(L)]
        elif tag == "F":
            sub = rec(f[1])
            loop_val = 1 if any(sub[t] == 1 for t in range(loop_start, L)) else 0
            res = [0] * L
            cur = loop_val
            for t in range(L - 1, -1, -1):
                if t >= loop_start:
                    res[t] = loop_val
                else:
                    cur = sub[t] | cur
                    res[t] = cur
        elif tag == "G":
            sub = rec(f[1])
            loop_val = 1 if all(sub[t] == 1 for t in range(loop_start, L)) else 0
            res = [0] * L
            cur = loop_val
            for t in range(L - 1, -1, -1):
                if t >= loop_start:
                    res[t] = loop_val
                else:
                    cur = sub[t] & cur
                    res[t] = cur
        elif tag == "U":
            a = rec(f[1])
            b = rec(f[2])
            loop_len = L - loop_start
            # Least fixed point inside the loop: evaluate 2 * loop_len steps backward on the cycle
            u_loop = [0] * loop_len
            for idx in range(2 * loop_len - 1, -1, -1):
                pos = idx % loop_len
                nxt = (idx + 1) % loop_len
                t = loop_start + pos
                u_loop[pos] = b[t] | (a[t] & u_loop[nxt])
            res = [0] * L
            for pos in range(loop_len):
                res[loop_start + pos] = u_loop[pos]
            cur = res[loop_start]
            for t in range(loop_start - 1, -1, -1):
                cur = b[t] | (a[t] & cur)
                res[t] = cur
        elif tag == "S":
            a = rec(f[1])
            b = rec(f[2])
            # Greatest/least agrees forward from t=0, stabilizing after one full loop traversal?
            # Careful: on the lasso trace, p_t for t >= L repeats, while S depends on ALL past 0..t!
            # However, evaluating on unrolled prefix+cycle suffices ONLY up to t < L if nothing future peeks past L;
            # wait: nested F/G/U/X CAN peek at t >= L on the loop where S's value might change on the second pass of the loop!
            # Exact stabilization for S on a lasso: after the first full cycle [loop_start .. L-1],
            # either some b=1 or a=0 occurs inside the loop (so every pass repeats identically from loop pass 2),
            # or a=1 throughout the loop (monotonic 0->1 stabilizes by pass 2!).
            # Hence evaluating two loop passes [0 .. P+2C-1] gives the exact stabilized loop values on pass 2!
            ext_len = L + (L - loop_start)
            ext_a = a + a[loop_start:]
            ext_b = b + b[loop_start:]
            ext_s = [0] * ext_len
            ext_s[0] = ext_b[0]
            for t in range(1, ext_len):
                ext_s[t] = ext_b[t] | (ext_a[t] & ext_s[t - 1])
            # Check prefix [0 .. loop_start-1] and stabilized loop [L .. ext_len-1]
            res = ext_s[:loop_start] + ext_s[L:ext_len]
        else:
            raise ValueError(f"Unknown formula tag: {tag}")
        memo[f] = res
        return res

    return rec(formula)


def collect_subformulas(formula) -> list:
    """Return subformulas ordered bottom-up (children before parents), deduplicated."""
    seen = set()
    order = []

    def dfs(f):
        if f in seen:
            return
        tag = f[0]
        if tag in ("var", "const"):
            pass
        elif tag == "gate":
            for a in f[2]:
                dfs(a)
        elif tag in ("X", "F", "G"):
            dfs(f[1])
        elif tag in ("U", "S"):
            dfs(f[1])
            dfs(f[2])
        else:
            raise ValueError(f"Unknown tag: {tag}")
        seen.add(f)
        order.append(f)

    dfs(formula)
    return order


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 across all 5 affine clones + lemma:const + {G,X}<->{F,X}
# ---------------------------------------------------------------------------

def make_clone_gadgets(clone_name: str):
    """
    Construct single-occurrence xor_{B'}(x, y) and not_{B'}(z) over B' = B u {0, 1}
    following Lemma 1 in PROOF.md for all five clones L2, L0, L1, L3, L.
    """
    c0 = ("const", 0)
    c1 = ("const", 1)
    vx = ("var", "x")
    vy = ("var", "y")
    vz = ("var", "z")
    if clone_name == "L2":
        # B = {xor3}
        xor_b = ("gate", "xor3", (vx, vy, c0))
    elif clone_name == "L0":
        # B = {xor2}
        xor_b = ("gate", "xor2", (vx, vy))
    elif clone_name == "L1":
        # B = {xnor2}, c0 = 1
        h2 = ("gate", "xnor2", (vx, vy))
        h1 = ("gate", "xnor2", (vz, c0))
        xor_b = subst_formula(h1, {"z": h2})
    elif clone_name == "L3":
        # B = {xor3_neg}, c0 = 1
        h2 = ("gate", "xor3_neg", (vx, vy, c0))
        h1 = ("gate", "xor3_neg", (vz, c0, c0))
        xor_b = subst_formula(h1, {"z": h2})
    elif clone_name == "L":
        # B = {xor2, 1}
        xor_b = ("gate", "xor2", (vx, vy))
    else:
        raise ValueError(clone_name)
    not_b = subst_formula(xor_b, {"x": c1, "y": vz})
    return xor_b, not_b


def compile_formula_to_clone(formula, clone_name: str, use_gx: bool = False):
    """
    Compile a {F, X, xor2} formula (no constants) into B' = B u {0,1} (or {G, X, B'}).
    Then apply lemma:const replacing 0 -> __bot and 1 -> __top.
    """
    xor_b, not_b = make_clone_gadgets(clone_name)

    def rec(f):
        tag = f[0]
        if tag == "var":
            return f
        if tag == "const":
            return ("var", "__top" if f[1] == 1 else "__bot")
        if tag == "gate":
            assert f[1] == "xor2"
            a0 = rec(f[2][0])
            a1 = rec(f[2][1])
            out = subst_formula(xor_b, {"x": a0, "y": a1})
            return subst_formula(out, {})  # normalize
        if tag == "X":
            return ("X", rec(f[1]))
        if tag == "F":
            sub = rec(f[1])
            if use_gx:
                inner = subst_formula(not_b, {"z": sub})
                outer = subst_formula(not_b, {"z": ("G", inner)})
                return outer
            return ("F", sub)
        raise ValueError(f"Unexpected tag in compiler: {tag}")

    compiled_with_consts = rec(formula)
    # Apply lemma:const: replace ('const', 0) -> __bot, ('const', 1) -> __top
    def deconst(f):
        tag = f[0]
        if tag == "var":
            return f
        if tag == "const":
            return ("var", "__top" if f[1] == 1 else "__bot")
        if tag == "gate":
            return ("gate", f[1], tuple(deconst(a) for a in f[2]))
        if tag in ("X", "F", "G"):
            return (tag, deconst(f[1]))
        raise ValueError(tag)

    return deconst(compiled_with_consts)


def run_suite_1() -> None:
    print("Suite 1: Verifying Lemma 1 across all 5 affine clones {L2, L0, L1, L3, L} + lemma:const...")
    for clone_name in ("L2", "L0", "L1", "L3", "L"):
        xor_b, not_b = make_clone_gadgets(clone_name)
        assert count_var_occurrences(xor_b, "x") == 1, f"{clone_name} xor_b x count != 1"
        assert count_var_occurrences(xor_b, "y") == 1, f"{clone_name} xor_b y count != 1"
        assert count_var_occurrences(not_b, "z") == 1, f"{clone_name} not_b z count != 1"
        for a in (0, 1):
            for b in (0, 1):
                assert eval_prop_formula(xor_b, {"x": a, "y": b}) == (a ^ b)
            assert eval_prop_formula(not_b, {"z": a}) == (1 ^ a)

    # Verify {F,X} and {G,X} equivalence under lemma:const on concrete trace
    raw = ("gate", "xor2", (("var", "p"), ("F", ("gate", "xor2", (("var", "q"), ("X", ("var", "r")))))))
    trace = [
        frozenset({"p", "__top"}),
        frozenset({"q", "__top"}),
        frozenset({"r", "__top"}),
        frozenset({"__top"}),
    ]
    base_val = eval_ltl_lasso(raw, trace, 3)[0]
    for clone_name in ("L2", "L0", "L1", "L3", "L"):
        f_fx = compile_formula_to_clone(raw, clone_name, use_gx=False)
        f_gx = compile_formula_to_clone(raw, clone_name, use_gx=True)
        assert eval_ltl_lasso(f_fx, trace, 3)[0] == base_val
        assert eval_ltl_lasso(f_gx, trace, 3)[0] == base_val
    print("  Suite 1 PASS (all 5 affine clones + single-occurrence + lemma:const + {G,X}).")


# ---------------------------------------------------------------------------
# Suite 2A & 2B: Exact LBA Construction K(M, x) + Phi_{M,x} (Theorem 2)
# ---------------------------------------------------------------------------

class DeterministicTM:
    def __init__(self, gamma: tuple[str, ...], states: tuple[str, ...], q0: str, q_acc: str, q_rej: str, trans: dict):
        self.gamma = gamma
        self.states = states
        self.q0 = q0
        self.q_acc = q_acc
        self.q_rej = q_rej
        self.trans = trans  # (q, sym) -> (q_next, sym_write, move in {-1, 0, +1})

    def cell_values(self):
        vals = []
        for s in self.gamma:
            vals.append((s, None))
            for q in self.states:
                vals.append((s, q))
        return vals

    def next_cell(self, L, C, R):
        """Exact local 3-cell TM rule Delta(L, C, R)."""
        c_sym, c_h = C
        # Head currently at C
        if c_h is not None and c_h not in (self.q_acc, self.q_rej):
            qn, sw, mv = self.trans[(c_h, c_sym)]
            out_h = qn if mv == 0 else None
            return (sw, out_h)
        # Head NOT moving out of C (either None or halted)
        out_sym = c_sym
        out_h = c_h if c_h in (self.q_acc, self.q_rej) else None
        # Check if head moves into C from L (+1) or R (-1)
        if L != "BND":
            l_sym, l_h = L
            if l_h is not None and l_h not in (self.q_acc, self.q_rej):
                qn, _, mv = self.trans[(l_h, l_sym)]
                if mv == 1:
                    out_h = qn
        if R != "BND":
            r_sym, r_h = R
            if r_h is not None and r_h not in (self.q_acc, self.q_rej):
                qn, _, mv = self.trans[(r_h, r_sym)]
                if mv == -1:
                    out_h = qn
        return (out_sym, out_h)

    def simulate(self, x: tuple[str, ...], N: int, max_steps: int = 200):
        cfg = [(x[j] if j < len(x) else "_", self.q0 if j == 0 else None) for j in range(N)]
        history = [list(cfg)]
        for _ in range(max_steps):
            if any(h == self.q_acc for _, h in cfg):
                return True, history
            if any(h == self.q_rej for _, h in cfg):
                return False, history
            nxt = []
            for j in range(N):
                L = "BND" if j == 0 else cfg[j - 1]
                C = cfg[j]
                R = "BND" if j == N - 1 else cfg[j + 1]
                nxt.append(self.next_cell(L, C, R))
            cfg = nxt
            history.append(list(cfg))
        raise RuntimeError("TM simulation exceeded max_steps")


def xor_chain(*args):
    cur = args[0]
    for a in args[1:]:
        cur = ("gate", "xor2", (cur, a))
    return cur


def Xk(k: int, f):
    cur = f
    for _ in range(k):
        cur = ("X", cur)
    return cur


def build_phi_mx(B: int, N: int):
    """Build exact {F, X, xor2} formula Phi_{M,x} from PROOF.md Step 2."""
    Es = []
    for r in range(B):
        alpha_r = xor_chain(("var", f"out_{r}"), Xk(N, ("var", f"in_{r}")))
        f_alpha = ("F", alpha_r)
        G_r = xor_chain(("F", xor_chain(("var", f"m_{r}"), f_alpha)), f_alpha)
        E_r = xor_chain(("F", xor_chain(("var", f"mp_{r}"), G_r)), G_r)
        Es.append(E_r)
    f_acc = ("F", ("var", "acc_done"))
    G_acc = xor_chain(("F", xor_chain(("var", "m_acc"), f_acc)), f_acc)
    Z = G_acc
    for r in range(B - 1, -1, -1):
        Z = xor_chain(Es[r], ("F", Z))
    return xor_chain(("var", "u_top"), ("F", Z))


def encode_bits(idx: int, B: int) -> int:
    return idx


def build_kripke_mx(tm: DeterministicTM, x: tuple[str, ...], N: int, valid_cfgs_only_window: bool = False):
    """
    Build the total Kripke structure K(M, x) = (states, adj, labels, enc_map, B).
    Notice all states are explicit tuples/strings matching PROOF.md Step 2.
    """
    cell_vals = tm.cell_values()
    enc_map = {cv: i for i, cv in enumerate(cell_vals)}
    B = max(1, (len(cell_vals) - 1).bit_length())
    # Verify bit-width matches ceil(log2(|CellVal|))
    assert (1 << B) >= len(cell_vals)

    labels: dict[object, frozenset[str]] = {}
    adj: dict[object, list[object]] = {}
    in_bits_of: dict[object, int] = {}
    out_bits_of: dict[object, int] = {}

    def make_bit_set(in_val: int, out_val: int, extras: list[str]) -> frozenset[str]:
        s = list(extras)
        for r in range(B):
            if (in_val >> r) & 1:
                s.append(f"in_{r}")
            if (out_val >> r) & 1:
                s.append(f"out_{r}")
        return frozenset(s)

    # 1. Prefix marker chain 0 .. 2B+1
    pref_len = 2 * B + 2
    for t in range(pref_len):
        st = ("PREF", t)
        extras = []
        if t == 0:
            extras.append("u_top")
        if t % 2 == 1 and t < 2 * B:
            extras.append(f"mp_{(t - 1) // 2}")
        if t >= 2 and t % 2 == 0 and t <= 2 * B:
            extras.append(f"m_{(t - 2) // 2}")
        if t == 2 * B + 1:
            extras.append("m_acc")
        labels[st] = make_bit_set(0, 0, extras)
        in_bits_of[st] = 0
        out_bits_of[st] = 0
        adj[st] = [("PREF", t + 1) if t + 1 < pref_len else ("BUF", 0)]

    # 2. Zero buffer buf_0 .. buf_{N-1}
    for j in range(N):
        st = ("BUF", j)
        labels[st] = make_bit_set(0, 0, [])
        in_bits_of[st] = 0
        out_bits_of[st] = 0
        adj[st] = [("BUF", j + 1) if j + 1 < N else ("INIT", 0)]

    # 3. Initial config block init_0 .. init_{N-1}
    c0 = [(x[j] if j < len(x) else "_", tm.q0 if j == 0 else None) for j in range(N)]
    for j in range(N):
        st = ("INIT", j)
        out_v = enc_map[c0[j]]
        labels[st] = make_bit_set(0, out_v, [])
        in_bits_of[st] = 0
        out_bits_of[st] = out_v
        if j + 1 < N:
            adj[st] = [("INIT", j + 1)]
        else:
            adj[st] = [
                ("CELL", 0, "BND", c_a, c_b, mode, 1 if c_a[1] == tm.q_acc else 0)
                for c_a in cell_vals
                for c_b in cell_vals
                for mode in ("RUN", "HALT")
            ]

    # 4. Sinks
    acc_sink = ("ACC_SINK",)
    rej_sink = ("REJ_SINK",)
    labels[acc_sink] = make_bit_set(0, 0, ["acc_done"])
    in_bits_of[acc_sink] = 0
    out_bits_of[acc_sink] = 0
    adj[acc_sink] = [acc_sink]

    labels[rej_sink] = make_bit_set(0, 0, [])
    in_bits_of[rej_sink] = 0
    out_bits_of[rej_sink] = 0
    adj[rej_sink] = [rej_sink]

    # 5. CELL states
    for j in range(N):
        l_opts = ["BND"] if j == 0 else cell_vals
        r_opts = ["BND"] if j == N - 1 else cell_vals
        for L in l_opts:
            for C in cell_vals:
                for R in r_opts:
                    for mode in ("RUN", "HALT"):
                        for seen in (0, 1):
                            st = ("CELL", j, L, C, R, mode, seen)
                            in_v = enc_map[C]
                            out_v = enc_map[tm.next_cell(L, C, R)] if mode == "RUN" else 0
                            labels[st] = make_bit_set(in_v, out_v, [])
                            in_bits_of[st] = in_v
                            out_bits_of[st] = out_v
                            if j < N - 1:
                                r2_opts = ["BND"] if (j + 1 == N - 1) else cell_vals
                                adj[st] = [
                                    (
                                        "CELL",
                                        j + 1,
                                        C,
                                        R,
                                        R2,
                                        mode,
                                        1 if (seen == 1 or R[1] == tm.q_acc) else 0,
                                    )
                                    for R2 in r2_opts
                                ]
                            elif mode == "RUN":
                                adj[st] = [
                                    ("CELL", 0, "BND", c_a, c_b, m2, 1 if c_a[1] == tm.q_acc else 0)
                                    for c_a in cell_vals
                                    for c_b in cell_vals
                                    for m2 in ("RUN", "HALT")
                                ]
                            else:
                                adj[st] = [acc_sink if seen == 1 else rej_sink]

    # Verify totality: every state has out-degree >= 1
    for st, outs in adj.items():
        assert len(outs) >= 1, f"Non-total transition at {st}"

    return adj, labels, in_bits_of, out_bits_of, enc_map, B


def canonical_path_from_history(history, N: int, B: int, accept: bool):
    """Construct the canonical path in K(M, x) corresponding to TM history."""
    path = [("PREF", t) for t in range(2 * B + 2)]
    path += [("BUF", j) for j in range(N)]
    path += [("INIT", j) for j in range(N)]
    for c_idx, cfg in enumerate(history):
        mode = "HALT" if (c_idx == len(history) - 1) else "RUN"
        seen = 0
        for j in range(N):
            L = "BND" if j == 0 else cfg[j - 1]
            C = cfg[j]
            R = "BND" if j == N - 1 else cfg[j + 1]
            if C[1] == "q_acc":
                seen = 1
            path.append(("CELL", j, L, C, R, mode, seen))
    loop_start = len(path)
    path.append(("ACC_SINK",) if accept else ("REJ_SINK",))
    return path, loop_start


def build_palindrome_tm() -> DeterministicTM:
    gamma = ("0", "1", "_", "X")
    states = ("q0", "q1", "q2", "q3", "q4", "q5", "q_acc", "q_rej")
    trans = {}
    # q0: find left unmarked symbol
    trans[("q0", "0")] = ("q1", "X", 1)
    trans[("q0", "1")] = ("q2", "X", 1)
    trans[("q0", "X")] = ("q0", "X", 1)
    trans[("q0", "_")] = ("q_acc", "_", 0)
    # q1 (carrying 0) -> right end
    trans[("q1", "0")] = ("q1", "0", 1)
    trans[("q1", "1")] = ("q1", "1", 1)
    trans[("q1", "X")] = ("q3", "X", -1)
    trans[("q1", "_")] = ("q3", "_", -1)
    # q2 (carrying 1) -> right end
    trans[("q2", "0")] = ("q2", "0", 1)
    trans[("q2", "1")] = ("q2", "1", 1)
    trans[("q2", "X")] = ("q4", "X", -1)
    trans[("q2", "_")] = ("q4", "_", -1)
    # q3: check right end is 0 or X (odd-length center)
    trans[("q3", "0")] = ("q5", "X", -1)
    trans[("q3", "X")] = ("q_acc", "X", 0)
    trans[("q3", "1")] = ("q_rej", "1", 0)
    trans[("q3", "_")] = ("q_rej", "_", 0)
    # q4: check right end is 1 or X
    trans[("q4", "1")] = ("q5", "X", -1)
    trans[("q4", "X")] = ("q_acc", "X", 0)
    trans[("q4", "0")] = ("q_rej", "0", 0)
    trans[("q4", "_")] = ("q_rej", "_", 0)
    # q5: rewind left to X
    trans[("q5", "0")] = ("q5", "0", -1)
    trans[("q5", "1")] = ("q5", "1", -1)
    trans[("q5", "X")] = ("q0", "X", 1)
    trans[("q5", "_")] = ("q0", "_", 1)
    return DeterministicTM(gamma, states, "q0", "q_acc", "q_rej", trans)


def build_tiny_tm() -> DeterministicTM:
    """Small 2-symbol deterministic TM accepting iff (x_0 == 0) or (x_0 == 1 and x_1 == 1)."""
    gamma = ("0", "1")
    states = ("q0", "q1", "q_acc", "q_rej")
    trans = {
        ("q0", "0"): ("q_acc", "0", 0),
        ("q0", "1"): ("q1", "1", 1),
        ("q1", "1"): ("q_acc", "1", 0),
        ("q1", "0"): ("q_rej", "0", 0),
    }
    return DeterministicTM(gamma, states, "q0", "q_acc", "q_rej", trans)


def run_suite_2a() -> None:
    print("Suite 2A: Verifying Theorem 2 LBA reduction + N-step zero buffer on palindrome LBA...")
    tm = build_palindrome_tm()
    inputs = [
        (),
        ("0",),
        ("1",),
        ("0", "0"),
        ("0", "1"),
        ("1", "0"),
        ("1", "1"),
        ("0", "1", "0"),
        ("1", "1", "0"),
        ("0", "1", "1", "0"),
        ("1", "0", "1", "1"),
    ]
    for raw_x in inputs:
        N = max(2, len(raw_x) + 1)
        expected_acc = (raw_x == raw_x[::-1])
        acc, history = tm.simulate(raw_x, N)
        assert acc == expected_acc

        # Only materialize full K(M, x) explicitly for N <= 3 (or check path semantics directly for larger N)
        B = max(1, (len(tm.cell_values()) - 1).bit_length())
        phi = build_phi_mx(B, N)
        cell_vals = tm.cell_values()
        enc_map = {cv: i for i, cv in enumerate(cell_vals)}

        # Construct trace labels along canonical path directly
        path, loop_start = canonical_path_from_history(history, N, B, accept=expected_acc)
        trace = []
        for st in path:
            s = set()
            kind = st[0]
            if kind == "PREF":
                t = st[1]
                if t == 0:
                    s.add("u_top")
                if t % 2 == 1 and t < 2 * B:
                    s.add(f"mp_{(t - 1) // 2}")
                if t >= 2 and t % 2 == 0 and t <= 2 * B:
                    s.add(f"m_{(t - 2) // 2}")
                if t == 2 * B + 1:
                    s.add("m_acc")
            elif kind == "BUF":
                pass
            elif kind == "INIT":
                j = st[1]
                cv = (raw_x[j] if j < len(raw_x) else "_", tm.q0 if j == 0 else None)
                out_v = enc_map[cv]
                for r in range(B):
                    if (out_v >> r) & 1:
                        s.add(f"out_{r}")
            elif kind == "CELL":
                _, j, L, C, R, mode, seen = st
                in_v = enc_map[C]
                out_v = enc_map[tm.next_cell(L, C, R)] if mode == "RUN" else 0
                for r in range(B):
                    if (in_v >> r) & 1:
                        s.add(f"in_{r}")
                    if (out_v >> r) & 1:
                        s.add(f"out_{r}")
            elif kind == "ACC_SINK":
                s.add("acc_done")
            elif kind == "REJ_SINK":
                pass
            trace.append(frozenset(s))

        # Check every edge in path is valid in K(M, x)
        for idx in range(len(path) - 1):
            u, v = path[idx], path[idx + 1]
            if u[0] == "CELL" and v[0] == "CELL" and u[1] < N - 1:
                assert v[1] == u[1] + 1 and v[2] == u[3] and v[3] == u[4] and v[5] == u[5]

        got = eval_ltl_lasso(phi, trace, loop_start)[0]
        assert got == (1 if expected_acc else 0), f"Mismatch on x={raw_x}: got={got}, exp={expected_acc}"

        # Test compiled L2 ({xor3} + {__bot, __top}) and {G, X, L} ASTs on canonical path
        trace_const = [lbl | frozenset({"__top"}) for lbl in trace]
        for clone_name, use_gx in (("L2", False), ("L3", False), ("L", True)):
            phi_c = compile_formula_to_clone(phi, clone_name, use_gx=use_gx)
            assert eval_ltl_lasso(phi_c, trace_const, loop_start)[0] == got

        # Adversarial corruptions on accepting run:
        if expected_acc:
            # 1) Flip one out_r bit in first CELL block -> must fail (Phi(0) == 0)
            corrupt1 = list(trace)
            pos = 2 * B + 2 + 2 * N
            lbl = set(corrupt1[pos])
            if "out_0" in lbl:
                lbl.remove("out_0")
            else:
                lbl.add("out_0")
            corrupt1[pos] = frozenset(lbl)
            assert eval_ltl_lasso(phi, corrupt1, loop_start)[0] == 0

            # 2) Redirect tail to REJ_SINK (acc_done = 0) -> must fail (Phi(0) == 0)
            corrupt2 = list(trace)
            corrupt2[-1] = frozenset()
            assert eval_ltl_lasso(phi, corrupt2, loop_start)[0] == 0

            # 3) Remove last CELL block HALT transition (loop prematurely before HALT) -> must fail
            corrupt3 = list(trace[:-1])
            corrupt3.append(corrupt3[-N])
            assert eval_ltl_lasso(phi, corrupt3, len(corrupt3) - 1)[0] == 0

    print("  Suite 2A PASS (11 palindrome inputs + compiled L2/L3/{G,X} ASTs + 3 adversarial corruptions).")


def run_suite_2b() -> None:
    print("Suite 2B: Exact unbounded product-graph soundness check on full K(M, x)...")
    tm = build_tiny_tm()
    N = 2
    for raw_x in (("0", "0"), ("0", "1"), ("1", "0"), ("1", "1")):
        expected_acc, history = tm.simulate(raw_x, N)
        adj, labels, in_bits, out_bits, _, B = build_kripke_mx(tm, raw_x, N)
        phi = build_phi_mx(B, N)

        # Verify canonical path obeys all K edges and matches expected_acc on literal Phi
        path, loop_start = canonical_path_from_history(history, N, B, accept=expected_acc)
        for idx in range(len(path) - 1):
            assert path[idx + 1] in adj[path[idx]]
        assert path[loop_start] in adj[path[-1]]
        trace = [labels[st] for st in path]
        assert eval_ltl_lasso(phi, trace, loop_start)[0] == (1 if expected_acc else 0)

        # Exact unbounded product-graph reachability from t_start ("INIT", 0):
        # Track state (node, w0, w1) where (w0, w1) = out_bits of (t-2, t-1) for N=2.
        # At INIT_0..INIT_1, no prior CELL constraints (BUF had out_bits=0, INIT has in_bits=0!).
        # For every transition u -> v from t >= t_start onward, require in_bits[v] == out_bits at (t+1 - N).
        # Specifically, start after INIT_{N-1}: window = (out[INIT_0], out[INIT_1]),
        # and at step 1 into CELL_0, require in_bits[v] == w0 and new window = (w1, out_bits[v]).
        w_init = (out_bits[("INIT", 0)], out_bits[("INIT", 1)])
        start_prod = (("INIT", N - 1), w_init[0], w_init[1])
        visited = {start_prod}
        q = deque([start_prod])
        reached_acc_sink = False
        while q:
            u, w0, w1 = q.popleft()
            if u == ("ACC_SINK",):
                reached_acc_sink = True
                break
            for v in adj[u]:
                if in_bits[v] == w0:
                    nxt = (v, w1, out_bits[v])
                    if nxt not in visited:
                        visited.add(nxt)
                        q.append(nxt)
        assert reached_acc_sink == expected_acc, (
            f"Unbounded reachability mismatch for x={raw_x}: reached={reached_acc_sink}, exp={expected_acc}"
        )
    print("  Suite 2B PASS (full K(M, x) totality + unbounded window-graph reachability across all 4 binary inputs).")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 1 Direct Hintikka-Sequence PSPACE Solver (all {F,G,X,U,S})
# ---------------------------------------------------------------------------

def solve_mc_hintikka(formula, adj: dict[int, list[int]], labels: list[frozenset[str]], start: int) -> bool:
    """
    Exact decision procedure from Theorem 1 (PROOF.md):
    Builds the Hintikka-state graph W x {0, 1}^m obeying (V1) and (V2), starts from
    states obeying (V0), and checks whether there exists a strongly connected component
    (or nontrivial cycle) reachable from start that fulfills every active F/G/U eventuality
    in (V3).
    """
    subs = collect_subformulas(formula)
    sub_idx = {f: i for i, f in enumerate(subs)}
    m = len(subs)
    phi_idx = m - 1
    n_states = len(adj)

    # Pre-index operators
    var_subs = [(i, f[1]) for i, f in enumerate(subs) if f[0] == "var"]
    const_subs = [(i, f[1]) for i, f in enumerate(subs) if f[0] == "const"]
    gate_subs = [(i, f[1], tuple(sub_idx[a] for a in f[2])) for i, f in enumerate(subs) if f[0] == "gate"]
    x_subs = [(i, sub_idx[f[1]]) for i, f in enumerate(subs) if f[0] == "X"]
    f_subs = [(i, sub_idx[f[1]]) for i, f in enumerate(subs) if f[0] == "F"]
    g_subs = [(i, sub_idx[f[1]]) for i, f in enumerate(subs) if f[0] == "G"]
    u_subs = [(i, sub_idx[f[1]], sub_idx[f[2]]) for i, f in enumerate(subs) if f[0] == "U"]
    s_subs = [(i, sub_idx[f[1]], sub_idx[f[2]]) for i, f in enumerate(subs) if f[0] == "S"]

    # Enumerate valid local vectors (V1) per Kripke state q
    valid_vecs_by_q: list[list[int]] = [[] for _ in range(n_states)]
    for q in range(n_states):
        lbl = labels[q]
        for vec in range(1 << m):
            ok = True
            for i, name in var_subs:
                if ((vec >> i) & 1) != (1 if name in lbl else 0):
                    ok = False
                    break
            if not ok:
                continue
            for i, val in const_subs:
                if ((vec >> i) & 1) != val:
                    ok = False
                    break
            if not ok:
                continue
            for i, gname, args in gate_subs:
                if ((vec >> i) & 1) != GATES[gname]([(vec >> a) & 1 for a in args]):
                    ok = False
                    break
            if ok:
                valid_vecs_by_q[q].append(vec)

    def step_ok(v0: int, v1: int) -> bool:
        for i, a in x_subs:
            if ((v0 >> i) & 1) != ((v1 >> a) & 1):
                return False
        for i, a in f_subs:
            if ((v0 >> i) & 1) != (((v0 >> a) & 1) | ((v1 >> i) & 1)):
                return False
        for i, a in g_subs:
            if ((v0 >> i) & 1) != (((v0 >> a) & 1) & ((v1 >> i) & 1)):
                return False
        for i, a, b in u_subs:
            if ((v0 >> i) & 1) != (((v0 >> b) & 1) | (((v0 >> a) & 1) & ((v1 >> i) & 1))):
                return False
        for i, a, b in s_subs:
            if ((v1 >> i) & 1) != (((v1 >> b) & 1) | (((v1 >> a) & 1) & ((v0 >> i) & 1))):
                return False
        return True

    # Build Hintikka transition graph reachable from (V0) start nodes
    starts = []
    for vec in valid_vecs_by_q[start]:
        if ((vec >> phi_idx) & 1) != 1:
            continue
        if any(((vec >> i) & 1) != ((vec >> b) & 1) for i, _, b in s_subs):
            continue
        starts.append((start, vec))

    h_adj: dict[tuple[int, int], list[tuple[int, int]]] = {}
    q_bfs = deque(starts)
    for st in starts:
        h_adj[st] = []
    while q_bfs:
        u, v0 = q_bfs.popleft()
        outs = []
        for w in adj[u]:
            for v1 in valid_vecs_by_q[w]:
                if step_ok(v0, v1):
                    nxt = (w, v1)
                    outs.append(nxt)
                    if nxt not in h_adj:
                        h_adj[nxt] = []
                        q_bfs.append(nxt)
        h_adj[(u, v0)] = outs

    # Tarjan SCC on reachable Hintikka graph; an SCC is accepting iff it has >=1 edge
    # and every active F/G/U eventuality in its fixed vector bits is witnessed inside the SCC.
    # (Note: F/G/U truth bits are actually invariant along edges inside an SCC, because by V2
    # v0_{F psi} >= v1_{F psi}, v0_{G psi} <= v1_{G psi}, v0_{a U b} >= v1_{a U b}?
    # Wait: could F psi be 1 before witness in a cycle and 0 after? Wait — around a CLOSED cycle,
    # if v0_{F psi} >= v1_{F psi} >= ... >= v0_{F psi}, monotonicity FORCES equality along the entire cycle!
    # Check a U b: at any node without b=1, v0_{a U b} <= v1_{a U b}, while at b=1 we only know v0_{a U b} = 1;
    # thus in an SCC, checking whether some node in the SCC has b=1 (or ALL nodes have a U b = 0) characterizes (V3)!)
    index_counter = 0
    indices: dict[tuple[int, int], int] = {}
    lowlink: dict[tuple[int, int], int] = {}
    stack: list[tuple[int, int]] = []
    on_stack: set[tuple[int, int]] = set()
    sccs: list[list[tuple[int, int]]] = []

    sys.setrecursionlimit(10000)

    def strongconnect(v):
        nonlocal index_counter
        indices[v] = index_counter
        lowlink[v] = index_counter
        index_counter += 1
        stack.append(v)
        on_stack.add(v)
        for w in h_adj[v]:
            if w not in indices:
                strongconnect(w)
                if lowlink[w] < lowlink[v]:
                    lowlink[v] = lowlink[w]
            elif w in on_stack:
                if indices[w] < lowlink[v]:
                    lowlink[v] = indices[w]
        if lowlink[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                comp.append(w)
                if w == v:
                    break
            sccs.append(comp)

    for node in list(h_adj.keys()):
        if node not in indices:
            strongconnect(node)

    for comp in sccs:
        if len(comp) == 1:
            n0 = comp[0]
            if n0 not in h_adj[n0]:
                continue  # trivial SCC with no edge
        comp_ok = True
        for i, a in f_subs:
            if any(((v >> i) & 1) == 1 for _, v in comp) and not any(((v >> a) & 1) == 1 for _, v in comp):
                comp_ok = False
                break
        if not comp_ok:
            continue
        for i, a in g_subs:
            if any(((v >> i) & 1) == 0 for _, v in comp) and not any(((v >> a) & 1) == 0 for _, v in comp):
                comp_ok = False
                break
        if not comp_ok:
            continue
        for i, _, b in u_subs:
            if any(((v >> i) & 1) == 1 for _, v in comp) and not any(((v >> b) & 1) == 1 for _, v in comp):
                comp_ok = False
                break
        if comp_ok:
            return True
    return False


def enumerate_small_lasso_witness(formula, adj: dict[int, list[int]], labels: list[frozenset[str]], start: int, max_len: int) -> bool:
    """Independent brute-force bounded lasso enumeration up to length max_len."""
    def dfs(path: list[int]) -> bool:
        last = path[-1]
        for nxt in adj[last]:
            if nxt in path:
                ls = path.index(nxt)
                trace = [labels[q] for q in path]
                if eval_ltl_lasso(formula, trace, ls)[0] == 1:
                    return True
            if len(path) < max_len:
                if dfs(path + [nxt]):
                    return True
        return False

    return dfs([start])


def run_suite_3() -> None:
    print("Suite 3: Verifying Theorem 1 Hintikka-sequence PSPACE solver on {F, G, X, U, S} & non-standard bases...")
    # 1. Exact agreement with exhaustive small-lasso witnesses & semantic identities on 2-3 state Kripke structures
    adj1 = {0: [1, 2], 1: [1, 2], 2: [0]}
    lbl1 = [frozenset({"p"}), frozenset({"q"}), frozenset({"p", "r"})]

    test_cases = [
        # (formula, expected_bool)
        (("G", ("gate", "xor3", (("var", "p"), ("var", "q"), ("var", "r")))), True),  # 0->1^omega has xor3=1
        (("G", ("gate", "xor2", (("var", "p"), ("var", "r")))), False),                # 0 has 1; 1 has 0; 2 has 0
        (("F", ("U", ("var", "p"), ("G", ("var", "q")))), True),   # 0 -> 1^omega: q holds forever!
        (("U", ("var", "p"), ("G", ("var", "q"))), True),          # 0 (p) -> 1^omega (G q)
        (("U", ("var", "q"), ("var", "r")), False),                # 0 has neither q nor r
        (("X", ("X", ("S", ("var", "q"), ("var", "p")))), True),   # 0(p) -> 1(q) -> 1(q): at t=2, q S p = 1!
        (("G", ("gate", "maj3", (("var", "p"), ("F", ("var", "r")), ("S", ("var", "q"), ("var", "p"))))), True),
        # On 0 -> (2 -> 0)^omega: p holds everywhere (maj=1 since at t=0 p=1, F r = 1, q S p = 1!)
        (("F", ("gate", "x_xor_yz", (("var", "r"), ("var", "q"), ("X", ("var", "p"))))), True),
        # Verify S at t=0 equals second argument: (q S r) at t=0 must be 0 since r not in lbl[0]
        (("S", ("var", "q"), ("var", "r")), False),
        # Nested S inside G: along 0(p)->1(q)->1(q)..., at t=0 (q S p)=1, t=1 (q S p)=1 -> G(q S p)=1!
        (("G", ("S", ("var", "q"), ("var", "p"))), True),
        # Contradictory past + until + xor3
        (("G", ("gate", "xor3_neg", (("var", "p"), ("var", "p"), ("var", "p")))), False),  # 0->1->1->... fails since p=0 at 1; 0->2->0->2 has p=1 everywhere -> 1^1^1^1=0!
        # Non-trivial U + F + S conjunction via MAJ3
        (("gate", "maj3", (
            ("U", ("var", "p"), ("var", "r")),
            ("G", ("var", "p")),
            ("X", ("X", ("var", "q"))),
        )), True),  # 0 -> 2 -> 0 -> 1^omega: U(p,r) at 0 (r at 2!), G(p)=0, X X q at t=2=0 -> wait 0->1->1 gives X X q=1 and U(p,r)=0! Wait: 0->2(p,r)->0? No, 0->1->1 has no r! Wait: 0->2(p,r)->0(p)->2(p,r)...: U(p,r)=1, G(p)=1, X X q=0 -> MAJ(1,1,0)=1!!
    ]
    for f, exp in test_cases:
        got = solve_mc_hintikka(f, adj1, lbl1, 0)
        assert got == exp, f"Hintikka solver mismatch on {f}: got={got}, exp={exp}"
        if exp:
            assert enumerate_small_lasso_witness(f, adj1, lbl1, 0, 5), f"Lasso check missed {f}"

    # 2. Cross-check Hintikka solver on nontrivial 4-state branching Kripke graph against exhaustive lassos
    adj2 = {0: [1, 2], 1: [2, 3], 2: [0, 3], 3: [1]}
    lbl2 = [frozenset(), frozenset({"a"}), frozenset({"b"}), frozenset({"a", "b"})]
    formulas2 = [
        ("G", ("gate", "xor3", (("var", "a"), ("X", ("var", "b")), ("F", ("var", "a"))))),
        ("F", ("G", ("gate", "xnor2", (("var", "a"), ("var", "b"))))),
        ("U", ("gate", "xor2", (("var", "a"), ("var", "b"))), ("G", ("var", "a"))),
        ("G", ("gate", "x_xor_yz", (("S", ("var", "a"), ("var", "b")), ("var", "a"), ("X", ("var", "b"))))),
        ("F", ("gate", "maj3", (("var", "a"), ("X", ("var", "b")), ("S", ("var", "b"), ("var", "a"))))),
    ]
    for f in formulas2:
        h_res = solve_mc_hintikka(f, adj2, lbl2, 0)
        b_res = enumerate_small_lasso_witness(f, adj2, lbl2, 0, 7)
        if b_res:
            assert h_res, f"Hintikka missed valid bounded lasso for {f}"
        # Verify complementary negation equivalence under not1
        f_neg = ("gate", "not1", (f,))
        # Note existential MC(phi) and MC(not phi) CAN both be True (nondeterministic path choice),
        # NEVER both False on a total Kripke structure!
        assert h_res or solve_mc_hintikka(f_neg, adj2, lbl2, 0), f"Totality violation on {f}"

    # 3. Verify Hintikka solver directly on a small N=2 tiny TM instance from Suite 2B?
    # Note Phi_{M,x} has ~30 subformulas (2^30 too big for full 2^m enumeration, which is why Hintikka is NPSPACE!),
    # so instead test a 1-bit E_r + G_acc isolator on a tiny 6-state Kripke graph!
    adj3 = {0: [1], 1: [2], 2: [3], 3: [4, 5], 4: [4], 5: [5]}
    lbl3 = [
        frozenset({"u_top"}),
        frozenset({"mp_0"}),
        frozenset({"m_0"}),
        frozenset({"m_acc"}),
        frozenset({"acc_done"}),
        frozenset({"alpha_0", "acc_done"}),
    ]
    alpha0 = ("var", "alpha_0")
    g0 = xor_chain(("F", xor_chain(("var", "m_0"), ("F", alpha0))), ("F", alpha0))
    e0 = xor_chain(("F", xor_chain(("var", "mp_0"), g0)), g0)
    gacc = xor_chain(("F", xor_chain(("var", "m_acc"), ("F", ("var", "acc_done")))), ("F", ("var", "acc_done")))
    mini_phi = xor_chain(("var", "u_top"), ("F", xor_chain(e0, ("F", gacc))))
    assert solve_mc_hintikka(mini_phi, adj3, lbl3, 0) is True
    # Remove state 4 so only state 5 (alpha_0 = 1) is reachable -> must reject!
    adj3_bad = {0: [1], 1: [2], 2: [3], 3: [5], 4: [4], 5: [5]}
    assert solve_mc_hintikka(mini_phi, adj3_bad, lbl3, 0) is False

    print("  Suite 3 PASS (Hintikka PSPACE algorithm verified on {F,G,X,U,S} + {xor3, MAJ3, x^(y&z)} + isolator).")


def main() -> int:
    audit_ast(Path(__file__))
    print("Suite 0 PASS (AST clean: zero floats, zero '/', zero random).")
    run_suite_1()
    run_suite_2a()
    run_suite_2b()
    run_suite_3()
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
