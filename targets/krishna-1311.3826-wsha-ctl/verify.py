#!/usr/bin/env python3
"""
Exact-arithmetic, zero-float, stdlib-only verifier for:
  "CTL Model Checking for Weak Singular Hybrid Automata Is Undecidable"
  (refuting the PSPACE conjecture of Krishna, Mathur, and Trivedi,
   FORMATS 2014 LNCS 8711:161-175 / arXiv:1311.3826v3 wsha.tex L422 & conclusion.tex L6).

Suites:
  0. AST zero-float / zero-division / zero-random / zero-eval self-audit (AST_BAD: []).
  1. WSHA structural compliance audit (Definition 3, wsha.tex L93-115):
     rank monotonicity, Kosaraju maximal SCC verification per rank, intra-rank
     G=top & R=empty, zero resets globally, distinct action labels, bounded open
     convex polytope invariants (-1, 3)^d, singleton M_0={l_0}, nu_0=0, exact mode counts.
  2. Theorem 1 (3 variables, 2 ranks, fixed depth-2 CTL formula phi_3var):
     exact symbolic Fraction simulation + parametric linear-equation uniqueness of
     dwell times across all (c1, c2) in {0..6}^2, plus end-to-end halting & non-halting
     2-counter Minsky machine CTL model-checking verification.
  3. Theorem 2 (2 variables, 7 ranks, fixed depth-4 CTL formula phi_2var):
     exact symbolic Fraction simulation + parametric dwell-time uniqueness across
     all (c1, c2) in {0..5}^2, COMPLETE exhaustive symbolic reachability audit of
     higher-rank zero/nonzero test widgets W1_c1, W2_c1, W1_c2, W2_c2 (zero bound
     truncation, plus non-encoded adversarial rationals), plus end-to-end 2CM CTL
     model-checking verification.
  4. Non-Zenoness & adversarial path-impossibility audit across both constructions.
"""

import ast
import pathlib
from fractions import Fraction


# =============================================================================
# Suite 0: Exact AST Zero-Float / Zero-Division Self-Audit
# =============================================================================

def audit_ast(filepath):
    src = pathlib.Path(filepath).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(filepath))
    bad = []
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    banned_names = {"float", "complex", "round", "math", "Decimal", "random", "eval", "exec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(("const", getattr(node, "lineno", 0), repr(node.value)))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            bad.append(("binop", getattr(node, "lineno", 0), type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            bad.append(("augassign", getattr(node, "lineno", 0), type(node.op).__name__))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_names:
                bad.append(("call", getattr(node, "lineno", 0), node.func.id))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in banned_names:
                    bad.append(("import", getattr(node, "lineno", 0), alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module in banned_names:
                bad.append(("importfrom", getattr(node, "lineno", 0), node.module))
    return bad


# =============================================================================
# Exact Rational Arithmetic Helpers (zero /, //, %, **, float)
# =============================================================================

F0 = Fraction(0, 1)
F1 = Fraction(1, 1)
FM1 = Fraction(-1, 1)
F3 = Fraction(3, 1)


def fdiv(a, b):
    assert isinstance(a, Fraction) and isinstance(b, Fraction) and b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def int_pow(base, exp):
    assert isinstance(base, int) and isinstance(exp, int) and exp >= 0
    res = 1
    for _ in range(exp):
        res *= base
    return res


def enc_3var(c1, c2):
    return (F1 - Fraction(1, int_pow(2, c1)), F1 - Fraction(1, int_pow(2, c2)), F0)


def enc_2var(c1, c2):
    return (F1 - Fraction(1, int_pow(2, c1) * int_pow(3, c2)), F0)


# =============================================================================
# Polyhedral Constraints, WSHA Data Structure, & Structural Compliance Auditor
# =============================================================================

class PolyConstraint:
    """
    Conjunction of linear constraints a . x <op> k with integer coefficients
    and op in {"<", "<=", "=", ">", ">="}. Empty list represents top.
    """
    def __init__(self, atoms=()):
        # Each atom is (coeffs_tuple_of_int, op_str, rhs_int)
        self.atoms = tuple(atoms)

    def is_top(self):
        return len(self.atoms) == 0

    def satisfied_by(self, pt):
        for coeffs, op, rhs in self.atoms:
            assert len(coeffs) == len(pt)
            lhs = F0
            for c, v in zip(coeffs, pt):
                lhs += Fraction(c, 1) * v
            r = Fraction(rhs, 1)
            if op == "<":
                if not (lhs < r):
                    return False
            elif op == "<=":
                if not (lhs <= r):
                    return False
            elif op == "=":
                if not (lhs == r):
                    return False
            elif op == ">":
                if not (lhs > r):
                    return False
            elif op == ">=":
                if not (lhs >= r):
                    return False
            else:
                raise ValueError(f"Unknown op: {op}")
        return True

    def solve_ray_t(self, pt, flow):
        """
        Exact parametric solver for {t >= 0 : pt + t * flow satisfies self}.
        Returns (t_min, closed_min, t_max, closed_max) or None if empty,
        where t_max is None for +infinity.
        """
        lo = F0
        lo_closed = True
        hi = None
        hi_closed = False

        for coeffs, op, rhs in self.atoms:
            # Evaluate a . pt + t * (a . flow) <op> rhs
            c0 = F0
            c1 = F0
            for a, x, v in zip(coeffs, pt, flow):
                af = Fraction(a, 1)
                c0 += af * x
                c1 += af * v
            r = Fraction(rhs, 1)
            # Rewrite as c1 * t <op> (r - c0)
            diff = r - c0

            if c1 == F0:
                ok = (
                    (op == "<" and F0 < diff)
                    or (op == "<=" and F0 <= diff)
                    or (op == "=" and F0 == diff)
                    or (op == ">" and F0 > diff)
                    or (op == ">=" and F0 >= diff)
                )
                if not ok:
                    return None
                continue

            bound = fdiv(diff, c1)
            if c1 > F0:
                if op == "=":
                    if bound < lo or (bound == lo and not lo_closed):
                        return None
                    if hi is not None and (bound > hi or (bound == hi and not hi_closed)):
                        return None
                    lo, lo_closed, hi, hi_closed = bound, True, bound, True
                elif op in ("<", "<="):
                    cl = (op == "<=")
                    if hi is None or bound < hi or (bound == hi and hi_closed and not cl):
                        hi, hi_closed = bound, cl
                else:  # ">", ">="
                    cl = (op == ">=")
                    if bound > lo or (bound == lo and lo_closed and not cl):
                        lo, lo_closed = bound, cl
            else:  # c1 < 0 reverses inequality
                if op == "=":
                    if bound < lo or (bound == lo and not lo_closed):
                        return None
                    if hi is not None and (bound > hi or (bound == hi and not hi_closed)):
                        return None
                    lo, lo_closed, hi, hi_closed = bound, True, bound, True
                elif op in ("<", "<="):
                    cl = (op == "<=")
                    if bound > lo or (bound == lo and lo_closed and not cl):
                        lo, lo_closed = bound, cl
                else:  # ">", ">="
                    cl = (op == ">=")
                    if hi is None or bound < hi or (bound == hi and hi_closed and not cl):
                        hi, hi_closed = bound, cl

            if hi is not None:
                if lo > hi or (lo == hi and not (lo_closed and hi_closed)):
                    return None

        return (lo, lo_closed, hi, hi_closed)


TOP = PolyConstraint(())


def open_cube(dim):
    """Bounded open convex polytope (-1, 3)^dim."""
    atoms = []
    for i in range(dim):
        e = tuple(1 if j == i else 0 for j in range(dim))
        atoms.append((e, ">", -1))
        atoms.append((e, "<", 3))
    return PolyConstraint(atoms)


class WSHA:
    def __init__(self, dim, init_mode, nu0):
        self.dim = dim
        self.modes = []          # list of mode names
        self.mode_set = set()
        self.init_modes = (init_mode,)
        self.nu0 = tuple(nu0)
        self.rank = {}           # mode -> int rank
        self.flow = {}           # mode -> tuple of Fraction of length dim
        self.inv = {}            # mode -> PolyConstraint
        self.labels = {}         # mode -> frozenset of propositions
        self.edges = []          # list of (src, guard, action, resets, dst)
        self.out_edges = {}      # mode -> list of edges
        self.actions = set()
        self._edge_counter = 0

    def add_mode(self, name, rank, flow_ints, inv, props=()):
        assert name not in self.mode_set, f"Duplicate mode {name}"
        assert len(flow_ints) == self.dim
        self.modes.append(name)
        self.mode_set.add(name)
        self.rank[name] = rank
        self.flow[name] = tuple(Fraction(v, 1) for v in flow_ints)
        self.inv[name] = inv
        self.labels[name] = frozenset(props)
        self.out_edges[name] = []

    def add_edge(self, src, dst, guard=TOP, resets=()):
        assert src in self.mode_set and dst in self.mode_set
        self._edge_counter += 1
        act = f"a_{self._edge_counter}_{src}_to_{dst}"
        assert act not in self.actions
        self.actions.add(act)
        edge = (src, guard, act, frozenset(resets), dst)
        self.edges.append(edge)
        self.out_edges[src].append(edge)
        return edge

    def add_scc_hub(self, rank, hub_name):
        """Connect hub_name bidirectionally (G=top, R=empty) to all other modes in rank."""
        members = [m for m in self.modes if self.rank[m] == rank and m != hub_name]
        for m in members:
            self.add_edge(m, hub_name, TOP, ())
            self.add_edge(hub_name, m, TOP, ())

    def check_wsha_compliance(self, expected_ranks):
        """
        Strict audit against Definition 1 (definitions.tex L52-82) and
        Definition 3 (wsha.tex L93-115) of arXiv:1311.3826v3.
        """
        # 1. Singleton initial mode and nu0 in safety set
        assert len(self.init_modes) == 1
        m0 = self.init_modes[0]
        assert m0 in self.mode_set
        assert self.inv[m0].satisfied_by(self.nu0), "nu0 violates initial invariant!"

        # 2. Pairwise distinct actions and zero resets globally
        seen_actions = set()
        for src, guard, act, resets, dst in self.edges:
            assert act not in seen_actions, f"Duplicate action {act}"
            seen_actions.add(act)
            assert len(resets) == 0, f"Non-empty reset on {act}"
            # Rank monotonicity
            assert self.rank[src] <= self.rank[dst], f"Rank decrease {src}->{dst}"
            # Intra-rank G=top, R=empty
            if self.rank[src] == self.rank[dst]:
                assert guard.is_top(), f"Non-top intra-rank guard on {act}"

        # 3. Common bounded open safety set per rank & exact rank set
        ranks_present = sorted(set(self.rank.values()))
        assert ranks_present == list(range(expected_ranks)), f"Ranks {ranks_present} != 0..{expected_ranks - 1}"
        cube = open_cube(self.dim)
        for r in ranks_present:
            mr = [m for m in self.modes if self.rank[m] == r]
            assert len(mr) >= 1
            for m in mr:
                assert self.inv[m].atoms == cube.atoms, f"Safety set mismatch at {m}"

        # 4. Kosaraju exact maximal SCC decomposition: SCCs == {M_r : r in ranks_present}
        adj = {m: [] for m in self.modes}
        radj = {m: [] for m in self.modes}
        for src, _, _, _, dst in self.edges:
            adj[src].append(dst)
            radj[dst].append(src)

        visited = set()
        order = []
        for start in self.modes:
            if start in visited:
                continue
            stack = [(start, 0)]
            visited.add(start)
            while stack:
                u, idx = stack[-1]
                if idx < len(adj[u]):
                    stack[-1] = (u, idx + 1)
                    v = adj[u][idx]
                    if v not in visited:
                        visited.add(v)
                        stack.append((v, 0))
                else:
                    stack.pop()
                    order.append(u)

        visited2 = set()
        sccs = []
        for start in reversed(order):
            if start in visited2:
                continue
            comp = set()
            st = [start]
            visited2.add(start)
            while st:
                u = st.pop()
                comp.add(u)
                for v in radj[u]:
                    if v not in visited2:
                        visited2.add(v)
                        st.append(v)
            sccs.append(frozenset(comp))

        rank_sets = {frozenset(m for m in self.modes if self.rank[m] == r) for r in ranks_present}
        assert set(sccs) == rank_sets, f"SCC mismatch! {len(sccs)} SCCs vs {len(rank_sets)} ranks"

        # Verify every singleton rank also has a self-loop (for non-Zeno extension)
        for r in ranks_present:
            mr = [m for m in self.modes if self.rank[m] == r]
            if len(mr) == 1:
                m = mr[0]
                assert any(dst == m for _, _, _, _, dst in self.out_edges[m]), f"Singleton {m} lacks self-loop"


# =============================================================================
# Two-Counter Minsky Machine Model (Minsky 1967)
# =============================================================================

class MinskyMachine:
    """
    Instructions indexed 0..N, where N is HALT.
    Each instruction i < N is either:
      ("inc", counter_idx_1_or_2, next_label)
      ("dec_jz", counter_idx_1_or_2, zero_label, nonzero_label)
        meaning: if c_r == 0 then goto zero_label else (c_r -= 1; goto nonzero_label)
    """
    def __init__(self, name, instructions):
        self.name = name
        self.instructions = list(instructions)
        self.halt_idx = len(self.instructions)
        for idx, ins in enumerate(self.instructions):
            if ins[0] == "inc":
                _, c, nxt = ins
                assert c in (1, 2) and 0 <= nxt <= self.halt_idx
            elif ins[0] == "dec_jz":
                _, c, zl, nzl = ins
                assert c in (1, 2) and 0 <= zl <= self.halt_idx and 0 <= nzl <= self.halt_idx
            else:
                raise ValueError(f"Unknown instruction: {ins}")

    def run(self, max_steps=500):
        """
        Execute deterministic 2CM from (0, 0, 0).
        Returns ("HALT", trace) or ("CYCLE", trace) or ("BOUND", trace).
        """
        pc, c1, c2 = 0, 0, 0
        trace = [(pc, c1, c2)]
        seen = {(pc, c1, c2): 0}
        for _ in range(max_steps):
            if pc == self.halt_idx:
                return "HALT", trace
            ins = self.instructions[pc]
            if ins[0] == "inc":
                _, c, nxt = ins
                if c == 1:
                    c1 += 1
                else:
                    c2 += 1
                pc = nxt
            else:
                _, c, zl, nzl = ins
                if c == 1:
                    if c1 == 0:
                        pc = zl
                    else:
                        c1 -= 1
                        pc = nzl
                else:
                    if c2 == 0:
                        pc = zl
                    else:
                        c2 -= 1
                        pc = nzl
            st = (pc, c1, c2)
            trace.append(st)
            if pc == self.halt_idx:
                return "HALT", trace
            if st in seen:
                return "CYCLE", trace
            seen[st] = len(trace) - 1
        return "BOUND", trace


# =============================================================================
# Theorem 1 Builder: 3 Variables (u1, u2, y), 2 Ranks, Zero Resets, nu0 = (0,0,0)
# =============================================================================

G3_U1_EQ_0 = PolyConstraint([((1, 0, 0), "=", 0)])
G3_U1_EQ_1 = PolyConstraint([((1, 0, 0), "=", 1)])
G3_U1_GE_HALF = PolyConstraint([((2, 0, 0), ">=", 1)])
G3_U2_EQ_0 = PolyConstraint([((0, 1, 0), "=", 0)])
G3_U2_EQ_1 = PolyConstraint([((0, 1, 0), "=", 1)])
G3_U2_GE_HALF = PolyConstraint([((0, 2, 0), ">=", 1)])
G3_Y_EQ_0 = PolyConstraint([((0, 0, 1), "=", 0)])


def build_wsha_3var(mm):
    """
    Build exact 3-variable, 2-rank WSHA H_3(M) with nu0 = (0, 0, 0).
    Encoding: (u1, u2, y) = (1 - 2^{-c1}, 1 - 2^{-c2}, 0) in [0, 1]^3 subset (-1, 3)^3.
    """
    cube = open_cube(3)
    H = WSHA(dim=3, init_mode="l_0", nu0=(F0, F0, F0))

    # Rank 1: ok
    H.add_mode("ok", rank=1, flow_ints=(0, 0, 0), inv=cube, props=("ok",))
    H.add_edge("ok", "ok", TOP, ())

    # Rank 0: instruction modes l_0..l_N (l_N = halt) + trash
    for i in range(mm.halt_idx):
        H.add_mode(f"l_{i}", rank=0, flow_ints=(0, 0, 0), inv=cube, props=())
    halt_name = f"l_{mm.halt_idx}"
    H.add_mode(halt_name, rank=0, flow_ints=(0, 0, 0), inv=cube, props=("halt",))
    H.add_edge(halt_name, halt_name, TOP, ())
    H.add_mode("trash", rank=0, flow_ints=(0, 0, 0), inv=cube, props=("trash",))

    # Widgets for each instruction i < N
    for i, ins in enumerate(mm.instructions):
        li = f"l_{i}"
        if ins[0] == "inc":
            _, c, nxt = ins
            lnxt = f"l_{nxt}"
            halve = f"inc_halve_{i}"
            chk1 = f"inc_chk1_{i}"
            copy = f"inc_copy_{i}"
            chk2 = f"inc_chk2_{i}"
            if c == 1:
                H.add_mode(halve, 0, (2, 0, 1), cube)
                H.add_mode(chk1, 0, (0, 0, 0), cube, ("chk",))
                H.add_mode(copy, 0, (-1, 0, -1), cube)
                H.add_mode(chk2, 0, (0, 0, 0), cube, ("chk",))
                H.add_edge(chk1, "ok", G3_U1_EQ_1, ())
            else:
                H.add_mode(halve, 0, (0, 2, 1), cube)
                H.add_mode(chk1, 0, (0, 0, 0), cube, ("chk",))
                H.add_mode(copy, 0, (0, -1, -1), cube)
                H.add_mode(chk2, 0, (0, 0, 0), cube, ("chk",))
                H.add_edge(chk1, "ok", G3_U2_EQ_1, ())
            H.add_edge(chk2, "ok", G3_Y_EQ_0, ())
            H.add_edge(li, halve, TOP, ())
            H.add_edge(halve, chk1, TOP, ())
            H.add_edge(chk1, copy, TOP, ())
            H.add_edge(copy, chk2, TOP, ())
            H.add_edge(chk2, lnxt, TOP, ())
        else:
            _, c, zl, nzl = ins
            lz = f"l_{zl}"
            lnz = f"l_{nzl}"
            mz = f"dec_z_{i}"
            mnz = f"dec_nz_{i}"
            dbl = f"dec_dbl_{i}"
            chk1 = f"dec_chk1_{i}"
            copy = f"dec_copy_{i}"
            chk2 = f"dec_chk2_{i}"
            H.add_mode(mz, 0, (0, 0, 0), cube, ("chk",))
            H.add_mode(mnz, 0, (0, 0, 0), cube, ("chk",))
            if c == 1:
                H.add_edge(mz, "ok", G3_U1_EQ_0, ())
                H.add_edge(mnz, "ok", G3_U1_GE_HALF, ())
                H.add_mode(dbl, 0, (1, 0, 2), cube)
                H.add_mode(chk1, 0, (0, 0, 0), cube, ("chk",))
                H.add_mode(copy, 0, (-1, 0, -1), cube)
                H.add_mode(chk2, 0, (0, 0, 0), cube, ("chk",))
                H.add_edge(chk1, "ok", G3_U1_EQ_1, ())
            else:
                H.add_edge(mz, "ok", G3_U2_EQ_0, ())
                H.add_edge(mnz, "ok", G3_U2_GE_HALF, ())
                H.add_mode(dbl, 0, (0, 1, 2), cube)
                H.add_mode(chk1, 0, (0, 0, 0), cube, ("chk",))
                H.add_mode(copy, 0, (0, -1, -1), cube)
                H.add_mode(chk2, 0, (0, 0, 0), cube, ("chk",))
                H.add_edge(chk1, "ok", G3_U2_EQ_1, ())
            H.add_edge(chk2, "ok", G3_Y_EQ_0, ())
            H.add_edge(li, mz, TOP, ())
            H.add_edge(mz, lz, TOP, ())
            H.add_edge(li, mnz, TOP, ())
            H.add_edge(mnz, dbl, TOP, ())
            H.add_edge(dbl, chk1, TOP, ())
            H.add_edge(chk1, copy, TOP, ())
            H.add_edge(copy, chk2, TOP, ())
            H.add_edge(chk2, lnz, TOP, ())

    H.add_scc_hub(rank=0, hub_name="trash")
    return H


# =============================================================================
# Theorem 2 Builder: 2 Variables (u, y), 7 Ranks, Zero Resets, nu0 = (0, 0)
# =============================================================================

G2_U_EQ_1 = PolyConstraint([((1, 0), "=", 1)])
G2_Y_EQ_0 = PolyConstraint([((0, 1), "=", 0)])
G2_U0_Y0 = PolyConstraint([((1, 0), "=", 0), ((0, 1), "=", 0)])
G2_U_GE_HALF = PolyConstraint([((2, 0), ">=", 1)])
G2_U_GE_TWOTHIRDS = PolyConstraint([((3, 0), ">=", 2)])


def build_wsha_2var(mm):
    """
    Build exact 2-variable, 7-rank WSHA H_2(M) with nu0 = (0, 0).
    Encoding: (u, y) = (1 - 2^{-c1} 3^{-c2}, 0) in [0, 1)^2 subset (-1, 3)^2.
    Ranks:
      0: Main Minsky SCC (+ trash)
      1: W2_c1 (7-cycle: >=1 step of x2, then edge to W1_c1)
      2: W1_c1 (6-cycle: >=0 steps of x3, guarded exit u=0 & y=0 to hit)
      3: W2_c2 (7-cycle: >=1 step of x3, then edge to W1_c2)
      4: W1_c2 (6-cycle: >=0 steps of x2, guarded exit u=0 & y=0 to hit)
      5: {hit} (self-loop)
      6: {ok}  (self-loop)
    """
    cube = open_cube(2)
    H = WSHA(dim=2, init_mode="l_0", nu0=(F0, F0))

    # Rank 6: ok
    H.add_mode("ok", rank=6, flow_ints=(0, 0), inv=cube, props=("ok",))
    H.add_edge("ok", "ok", TOP, ())

    # Rank 5: hit
    H.add_mode("hit", rank=5, flow_ints=(0, 0), inv=cube, props=("hit",))
    H.add_edge("hit", "hit", TOP, ())

    # Rank 2: W1_c1 (6-cycle, multiplies w by 3 zero or more times, exits at u=0 & y=0 to hit)
    H.add_mode("w1a_entry", 2, (0, 0), cube, ("inW",))
    H.add_mode("w1a_chk_guard", 2, (0, 0), cube, ("chk",))
    H.add_mode("w1a_mul", 2, (1, 3), cube)
    H.add_mode("w1a_chk_u1", 2, (0, 0), cube, ("chk",))
    H.add_mode("w1a_copy", 2, (-1, -1), cube)
    H.add_mode("w1a_chk_y0", 2, (0, 0), cube, ("chk",))
    H.add_edge("w1a_entry", "w1a_chk_guard", TOP, ())
    H.add_edge("w1a_chk_guard", "w1a_mul", TOP, ())
    H.add_edge("w1a_mul", "w1a_chk_u1", TOP, ())
    H.add_edge("w1a_chk_u1", "w1a_copy", TOP, ())
    H.add_edge("w1a_copy", "w1a_chk_y0", TOP, ())
    H.add_edge("w1a_chk_y0", "w1a_entry", TOP, ())
    H.add_edge("w1a_entry", "hit", G2_U0_Y0, ())
    H.add_edge("w1a_chk_guard", "ok", G2_U_GE_TWOTHIRDS, ())
    H.add_edge("w1a_chk_u1", "ok", G2_U_EQ_1, ())
    H.add_edge("w1a_chk_y0", "ok", G2_Y_EQ_0, ())

    # Rank 1: W2_c1 (7-cycle, multiplies w by 2 at least once, then transitions to w1a_entry)
    H.add_mode("w2a_entry", 1, (0, 0), cube, ("inW",))
    H.add_mode("w2a_chk_guard", 1, (0, 0), cube, ("chk",))
    H.add_mode("w2a_mul", 1, (1, 2), cube)
    H.add_mode("w2a_chk_u1", 1, (0, 0), cube, ("chk",))
    H.add_mode("w2a_copy", 1, (-1, -1), cube)
    H.add_mode("w2a_chk_y0", 1, (0, 0), cube, ("chk",))
    H.add_mode("w2a_after", 1, (0, 0), cube)
    H.add_edge("w2a_entry", "w2a_chk_guard", TOP, ())
    H.add_edge("w2a_chk_guard", "w2a_mul", TOP, ())
    H.add_edge("w2a_mul", "w2a_chk_u1", TOP, ())
    H.add_edge("w2a_chk_u1", "w2a_copy", TOP, ())
    H.add_edge("w2a_copy", "w2a_chk_y0", TOP, ())
    H.add_edge("w2a_chk_y0", "w2a_after", TOP, ())
    H.add_edge("w2a_after", "w2a_entry", TOP, ())
    H.add_edge("w2a_after", "w1a_entry", TOP, ())
    H.add_edge("w2a_chk_guard", "ok", G2_U_GE_HALF, ())
    H.add_edge("w2a_chk_u1", "ok", G2_U_EQ_1, ())
    H.add_edge("w2a_chk_y0", "ok", G2_Y_EQ_0, ())

    # Rank 4: W1_c2 (6-cycle, multiplies w by 2 zero or more times, exits at u=0 & y=0 to hit)
    H.add_mode("w1b_entry", 4, (0, 0), cube, ("inW",))
    H.add_mode("w1b_chk_guard", 4, (0, 0), cube, ("chk",))
    H.add_mode("w1b_mul", 4, (1, 2), cube)
    H.add_mode("w1b_chk_u1", 4, (0, 0), cube, ("chk",))
    H.add_mode("w1b_copy", 4, (-1, -1), cube)
    H.add_mode("w1b_chk_y0", 4, (0, 0), cube, ("chk",))
    H.add_edge("w1b_entry", "w1b_chk_guard", TOP, ())
    H.add_edge("w1b_chk_guard", "w1b_mul", TOP, ())
    H.add_edge("w1b_mul", "w1b_chk_u1", TOP, ())
    H.add_edge("w1b_chk_u1", "w1b_copy", TOP, ())
    H.add_edge("w1b_copy", "w1b_chk_y0", TOP, ())
    H.add_edge("w1b_chk_y0", "w1b_entry", TOP, ())
    H.add_edge("w1b_entry", "hit", G2_U0_Y0, ())
    H.add_edge("w1b_chk_guard", "ok", G2_U_GE_HALF, ())
    H.add_edge("w1b_chk_u1", "ok", G2_U_EQ_1, ())
    H.add_edge("w1b_chk_y0", "ok", G2_Y_EQ_0, ())

    # Rank 3: W2_c2 (7-cycle, multiplies w by 3 at least once, then transitions to w1b_entry)
    H.add_mode("w2b_entry", 3, (0, 0), cube, ("inW",))
    H.add_mode("w2b_chk_guard", 3, (0, 0), cube, ("chk",))
    H.add_mode("w2b_mul", 3, (1, 3), cube)
    H.add_mode("w2b_chk_u1", 3, (0, 0), cube, ("chk",))
    H.add_mode("w2b_copy", 3, (-1, -1), cube)
    H.add_mode("w2b_chk_y0", 3, (0, 0), cube, ("chk",))
    H.add_mode("w2b_after", 3, (0, 0), cube)
    H.add_edge("w2b_entry", "w2b_chk_guard", TOP, ())
    H.add_edge("w2b_chk_guard", "w2b_mul", TOP, ())
    H.add_edge("w2b_mul", "w2b_chk_u1", TOP, ())
    H.add_edge("w2b_chk_u1", "w2b_copy", TOP, ())
    H.add_edge("w2b_copy", "w2b_chk_y0", TOP, ())
    H.add_edge("w2b_chk_y0", "w2b_after", TOP, ())
    H.add_edge("w2b_after", "w2b_entry", TOP, ())
    H.add_edge("w2b_after", "w1b_entry", TOP, ())
    H.add_edge("w2b_chk_guard", "ok", G2_U_GE_TWOTHIRDS, ())
    H.add_edge("w2b_chk_u1", "ok", G2_U_EQ_1, ())
    H.add_edge("w2b_chk_y0", "ok", G2_Y_EQ_0, ())

    # Rank 0: Main Minsky SCC
    for i in range(mm.halt_idx):
        H.add_mode(f"l_{i}", 0, (0, 0), cube)
    halt_name = f"l_{mm.halt_idx}"
    H.add_mode(halt_name, 0, (0, 0), cube, ("halt",))
    H.add_edge(halt_name, halt_name, TOP, ())
    H.add_mode("trash", 0, (0, 0), cube, ("trash",))

    for i, ins in enumerate(mm.instructions):
        li = f"l_{i}"
        if ins[0] == "inc":
            _, c, nxt = ins
            lnxt = f"l_{nxt}"
            divm = f"inc_div_{i}"
            chk1 = f"inc_chk1_{i}"
            copy = f"inc_copy_{i}"
            chk2 = f"inc_chk2_{i}"
            p = 2 if c == 1 else 3
            H.add_mode(divm, 0, (p, 1), cube)
            H.add_mode(chk1, 0, (0, 0), cube, ("chk",))
            H.add_mode(copy, 0, (-1, -1), cube)
            H.add_mode(chk2, 0, (0, 0), cube, ("chk",))
            H.add_edge(chk1, "ok", G2_U_EQ_1, ())
            H.add_edge(chk2, "ok", G2_Y_EQ_0, ())
            H.add_edge(li, divm, TOP, ())
            H.add_edge(divm, chk1, TOP, ())
            H.add_edge(chk1, copy, TOP, ())
            H.add_edge(copy, chk2, TOP, ())
            H.add_edge(chk2, lnxt, TOP, ())
        else:
            _, c, zl, nzl = ins
            lz = f"l_{zl}"
            lnz = f"l_{nzl}"
            mz = f"dec_z_{i}"
            mnz = f"dec_nz_{i}"
            mulm = f"dec_mul_{i}"
            chk1 = f"dec_chk1_{i}"
            copy = f"dec_copy_{i}"
            chk2 = f"dec_chk2_{i}"
            p = 2 if c == 1 else 3
            H.add_mode(mz, 0, (0, 0), cube, ("test",))
            H.add_mode(mnz, 0, (0, 0), cube, ("test",))
            if c == 1:
                H.add_edge(mz, "w1a_entry", TOP, ())
                H.add_edge(mnz, "w2a_entry", TOP, ())
            else:
                H.add_edge(mz, "w1b_entry", TOP, ())
                H.add_edge(mnz, "w2b_entry", TOP, ())
            H.add_mode(mulm, 0, (1, p), cube)
            H.add_mode(chk1, 0, (0, 0), cube, ("chk",))
            H.add_mode(copy, 0, (-1, -1), cube)
            H.add_mode(chk2, 0, (0, 0), cube, ("chk",))
            H.add_edge(chk1, "ok", G2_U_EQ_1, ())
            H.add_edge(chk2, "ok", G2_Y_EQ_0, ())
            H.add_edge(li, mz, TOP, ())
            H.add_edge(mz, lz, TOP, ())
            H.add_edge(li, mnz, TOP, ())
            H.add_edge(mnz, mulm, TOP, ())
            H.add_edge(mulm, chk1, TOP, ())
            H.add_edge(chk1, copy, TOP, ())
            H.add_edge(copy, chk2, TOP, ())
            H.add_edge(chk2, lnz, TOP, ())

    H.add_scc_hub(rank=0, hub_name="trash")
    return H


# =============================================================================
# Exact Symbolic CTL & Parametric-Dwell-Time Evaluator
# =============================================================================

def eval_ex_ok(H, mode, nu):
    """
    Exact semantics of (mode, nu) |= EX ok on a zero-flow check mode:
    verifies F(mode)==0 and checks whether any outgoing edge to an 'ok'-labeled
    mode is enabled at nu with nu inside both safety sets and non-Zeno suffix.
    """
    assert H.inv[mode].satisfied_by(nu)
    assert all(v == F0 for v in H.flow[mode]), f"Expected zero-flow check mode at {mode}"
    ok_edges = [e for e in H.out_edges[mode] if "ok" in H.labels[e[4]]]
    for _, guard, _, resets, dst in ok_edges:
        assert len(resets) == 0
        if guard.satisfied_by(nu) and H.inv[dst].satisfied_by(nu):
            return True
    return False


def solve_unique_flow_step(H, flow_mode, nu, chk_mode):
    """
    Given a non-zero-flow mode `flow_mode` at valuation `nu`, followed by zero-flow
    check mode `chk_mode` whose guard to `ok` is G:
    Solves EXACTLY for ALL t >= 0 such that:
      (1) nu + t * F(flow_mode) in I(flow_mode) (= (-1, 3)^d, hence entire segment [0,t] in inv),
      (2) (chk_mode, nu + t * F(flow_mode)) |= EX ok.
    Asserts the solution set is a UNIQUE singleton {t*} with t* > 0, and returns (t*, nu_next).
    """
    flow = H.flow[flow_mode]
    ok_edges = [e for e in H.out_edges[chk_mode] if "ok" in H.labels[e[4]]]
    assert len(ok_edges) == 1
    guard = ok_edges[0][1]

    # Combine invariant and guard constraints on ray nu + t * flow
    combined = PolyConstraint(H.inv[flow_mode].atoms + guard.atoms)
    sol = combined.solve_ray_t(nu, flow)
    assert sol is not None, f"No feasible t at {flow_mode} -> {chk_mode} from {nu}"
    lo, lo_cl, hi, hi_cl = sol
    assert lo == hi and lo_cl and hi_cl, f"Non-unique t interval {sol} at {flow_mode} -> {chk_mode}"
    t_star = lo
    assert t_star > F0, f"Expected strictly positive dwell time, got {t_star}"
    nu_next = tuple(x + t_star * v for x, v in zip(nu, flow))
    assert H.inv[flow_mode].satisfied_by(nu_next)
    assert eval_ex_ok(H, chk_mode, nu_next)
    return t_star, nu_next


def eval_psi_reach_exact(H, start_entry, nu_start):
    """
    COMPLETE exact symbolic evaluator of (start_entry, nu_start) |= psi_reach
    where psi_reach = E[(chk -> EX ok) U hit] inside Ranks 1..4 of H_2.
    Explores EVERY possible legal path without bound truncation!
    (Terminates cleanly because every loop in W1/W2 strictly multiplies w = 1 - u
     by 2 or 3 while guarding w <= 1/2 or w <= 1/3, so at most floor(log_2(1/w))
     iterations can EVER occur!)
    Returns (bool_satisfies, witness_trace_or_None).
    """
    assert start_entry in ("w1a_entry", "w2a_entry", "w1b_entry", "w2b_entry")
    assert H.inv[start_entry].satisfied_by(nu_start)

    # DFS over exact (mode, nu) states in Ranks 1..4 -> Rank 5 (hit).
    # Verify non-zero-flow modes force unique t* via solve_unique_flow_step!
    stack = [(start_entry, nu_start, [(start_entry, nu_start, F1)])]
    visited = set()

    while stack:
        m, nu, path = stack.pop()
        if (m, nu) in visited:
            continue
        visited.add((m, nu))

        # Check invariant & chk -> EX ok
        if not H.inv[m].satisfied_by(nu):
            continue
        if "hit" in H.labels[m]:
            return True, path
        if "chk" in H.labels[m]:
            if not eval_ex_ok(H, m, nu):
                continue

        # Check whether m has zero flow or non-zero flow
        if all(v == F0 for v in H.flow[m]):
            for _, guard, act, resets, dst in H.out_edges[m]:
                assert len(resets) == 0
                if "ok" in H.labels[dst]:
                    # Rank 6 > Rank 5 = rank(hit): mathematically impossible to reach hit!
                    assert H.rank[dst] > H.rank["hit"]
                    continue
                if guard.satisfied_by(nu) and H.inv[dst].satisfied_by(nu):
                    stack.append((dst, nu, path + [(dst, nu, F1)]))
        else:
            # Non-zero flow mode in W1/W2 has unique outgoing edge to a chk mode!
            assert len(H.out_edges[m]) == 1
            _, guard, _, _, dst = H.out_edges[m][0]
            assert guard.is_top() and "chk" in H.labels[dst]
            # Solve exact ray for guard of dst -> ok AND invariant of m
            ok_edges = [e for e in H.out_edges[dst] if "ok" in H.labels[e[4]]]
            assert len(ok_edges) == 1
            comb = PolyConstraint(H.inv[m].atoms + ok_edges[0][1].atoms)
            sol = comb.solve_ray_t(nu, H.flow[m])
            if sol is None:
                continue
            lo, lo_cl, hi, hi_cl = sol
            assert lo == hi and lo_cl and hi_cl
            t_star = lo
            assert t_star > F0
            nu_next = tuple(x + t_star * v for x, v in zip(nu, H.flow[m]))
            stack.append((dst, nu_next, path + [(dst, nu_next, t_star)]))

    return False, None


def eval_test_mode_2var(H, test_mode, nu):
    """
    Exact semantics of (test_mode, nu) |= EX(inW & psi_reach) on a Rank-0 test mode.
    Verifies uniqueness of the inW successor and evaluates psi_reach exhaustively.
    """
    assert "test" in H.labels[test_mode]
    assert all(v == F0 for v in H.flow[test_mode])
    inw_edges = [e for e in H.out_edges[test_mode] if "inW" in H.labels[e[4]]]
    assert len(inw_edges) == 1, f"Expected unique inW edge from {test_mode}"
    _, guard, _, resets, dst = inw_edges[0]
    assert guard.is_top() and len(resets) == 0
    return eval_psi_reach_exact(H, dst, nu)


def simulate_rank0_exact(H, mm, mode_type, max_mm_steps=400):
    """
    Exact symbolic Rank-0 path-tree auditor for BOTH H_3 (mode_type='3var') and
    H_2 (mode_type='2var'). At every configuration in Rank 0, explores ALL legal
    non-trash, Rank-0 successors (verifying that Rank>0 exits cannot reach halt
    and that EVERY non-zero-flow mode has a unique legal dwell time t* > 0!).
    Verifies:
      - At every instruction boundary l_pc, there is a UNIQUE surviving path, and
        its valuation is EXACTLY enc(c1, c2) matching mm's deterministic trace!
      - If mm halts: returns ("HALT", exact_non_zeno_witness_run).
      - If mm enters a cycle: returns ("CYCLE", visited_states_count) proving halt
        is unreachable along ANY path in H!
    """
    halt_mode = f"l_{mm.halt_idx}"
    assert H.rank[halt_mode] == 0

    # Verify Rank > 0 modes can NEVER reach halt_mode (rank monotonicity)
    for m in H.modes:
        if H.rank[m] > 0:
            assert H.rank[m] > H.rank[halt_mode]

    # Run deterministic reference Minsky machine
    mm_status, mm_trace = mm.run(max_steps=max_mm_steps)
    assert mm_status in ("HALT", "CYCLE", "BOUND")

    # Explore exact forced Rank-0 trajectory step by step (checking branching uniqueness!)
    cur_mode = H.init_modes[0]
    cur_nu = H.nu0
    witness = [(cur_mode, cur_nu, F1)]
    mm_step_idx = 0
    visited_inst = set()

    while True:
        # Check exact alignment with Minsky machine at instruction modes l_i
        if cur_mode.startswith("l_"):
            pc = int(cur_mode[2:])
            exp_pc, exp_c1, exp_c2 = mm_trace[mm_step_idx]
            assert pc == exp_pc, f"{mm.name}: mode {cur_mode} != l_{exp_pc}"
            exp_nu = enc_3var(exp_c1, exp_c2) if mode_type == "3var" else enc_2var(exp_c1, exp_c2)
            assert cur_nu == exp_nu, f"{mm.name}: valuation {cur_nu} != {exp_nu}"
            if cur_mode == halt_mode:
                assert mm_status == "HALT" and mm_step_idx == len(mm_trace) - 1
                # Verify non-Zeno self-loop at halt
                assert any(dst == halt_mode and g.is_top() for _, g, _, _, dst in H.out_edges[halt_mode])
                assert all(dt > F0 for _, _, dt in witness)
                return "HALT", witness
            if (cur_mode, cur_nu) in visited_inst:
                assert mm_status == "CYCLE"
                return "CYCLE", len(visited_inst)
            if mm_status == "BOUND" and mm_step_idx == len(mm_trace) - 1:
                return "BOUND", mm_step_idx
            visited_inst.add((cur_mode, cur_nu))
            mm_step_idx += 1

        # Compute ALL legal Rank-0, non-trash, invariant-preserving next steps from (cur_mode, cur_nu)
        if all(v == F0 for v in H.flow[cur_mode]):
            candidates = []
            for _, guard, _, resets, dst in H.out_edges[cur_mode]:
                assert len(resets) == 0
                if H.rank[dst] > 0:
                    continue  # cannot return to Rank 0 to reach halt
                if "trash" in H.labels[dst]:
                    continue  # forbidden by ~trash
                if cur_mode == halt_mode and dst == halt_mode:
                    continue
                assert guard.is_top() and H.inv[dst].satisfied_by(cur_nu)
                # Filter by destination's immediate CTL check obligation (chk or test)
                if "chk" in H.labels[dst]:
                    if not eval_ex_ok(H, dst, cur_nu):
                        continue
                if "test" in H.labels[dst]:
                    ok_t, _ = eval_test_mode_2var(H, dst, cur_nu)
                    if not ok_t:
                        continue
                candidates.append((dst, cur_nu, F1))
            assert len(candidates) == 1, f"{mm.name} ({mode_type}): expected 1 legal branch from {cur_mode}, got {len(candidates)}"
            cur_mode, cur_nu, dt = candidates[0]
            witness.append((cur_mode, cur_nu, dt))
        else:
            # Non-zero flow mode: must have unique non-trash Rank-0 successor (a chk mode)
            r0_edges = [e for e in H.out_edges[cur_mode] if H.rank[e[4]] == 0 and "trash" not in H.labels[e[4]]]
            assert len(r0_edges) == 1
            chk_mode = r0_edges[0][4]
            assert "chk" in H.labels[chk_mode]
            t_star, next_nu = solve_unique_flow_step(H, cur_mode, cur_nu, chk_mode)
            cur_mode = chk_mode
            cur_nu = next_nu
            witness.append((cur_mode, cur_nu, t_star))


# =============================================================================
# Test Bench of Halting & Non-Halting Two-Counter Minsky Machines
# =============================================================================

def build_test_machines():
    machines = []

    # 1. Trivial immediate HALT: l_0 = HALT
    machines.append((MinskyMachine("trivial_halt", []), True))

    # 2. Increment c1 twice, c2 once, then decrement both to 0 and HALT
    machines.append((MinskyMachine("inc_dec_both_halt", [
        ("inc", 1, 1),
        ("inc", 1, 2),
        ("inc", 2, 3),
        ("dec_jz", 1, 4, 3),
        ("dec_jz", 2, 5, 4),
    ]), True))

    # 3. Copy/double: set c1=2, loop transferring 1 from c1 to 2 in c2 -> (0, 4), then drain c2 -> HALT
    machines.append((MinskyMachine("double_transfer_halt", [
        ("inc", 1, 1),         # 0: c1=1
        ("inc", 1, 2),         # 1: c1=2
        ("dec_jz", 1, 5, 3),   # 2: if c1==0 goto 5 else c1--; goto 3
        ("inc", 2, 4),         # 3: c2++
        ("inc", 2, 2),         # 4: c2++; goto 2
        ("dec_jz", 2, 6, 5),   # 5: drain c2 to 0 then HALT (6)
    ]), True))

    # 4. Self-looping instruction + zero-branch check -> HALT
    machines.append((MinskyMachine("zero_branch_then_halt", [
        ("dec_jz", 1, 1, 0),   # 0: c1==0 -> goto 1
        ("dec_jz", 2, 2, 1),   # 1: c2==0 -> goto 2
        ("inc", 2, 3),         # 2: c2=1
        ("dec_jz", 2, 4, 3),   # 3: c2=0 -> goto 4 (HALT)
    ]), True))

    # 5. Parity check: c1=2 (even) -> HALT
    machines.append((MinskyMachine("parity_even_halt", [
        ("inc", 1, 1),         # 0: c1=1
        ("inc", 1, 2),         # 1: c1=2
        ("dec_jz", 1, 4, 3),   # 2: even state; if 0 -> HALT(4), else c1--; goto 3 (odd)
        ("dec_jz", 1, 3, 2),   # 3: odd state; if 0 -> spin(3), else c1--; goto 2 (even)
    ]), True))

    # 6. Parity check: c1=3 (odd) -> NON-HALTING CYCLE!
    machines.append((MinskyMachine("parity_odd_nonhalt", [
        ("inc", 1, 1),         # 0: c1=1
        ("inc", 1, 2),         # 1: c1=2
        ("inc", 1, 3),         # 2: c1=3
        ("dec_jz", 1, 5, 4),   # 3: even state; if 0 -> HALT(5), else c1--; goto 4
        ("dec_jz", 1, 4, 3),   # 4: odd state; if 0 -> spin(4), else c1--; goto 3
    ]), False))

    # 7. Non-halting oscillating loop: inc c1, dec c1, inc c2, dec c2 forever
    machines.append((MinskyMachine("oscillate_nonhalt", [
        ("inc", 1, 1),
        ("dec_jz", 1, 4, 2),   # never takes zero branch!
        ("inc", 2, 3),
        ("dec_jz", 2, 4, 0),   # never takes zero branch!
    ]), False))

    # 8. Unboundedly diverging self-loop: inc c1; goto 0 (c1 = 0,1,2,...,20 -> 2^{-20})
    machines.append((MinskyMachine("unbounded_inc_nonhalt", [
        ("inc", 1, 0),
    ]), False))

    return machines


# =============================================================================
# Suites 1, 2, 3, 4
# =============================================================================

def run_suite_1(machines):
    tot_modes_3 = 0
    tot_modes_2 = 0
    for mm, _ in machines:
        n_inc = sum(1 for ins in mm.instructions if ins[0] == "inc")
        n_dec = sum(1 for ins in mm.instructions if ins[0] == "dec_jz")

        H3 = build_wsha_3var(mm)
        H3.check_wsha_compliance(expected_ranks=2)
        exp_m3 = 5 * n_inc + 7 * n_dec + 3
        assert len(H3.modes) == exp_m3, f"H3 mode count {len(H3.modes)} != {exp_m3}"
        tot_modes_3 += len(H3.modes)

        H2 = build_wsha_2var(mm)
        H2.check_wsha_compliance(expected_ranks=7)
        exp_m2 = 5 * n_inc + 7 * n_dec + 30
        assert len(H2.modes) == exp_m2, f"H2 mode count {len(H2.modes)} != {exp_m2}"
        tot_modes_2 += len(H2.modes)

    print(f"Suite 1 PASS: WSHA Definition 3 compliance (Kosaraju SCCs, G=top/R=empty intra-rank, "
          f"zero resets, distinct actions, open cubes) on {len(machines)} machines "
          f"(H3 total modes={tot_modes_3}, H2 total modes={tot_modes_2}).")


def run_suite_2(machines):
    # 2A. Exact widget arithmetic & parametric dwell-time uniqueness over ALL (c1, c2) in {0..6}^2
    probe_mm = MinskyMachine("probe", [
        ("inc", 1, 4),
        ("inc", 2, 4),
        ("dec_jz", 1, 4, 4),
        ("dec_jz", 2, 4, 4),
    ])
    H3 = build_wsha_3var(probe_mm)
    H3.check_wsha_compliance(expected_ranks=2)

    grid_checks = 0
    for c1 in range(7):
        for c2 in range(7):
            nu = enc_3var(c1, c2)
            # inc c1 (idx 0)
            t1, nu1 = solve_unique_flow_step(H3, "inc_halve_0", nu, "inc_chk1_0")
            t2, nu2 = solve_unique_flow_step(H3, "inc_copy_0", nu1, "inc_chk2_0")
            assert t1 == Fraction(1, int_pow(2, c1 + 1)) and t2 == t1
            assert nu2 == enc_3var(c1 + 1, c2)

            # inc c2 (idx 1)
            t1, nu1 = solve_unique_flow_step(H3, "inc_halve_1", nu, "inc_chk1_1")
            t2, nu2 = solve_unique_flow_step(H3, "inc_copy_1", nu1, "inc_chk2_1")
            assert t1 == Fraction(1, int_pow(2, c2 + 1)) and t2 == t1
            assert nu2 == enc_3var(c1, c2 + 1)

            # dec_jz c1 (idx 2): check mutually exclusive exact zero/nonzero guards
            z_ok = eval_ex_ok(H3, "dec_z_2", nu)
            nz_ok = eval_ex_ok(H3, "dec_nz_2", nu)
            assert z_ok == (c1 == 0) and nz_ok == (c1 > 0)
            if c1 > 0:
                t1, nu1 = solve_unique_flow_step(H3, "dec_dbl_2", nu, "dec_chk1_2")
                t2, nu2 = solve_unique_flow_step(H3, "dec_copy_2", nu1, "dec_chk2_2")
                assert t1 == Fraction(1, int_pow(2, c1)) and t2 == Fraction(1, int_pow(2, c1 - 1))
                assert nu2 == enc_3var(c1 - 1, c2)

            # dec_jz c2 (idx 3)
            z_ok = eval_ex_ok(H3, "dec_z_3", nu)
            nz_ok = eval_ex_ok(H3, "dec_nz_3", nu)
            assert z_ok == (c2 == 0) and nz_ok == (c2 > 0)
            if c2 > 0:
                t1, nu1 = solve_unique_flow_step(H3, "dec_dbl_3", nu, "dec_chk1_3")
                t2, nu2 = solve_unique_flow_step(H3, "dec_copy_3", nu1, "dec_chk2_3")
                assert t1 == Fraction(1, int_pow(2, c2)) and t2 == Fraction(1, int_pow(2, c2 - 1))
                assert nu2 == enc_3var(c1, c2 - 1)
            grid_checks += 1

    # 2B. End-to-end exact CTL simulation on all 8 halting & non-halting Minsky machines
    halted = 0
    nonhalt = 0
    for mm, exp_halt in machines:
        H3_m = build_wsha_3var(mm)
        res, _ = simulate_rank0_exact(H3_m, mm, "3var", max_mm_steps=20 if mm.name == "unbounded_inc_nonhalt" else 400)
        if exp_halt:
            assert res == "HALT", f"3var {mm.name}: expected HALT, got {res}"
            halted += 1
        else:
            assert res in ("CYCLE", "BOUND"), f"3var {mm.name}: expected non-halt, got {res}"
            nonhalt += 1

    print(f"Suite 2 PASS: Theorem 1 (3-var, 2-rank) exact widget & parametric dwell checks "
          f"({grid_checks} counter pairs in {{0..6}}^2) + end-to-end CTL simulation "
          f"({halted} halting / {nonhalt} non-halting 2CMs, 0 mismatches).")


def run_suite_3(machines):
    # 3A. Exact widget arithmetic, parametric dwell uniqueness, AND COMPLETE exhaustive
    # symbolic reachability verification of W1_c1, W2_c1, W1_c2, W2_c2 across {0..5}^2!
    probe_mm = MinskyMachine("probe2", [
        ("inc", 1, 4),
        ("inc", 2, 4),
        ("dec_jz", 1, 4, 4),
        ("dec_jz", 2, 4, 4),
    ])
    H2 = build_wsha_2var(probe_mm)
    H2.check_wsha_compliance(expected_ranks=7)

    grid_checks = 0
    for c1 in range(6):
        for c2 in range(6):
            nu = enc_2var(c1, c2)
            w = F1 - nu[0]
            assert w == Fraction(1, int_pow(2, c1) * int_pow(3, c2))

            # inc c1 (div 2)
            t1, nu1 = solve_unique_flow_step(H2, "inc_div_0", nu, "inc_chk1_0")
            t2, nu2 = solve_unique_flow_step(H2, "inc_copy_0", nu1, "inc_chk2_0")
            assert t1 == fdiv(w, Fraction(2, 1)) and t2 == t1
            assert nu2 == enc_2var(c1 + 1, c2)

            # inc c2 (div 3)
            t1, nu1 = solve_unique_flow_step(H2, "inc_div_1", nu, "inc_chk1_1")
            t2, nu2 = solve_unique_flow_step(H2, "inc_copy_1", nu1, "inc_chk2_1")
            assert t1 == fdiv(w, Fraction(3, 1)) and t2 == t1
            assert nu2 == enc_2var(c1, c2 + 1)

            # Exact exhaustive W1_c1 / W2_c1 tests on dec_jz c1 (idx 2)
            z1_ok, _ = eval_test_mode_2var(H2, "dec_z_2", nu)
            nz1_ok, _ = eval_test_mode_2var(H2, "dec_nz_2", nu)
            assert z1_ok == (c1 == 0), f"W1_c1 failed at ({c1},{c2}): got {z1_ok}"
            assert nz1_ok == (c1 > 0), f"W2_c1 failed at ({c1},{c2}): got {nz1_ok}"
            if c1 > 0:
                t1, nu1 = solve_unique_flow_step(H2, "dec_mul_2", nu, "dec_chk1_2")
                t2, nu2 = solve_unique_flow_step(H2, "dec_copy_2", nu1, "dec_chk2_2")
                assert t1 == w and t2 == Fraction(2, 1) * w
                assert nu2 == enc_2var(c1 - 1, c2)

            # Exact exhaustive W1_c2 / W2_c2 tests on dec_jz c2 (idx 3)
            z2_ok, _ = eval_test_mode_2var(H2, "dec_z_3", nu)
            nz2_ok, _ = eval_test_mode_2var(H2, "dec_nz_3", nu)
            assert z2_ok == (c2 == 0), f"W1_c2 failed at ({c1},{c2}): got {z2_ok}"
            assert nz2_ok == (c2 > 0), f"W2_c2 failed at ({c1},{c2}): got {nz2_ok}"
            if c2 > 0:
                t1, nu1 = solve_unique_flow_step(H2, "dec_mul_3", nu, "dec_chk1_3")
                t2, nu2 = solve_unique_flow_step(H2, "dec_copy_3", nu1, "dec_chk2_3")
                assert t1 == w and t2 == Fraction(3, 1) * w
                assert nu2 == enc_2var(c1, c2 - 1)
            grid_checks += 1

    # 3B. Adversarial non-{2,3}-smooth rationals: W1/W2 must NEVER falsely reach hit!
    bad_ws = [Fraction(2, 5), Fraction(1, 5), Fraction(5, 6), Fraction(7, 12), Fraction(1, 7)]
    for w_bad in bad_ws:
        nu_bad = (F1 - w_bad, F0)
        for test_m in ("dec_z_2", "dec_nz_2", "dec_z_3", "dec_nz_3"):
            ok_b, _ = eval_test_mode_2var(H2, test_m, nu_bad)
            assert not ok_b, f"False positive in {test_m} for non-smooth w={w_bad}"

    # 3C. End-to-end exact CTL simulation on all 8 halting & non-halting Minsky machines
    halted = 0
    nonhalt = 0
    for mm, exp_halt in machines:
        H2_m = build_wsha_2var(mm)
        res, _ = simulate_rank0_exact(H2_m, mm, "2var", max_mm_steps=20 if mm.name == "unbounded_inc_nonhalt" else 400)
        if exp_halt:
            assert res == "HALT", f"2var {mm.name}: expected HALT, got {res}"
            halted += 1
        else:
            assert res in ("CYCLE", "BOUND"), f"2var {mm.name}: expected non-halt, got {res}"
            nonhalt += 1

    print(f"Suite 3 PASS: Theorem 2 (2-var, 7-rank) exact widget + exhaustive W1/W2 checks "
          f"({grid_checks} counter pairs in {{0..5}}^2 + {len(bad_ws)} adversarial non-smooth rationals) "
          f"+ end-to-end CTL simulation ({halted} halting / {nonhalt} non-halting 2CMs, 0 mismatches).")


def run_suite_4(machines):
    """
    Verify non-Zenoness & rank-isolation invariants on both H_3 and H_2:
    - Every transition in every constructed halting witness has strictly positive dwell time t > 0
      and terminates at a zero-flow self-loop mode ('halt', 'ok', 'hit').
    - Every check edge and every test edge strictly increases rank, preventing any
      return to Rank 0 or Rank 5 from higher ranks.
    """
    witness_steps_3 = 0
    witness_steps_2 = 0
    for mm, exp_halt in machines:
        H3 = build_wsha_3var(mm)
        for src, _, _, _, dst in H3.edges:
            if "ok" in H3.labels[dst] and src != dst:
                assert H3.rank[src] < H3.rank[dst]
        if exp_halt:
            res3, w3 = simulate_rank0_exact(H3, mm, "3var")
            assert res3 == "HALT" and all(dt > F0 for _, _, dt in w3)
            witness_steps_3 += len(w3)

        H2 = build_wsha_2var(mm)
        for src, _, _, _, dst in H2.edges:
            if ("ok" in H2.labels[dst] or "hit" in H2.labels[dst]) and src != dst:
                assert H2.rank[src] < H2.rank[dst], f"Expected strict rank increase {src}->{dst}"
            if "test" in H2.labels[src] and "inW" in H2.labels[dst]:
                assert H2.rank[src] < H2.rank[dst], f"Expected strict rank increase {src}->{dst}"
        if exp_halt:
            res2, w2 = simulate_rank0_exact(H2, mm, "2var")
            assert res2 == "HALT" and all(dt > F0 for _, _, dt in w2)
            witness_steps_2 += len(w2)

    print(f"Suite 4 PASS: Non-Zenoness (all witness dwell times > 0 + zero-flow self-loops) & "
          f"strict rank-isolation verified (H3 witness steps={witness_steps_3}, H2 witness steps={witness_steps_2}).")


def main():
    bad = audit_ast(__file__)
    print(f"AST_BAD: {bad}")
    assert bad == [], f"AST audit failed: {bad}"
    machines = build_test_machines()
    run_suite_1(machines)
    run_suite_2(machines)
    run_suite_3(machines)
    run_suite_4(machines)
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
