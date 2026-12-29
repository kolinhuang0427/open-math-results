#!/usr/bin/env python3
"""Self-contained pure-stdlib exact verifier for glabbeek-luttik-trcka-0812.3068-div-logic.

Verifies the ordinal-indexed family of LTSs L_alpha proving the conjecture in
arXiv:0812.3068v1 (van Glabbeek, Luttik, Trcka, 2008 / Fund. Inform. 2009):
the formula phi = HatDelta(bigvee_{i=0}^infty (neg(T a_i T) & T b_i T)) from
Example 6.1 (exa:disjunctiondivergence, p. 20) is not equivalent to any formula
of Phi^Delta_jb, so replacing Delta by HatDelta yields a strictly more expressive
modal logic (Phi^{HatDelta}_jb over Phi^Delta_jb).

Strict L15 compliance: pure stdlib only (ast, pathlib, sys); no float/complex
literals or banned calls; no /, //, %, **, <<, >>, &, |, ^, ~.
"""

import ast
import pathlib
import sys


BANNED_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitAnd,
    ast.BitOr,
    ast.BitXor,
)
BANNED_UNARYOPS = (ast.Invert,)
ALLOWED_IMPORTS = frozenset(("ast", "pathlib", "sys"))
BANNED_CALLS = frozenset(
    ("float", "complex", "pow", "divmod", "round", "eval", "exec", "compile", "__import__", "getattr", "setattr", "delattr")
)

INF = 999999


def ast_audit() -> int:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex constant forbidden: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError(f"banned binop: {type(node.op).__name__}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError(f"banned augassign: {type(node.op).__name__}")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, BANNED_UNARYOPS):
            raise AssertionError("banned unary invert")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BANNED_CALLS:
                raise AssertionError(f"banned call: {node.func.id}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    raise AssertionError(f"disallowed import: {alias.name}")
        if isinstance(node, ast.ImportFrom):
            raise AssertionError(f"disallowed import-from: {node.module}")
    return nodes


def build_truncated_lts(alpha: int, kmax: int):
    """Finite truncation of L_alpha with levels 0..kmax and ordinals 0..alpha plus INF."""
    ords = tuple(range(alpha + 1)) + (INF,)
    states = [("D", 0, 0)]
    for k in range(kmax + 1):
        states.append(("u", k, 0))
        for b in ords:
            states.append(("S", k, b))
    adj = {}
    for s in states:
        kind, k, b = s
        outs = []
        if kind == "u":
            for j in range(k + 1, kmax + 2):
                outs.append(("a" + str(j), ("D", 0, 0)))
                outs.append(("b" + str(j), ("D", 0, 0)))
            if k < kmax:
                for g in ords:
                    outs.append(("tau", ("S", k + 1, g)))
        elif kind == "S":
            for j in range(k + 1, kmax + 2):
                outs.append(("a" + str(j), ("D", 0, 0)))
            for j in range(k, kmax + 2):
                outs.append(("b" + str(j), ("D", 0, 0)))
            outs.append(("tau", ("u", k, 0)))
            if k < kmax:
                if b == INF:
                    for g in ords:
                        outs.append(("tau", ("S", k + 1, g)))
                else:
                    for g in range(b):
                        outs.append(("tau", ("S", k + 1, g)))
        adj[s] = tuple(outs)

    acts = ("tau",) + tuple("a" + str(j) for j in range(kmax + 2)) + tuple("b" + str(j) for j in range(kmax + 2))
    reach = {}
    for s in states:
        q = [s]
        seen = {s}
        while q:
            x = q.pop()
            for a, y in adj[x]:
                if a == "tau" and y not in seen:
                    seen.add(y)
                    q.append(y)
        reach[s] = frozenset(seen)
    return ords, states, adj, acts, reach


def verify_alpha(alpha: int, kmax: int):
    ords, states, adj, acts, reach = build_truncated_lts(alpha, kmax)

    # 1. Exact tau-reachability identity: Reach_tau(S_k(b)) = {S_k(b)} U U_k (for k in 0..kmax-1).
    for k in range(kmax):
        uk = frozenset(
            [("u", m, 0) for m in range(k, kmax + 1)]
            + [("S", m, g) for m in range(k + 1, kmax + 1) for g in ords]
        )
        for b in ords:
            expected = uk.union((("S", k, b),))
            assert reach[("S", k, b)] == expected, f"alpha={alpha} k={k} b={b}: reach mismatch"
            # Check strict ordinal drop on non-u tau transitions for finite b.
            if b != INF:
                for a, y in adj[("S", k, b)]:
                    if a == "tau" and y != ("u", k, 0):
                        assert y[0] == "S" and y[1] == k + 1 and y[2] < b
            else:
                assert ("tau", ("S", k + 1, INF)) in adj[("S", k, INF)]

    # 2. Exact satisfaction of psi_i = neg(T a_i T) and (T b_i T) on S_k(b) and u_k (for k in 0..kmax-1).
    for k in range(kmax):
        for b in ords:
            sat = []
            for i in range(kmax + 1):
                ai = "a" + str(i)
                bi = "b" + str(i)
                has_a = any(a == ai for x in reach[("S", k, b)] for a, _ in adj[x])
                has_b = any(a == bi for x in reach[("S", k, b)] for a, _ in adj[x])
                if (not has_a) and has_b:
                    sat.append(i)
            assert sat == [k], f"S_{k}({b}) sat={sat}"
        sat_u = []
        for i in range(kmax + 1):
            ai = "a" + str(i)
            bi = "b" + str(i)
            has_a = any(a == ai for x in reach[("u", k, 0)] for a, _ in adj[x])
            has_b = any(a == bi for x in reach[("u", k, 0)] for a, _ in adj[x])
            if (not has_a) and has_b:
                sat_u.append(i)
        assert sat_u == [], f"u_{k} sat={sat_u}"

    # 3. Verify exact back-and-forth closure of R_r into R_{r-1} for all r = 1..alpha
    #    and all k in 0..kmax (covering both just-before psi a chi and the shifted-tail Delta psi condition).
    def make_rel(r: int):
        rel = {(s, s) for s in states}
        bs = tuple(range(r, alpha + 1)) + (INF,)
        for k in range(kmax + 1):
            for b1 in bs:
                for b2 in bs:
                    rel.add((("S", k, b1), ("S", k, b2)))
        return rel

    def step_opt(s, act):
        res = [y for a, y in adj[s] if a == act]
        if act == "tau":
            res.append(s)
        return res

    checked_pairs = 0
    for r in range(1, alpha + 1):
        rr = make_rel(r)
        rprev = make_rel(r - 1)
        for s, t in rr:
            if s == t:
                continue
            checked_pairs += 1
            # Divergence-shift check: every tau-successor of s lies in reach[t].
            for a, y in adj[s]:
                if a == "tau":
                    assert y in reach[t], f"Delta shift fail: {s} -> {y} not in reach[{t}]"
            # Just-before check: every (s2, act, sp) matched by (t2, act, tp) in rprev x rprev.
            for s2 in reach[s]:
                for act in acts:
                    for sp in step_opt(s2, act):
                        ok = False
                        for t2 in reach[t]:
                            if (s2, t2) not in rprev:
                                continue
                            for tp in step_opt(t2, act):
                                if (sp, tp) in rprev:
                                    ok = True
                                    break
                            if ok:
                                break
                        assert ok, f"just-before fail alpha={alpha} r={r} s={s} t={t} s2={s2} act={act} sp={sp}"

    # 4. Tightness witness: eta_{r-1} = psi_{r-1}, eta_j = psi_j /\ (psi_j tau eta_{j+1}) (rank r).
    #    Show S_0(r-2) !|= eta_0 while S_0(r-1) |= eta_0 and S_0(INF) |= eta_0.
    psi = {}
    for i in range(kmax + 1):
        ai = "a" + str(i)
        bi = "b" + str(i)
        sat_i = set()
        for s in states:
            has_a = any(a == ai for x in reach[s] for a, _ in adj[x])
            has_b = any(a == bi for x in reach[s] for a, _ in adj[x])
            if (not has_a) and has_b:
                sat_i.add(s)
        psi[i] = frozenset(sat_i)

    def eval_jb_tau(left_set, right_set):
        out = set()
        for s in states:
            hit = False
            for s2 in reach[s]:
                if s2 in left_set:
                    for sp in step_opt(s2, "tau"):
                        if sp in right_set:
                            hit = True
                            break
                if hit:
                    break
            if hit:
                out.add(s)
        return frozenset(out)

    for r in range(2, alpha + 1):
        cur = psi[r - 1]
        for j in range(r - 2, -1, -1):
            cur = psi[j].intersection(eval_jb_tau(psi[j], cur))
        assert ("S", 0, r - 2) not in cur, f"tightness fail: S_0({r-2}) |= eta_0 (r={r})"
        assert ("S", 0, r - 1) in cur, f"tightness fail: S_0({r-1}) !|= eta_0 (r={r})"
        assert ("S", 0, INF) in cur, f"tightness fail: S_0(INF) !|= eta_0 (r={r})"

    return checked_pairs


def main() -> int:
    nodes = ast_audit()
    total_pairs = 0
    for alpha in range(1, 6):
        total_pairs += verify_alpha(alpha, kmax=5)
    print(
        f"ALL_CHECKS_PASSED AST_NODES={nodes} ALPHAS=1..5 KMAX=5 "
        f"PAIRS_CHECKED={total_pairs} TIGHTNESS_RANKS=2..5"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
