"""Independent finite-LTS verifier for arXiv:1007.5491v2 Conjecture {liveness}.

Verifies:
1. The commented-out draft context (tau_I(s) ||_empty r_sigma) ||_Act r_{sigma a}
   in arXiv:1007.5491v2 fails for G = {aa} and s = a.DIV.
2. Our context C[s] = lambda^{f_2}(lambda^{f_1}(tau_I(s)) ||_{d} r_{sigma d})
   satisfies C[s] |= liveness(G) <=> s |= liveness(a) across 16 diverse processes
   (deadlock, divergence, a.DIV, d-collision, infinite I-trace, nondeterminism, etc.)
   and 8 nontrivial target sets G (128 exact checks).
3. The state-operator reduction lambda^{m'}_eps satisfies
   lambda^{m'}_eps(s) |= liveness(a) <=> s |= liveness(G') across 16 processes
   and 6 target sets G' (96 exact checks).

Pure Python stdlib, zero floats, zero /, //, %, **, <<, >>, &, |, ^, ~.
"""

import ast
import sys

BANNED_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitXor,
    ast.BitAnd,
)
BANNED_UNARYOPS = (ast.Invert,)
ALLOWED_IMPORTS = frozenset({"ast", "sys"})


def ast_audit() -> int:
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float constant forbidden: {node.value!r}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    raise AssertionError(f"forbidden import: {alias.name}")
        if isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden import-from: {node.module}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError(f"forbidden binop: {type(node.op).__name__}")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, BANNED_UNARYOPS):
            raise AssertionError(f"forbidden unaryop: {type(node.op).__name__}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError(f"forbidden augassign: {type(node.op).__name__}")
    return count


TAU = "tau"


class LTS:
    """Finite LTS with explicit root and transition dict state -> tuple of (act, next_state)."""

    def __init__(self, root, transitions):
        self.root = root
        self.transitions = transitions  # dict[state, list[(act, state)]]

    def outs(self, s):
        return self.transitions.get(s, ())


def reachable_states(lts: LTS):
    seen = {lts.root}
    stack = [lts.root]
    while stack:
        s = stack.pop()
        for _, t in lts.outs(s):
            if t not in seen:
                seen.add(t)
                stack.append(t)
    return seen


def op_tau_hide(lts: LTS, hide_set: frozenset) -> LTS:
    trans = {}
    for s in reachable_states(lts):
        out = []
        for act, t in lts.outs(s):
            new_act = TAU if act in hide_set else act
            out.append((new_act, t))
        trans[s] = tuple(out)
    return LTS(lts.root, trans)


def op_rename(lts: LTS, fmap: dict) -> LTS:
    trans = {}
    for s in reachable_states(lts):
        out = []
        for act, t in lts.outs(s):
            new_act = TAU if act == TAU else fmap.get(act, act)
            out.append((new_act, t))
        trans[s] = tuple(out)
    return LTS(lts.root, trans)


def op_parallel(lts1: LTS, lts2: LTS, sync_set: frozenset) -> LTS:
    root = (lts1.root, lts2.root)
    seen = {root}
    stack = [root]
    trans = {}
    while stack:
        s1, s2 = stack.pop()
        out = []
        o1 = lts1.outs(s1)
        o2 = lts2.outs(s2)
        for a1, t1 in o1:
            if a1 not in sync_set:
                nxt = (t1, s2)
                out.append((a1, nxt))
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        for a2, t2 in o2:
            if a2 not in sync_set:
                nxt = (s1, t2)
                out.append((a2, nxt))
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        for a1, t1 in o1:
            if a1 in sync_set:
                for a2, t2 in o2:
                    if a2 == a1:
                        nxt = (t1, t2)
                        out.append((a1, nxt))
                        if nxt not in seen:
                            seen.add(nxt)
                            stack.append(nxt)
        trans[(s1, s2)] = tuple(out)
    return LTS(root, trans)


def has_prefix_in(word: tuple, gset: frozenset) -> bool:
    for i in range(len(word) + 1):
        if word[:i] in gset:
            return True
    return False


def op_state_liveness(lts: LTS, gset: frozenset, good_act: str, other_act: str) -> LTS:
    """Finite-history exact realization of lambda^{m'}_eps for finite gset."""
    max_len = 0
    for w in gset:
        if len(w) > max_len:
            max_len = len(w)

    def advance(hist: tuple, act: str):
        if hist == ("DONE",):
            return ("DONE",), good_act
        nh = hist + (act,)
        if nh in gset:
            return ("DONE",), good_act
        if len(nh) >= max_len:
            return ("FAIL",), other_act
        # If no word in gset extends nh, we can move to FAIL.
        can_ext = False
        for w in gset:
            if len(w) > len(nh) and w[: len(nh)] == nh:
                can_ext = True
                break
        if not can_ext:
            return ("FAIL",), other_act
        return nh, other_act

    root = (lts.root, ())
    seen = {root}
    stack = [root]
    trans = {}
    while stack:
        s, h = stack.pop()
        out = []
        for act, t in lts.outs(s):
            if act == TAU:
                nxt = (t, h)
                out.append((TAU, nxt))
            else:
                nh, nact = advance(h, act)
                nxt = (t, nh)
                out.append((nact, nxt))
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
        trans[(s, h)] = tuple(out)
    return LTS(root, trans)


def make_chain(word: tuple) -> LTS:
    trans = {}
    for i, a in enumerate(word):
        trans[i] = ((a, i + 1),)
    trans[len(word)] = ()
    return LTS(0, trans)


def can_reach_cycle(nodes: set, edges_fn) -> bool:
    """Return True iff the subgraph induced by `nodes` contains a directed cycle."""
    # Standard 3-color DFS: 0=unvisited, 1=active, 2=done.
    color = {}
    for start in nodes:
        if color.get(start, 0) != 0:
            continue
        stack = [(start, 0)]
        color[start] = 1
        while stack:
            u, idx = stack[-1]
            nbrs = [v for v in edges_fn(u) if v in nodes]
            if idx < len(nbrs):
                stack[-1] = (u, idx + 1)
                v = nbrs[idx]
                c = color.get(v, 0)
                if c == 1:
                    return True
                if c == 0:
                    color[v] = 1
                    stack.append((v, 0))
            else:
                color[u] = 2
                stack.pop()
    return False


def satisfies_liveness(lts: LTS, gset: frozenset) -> bool:
    """Exact decision procedure for finite LTS |= liveness(G) (finite G).

    A complete trace w fails to have a prefix in G iff there is a run
    starting at lts.root that stays strictly outside `hit_G` states and either:
      - ends in a deadlock state (no outgoing transitions in lts), OR
      - contains a directed cycle (either a tau-cycle -> diverg, or a cycle
        with a visible transition -> inf).
    """
    max_len = 0
    for w in gset:
        if len(w) > max_len:
            max_len = len(w)

    def next_hist(h: tuple, act: str):
        if act == TAU:
            return h
        nh = h + (act,)
        if nh in gset:
            return ("HIT",)
        if len(nh) >= max_len:
            return ("MISS",)
        for w in gset:
            if len(w) > len(nh) and w[: len(nh)] == nh:
                return nh
        return ("MISS",)

    # Build product of lts with history tracker, excluding ("HIT",) states.
    if () in gset:
        return True
    init = (lts.root, ())
    seen = {init}
    stack = [init]
    prod_edges = {}
    while stack:
        u = stack.pop()
        s, h = u
        outs = lts.outs(s)
        if not outs:
            # Deadlock before hitting G -> fails liveness(G)!
            return False
        nxt_list = []
        for act, t in outs:
            nh = next_hist(h, act)
            if nh == ("HIT",):
                continue
            v = (t, nh)
            nxt_list.append(v)
            if v not in seen:
                seen.add(v)
                stack.append(v)
        prod_edges[u] = nxt_list

    # Any directed cycle in the non-HIT subgraph gives an infinite run (either
    # divergence or infinite trace) avoiding G!
    if can_reach_cycle(seen, lambda u: prod_edges.get(u, ())):
        return False
    return True


def build_processes():
    """Return 16 diverse finite LTS processes covering deadlocks, divergence,
    a.DIV, d-collision, infinite I-trace, nondeterminism, and tau-prefixes."""
    procs = {}
    procs["0"] = LTS(0, {0: ()})
    procs["DIV"] = LTS(0, {0: ((TAU, 0),)})
    procs["a.0"] = LTS(0, {0: (("a", 1),), 1: ()})
    procs["a.DIV"] = LTS(0, {0: (("a", 1),), 1: ((TAU, 1),)})
    procs["b.a.0"] = LTS(0, {0: (("b", 1),), 1: (("a", 2),), 2: ()})
    procs["d.0"] = LTS(0, {0: (("d", 1),), 1: ()})
    procs["a.0+b.0"] = LTS(0, {0: (("a", 1), ("b", 2)), 1: (), 2: ()})
    procs["a.0+DIV"] = LTS(0, {0: (("a", 1), (TAU, 2)), 1: (), 2: ((TAU, 2),)})
    procs["b.DIV"] = LTS(0, {0: (("b", 1),), 1: ((TAU, 1),)})
    procs["b.a.DIV"] = LTS(0, {0: (("b", 1),), 1: (("a", 2),), 2: ((TAU, 2),)})
    procs["b^omega"] = LTS(0, {0: (("b", 0),)})
    procs["a.b^omega"] = LTS(0, {0: (("a", 1),), 1: (("b", 1),)})
    procs["b.(a.0+b.0)"] = LTS(0, {0: (("b", 1),), 1: (("a", 2), ("b", 3)), 2: (), 3: ()})
    procs["d.a.0"] = LTS(0, {0: (("d", 1),), 1: (("a", 2),), 2: ()})
    procs["c.a.d.0"] = LTS(0, {0: (("c", 1),), 1: (("a", 2),), 2: (("d", 3),), 3: ()})
    procs["tau.a.0"] = LTS(0, {0: ((TAU, 1),), 1: (("a", 2),), 2: ()})
    return procs


def pick_sigma_a(gset: frozenset):
    best = None
    for w in sorted(gset, key=lambda x: (len(x), x)):
        best = w
        break
    assert best is not None and len(best) >= 1
    return best[:-1], best[-1]


def build_context(s: LTS, gset: frozenset, act_universe: frozenset) -> tuple:
    sigma, a = pick_sigma_a(gset)
    # Choose fresh d not in {a} U alph(sigma).
    used = {a}.union(sigma)
    d = "d_fresh"
    assert d not in used and d not in act_universe
    univ_with_d = act_universe.union({d})
    hide_i = univ_with_d.difference({a})
    t1 = op_tau_hide(s, hide_i)
    f1 = {a: d, d: a}
    ts = op_rename(t1, f1)
    r_sd = make_chain(sigma + (d,))
    us = op_parallel(ts, r_sd, frozenset({d}))
    f2 = {d: a}
    cs = op_rename(us, f2)
    return cs, a


def build_draft_context(s: LTS, gset: frozenset, act_universe: frozenset) -> tuple:
    """The commented-out draft context from 1007.5491v2: (tau_I(s) ||_empty r_sigma) ||_Act r_{sigma a}."""
    sigma, a = pick_sigma_a(gset)
    hide_i = act_universe.difference({a})
    ts = op_tau_hide(s, hide_i)
    r_s = make_chain(sigma)
    r_sa = make_chain(sigma + (a,))
    inter = op_parallel(ts, r_s, frozenset())
    draft = op_parallel(inter, r_sa, act_universe)
    return draft, a


def satisfies_canonical_liveness(lts: LTS, good_act: str) -> bool:
    """Exact check for lts |= liveness(good_act): every complete trace contains good_act."""
    init = lts.root
    seen = {init}
    stack = [init]
    edges = {}
    while stack:
        u = stack.pop()
        outs = lts.outs(u)
        if not outs:
            return False
        nxt_list = []
        for act, v in outs:
            if act == good_act:
                continue
            nxt_list.append(v)
            if v not in seen:
                seen.add(v)
                stack.append(v)
        edges[u] = nxt_list
    if can_reach_cycle(seen, lambda u: edges.get(u, ())):
        return False
    return True


def main() -> int:
    nodes = ast_audit()
    act_univ = frozenset({"a", "b", "c", "d"})
    procs = build_processes()

    # 1. Confirm the commented-out draft context fails on G = {aa}, s = a.DIV.
    g_aa = frozenset({("a", "a")})
    draft_lts, da = build_draft_context(procs["a.DIV"], g_aa, act_univ)
    assert satisfies_canonical_liveness(procs["a.DIV"], da) is True
    assert satisfies_liveness(draft_lts, g_aa) is False

    # 2. Verify our context C[s] on 16 processes x 8 nontrivial G sets = 128 pairs.
    g_list = [
        frozenset({("a",)}),
        frozenset({("a",), ("b",)}),
        frozenset({("a", "a")}),
        frozenset({("a", "a", "a")}),
        frozenset({("b", "a"), ("a", "b", "a")}),
        frozenset({("a", "b"), ("b", "a")}),
        frozenset({("a", "b", "a"), ("b", "b")}),
        frozenset({("a", "c"), ("b", "c", "a"), ("a", "a", "b")}),
    ]
    ctx_checks = 0
    for gset in g_list:
        for name, p in procs.items():
            cs, a = build_context(p, gset, act_univ)
            lhs = satisfies_liveness(cs, gset)
            rhs = satisfies_canonical_liveness(p, a)
            assert lhs == rhs, f"ctx fail: G={gset} s={name} lhs={lhs} rhs={rhs}"
            ctx_checks += 1

    # 3. Verify Step 2 (canonical liveness state operator lambda^{m'}_eps) on 16 x 6 = 96 pairs.
    gp_list = [
        frozenset({("a",)}),
        frozenset({("a",), ("a", "b")}),
        frozenset({("a", "b"), ("b", "a"), ("a", "a")}),
        frozenset({("b",), ("a", "a")}),
        frozenset({("b", "a")}),
        frozenset({("c",), ("a", "b")}),
    ]
    canon_checks = 0
    for gset in gp_list:
        for name, p in procs.items():
            lam = op_state_liveness(p, gset, "a", "e_other")
            lhs = satisfies_canonical_liveness(lam, "a")
            rhs = satisfies_liveness(p, gset)
            assert lhs == rhs, f"canon fail: G'={gset} s={name} lhs={lhs} rhs={rhs}"
            canon_checks += 1

    print(
        f"ALL_CHECKS_PASSED AST_NODES={nodes} PROCS={len(procs)} "
        f"DRAFT_FAIL_CONFIRMED=1 CTX_CHECKS={ctx_checks} CANON_CHECKS={canon_checks}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
