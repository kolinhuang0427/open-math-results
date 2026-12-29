"""Pure-stdlib exact verifier for ferrante-0805.3462-full-enriched-pdmc.

Zero-float, zero-div, zero-mod, zero-bitop, AST-self-audited.
Verifies:
  1. Lemma 1 (distinctness of forward and backward matching PDS rules, incl. bot & eps-pop).
  2. Exact Zielonka parity-game solver + UP cap coUP Boolean closure witness counts.
  3. Lemma 2 (FSMC & PDMC scan-gadget, nominal pop-check, reverse pop-check, priorities,
     size bound) vs exact Tarski fixed-point semantics on finite Kripke structures AND
     bounded-stack exact PDS configuration slices (with multi-symbol pushes, bot-rules,
     eps-pops, huge binary-encoded grading bounds, inverse programs, nominals, alt depth 2-3).
  4. Lemma 3 (Walukiewicz normal-form pushdown parity game -> finite summary game G_hat)
     against known ground-truth winners on 3-type pushdown parity games (incl. infinite
     excursions, return sets, nested pushes, and priority-limsup tracking).
  5. Zielonka complexity recurrence T(n, d) <= binom(n + d, d) <= (n + 1)^d.
"""

import ast
import itertools
import os
import sys

BOT = "BOT"


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.BitOr, ast.BitAnd, ast.BitXor, ast.LShift, ast.RShift)
    banned_uops = (ast.Invert,)
    banned_names = {"fl" + "oat", "com" + "plex", "math", "fractions", "decimal", "random", "divmod"}
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"fl" + "oat", "com" + "plex"}:
            raise AssertionError(f"banned constant {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError(f"banned binop {type(node.op).__name__} line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            raise AssertionError(f"banned augassign {type(node.op).__name__} line {node.lineno}")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, banned_uops):
            raise AssertionError(f"banned unaryop {type(node.op).__name__} line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"banned name {node.id} line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in {"ast", "itertools", "os", "sys"}:
                    raise AssertionError(f"banned import {alias.name}")
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("banned ImportFrom")
    return count


def is_even(x):
    # Check parity without mod/bitop.
    q = 0
    while q + q < x:
        q = q + 1
    return q + q == x


# ---------- Finite Parity Game (Zielonka's recursive algorithm) ----------
# Game: nodes (set), owner (dict v -> 0 or 1), prio (dict v -> int >= 0),
#       edges (dict v -> list of successors; dead-end loses for owner).

def attractor(nodes, owner, edges, target, player):
    attr = set(target)
    preds = {v: [] for v in nodes}
    out_rem = {}
    for v in nodes:
        succs = [u for u in edges.get(v, ()) if u in nodes]
        out_rem[v] = len(succs)
        for u in succs:
            preds[u].append(v)
    queue = list(target)
    idx = 0
    while idx < len(queue):
        u = queue[idx]
        idx = idx + 1
        for p in preds[u]:
            if p in attr:
                continue
            if owner[p] == player:
                attr.add(p)
                queue.append(p)
            else:
                out_rem[p] = out_rem[p] - 1
                if out_rem[p] == 0:
                    attr.add(p)
                    queue.append(p)
    return attr


def zielonka(nodes, owner, prio, edges):
    if not nodes:
        return (set(), set())
    max_p = max(prio[v] for v in nodes)
    pl = 0 if is_even(max_p) else 1
    opp = 1 - pl
    u_set = {v for v in nodes if prio[v] == max_p}
    a_set = attractor(nodes, owner, edges, u_set, pl)
    rem = nodes.difference(a_set)
    w0_sub, w1_sub = zielonka(rem, owner, prio, edges)
    w_opp_sub = w1_sub if pl == 0 else w0_sub
    if not w_opp_sub:
        if pl == 0:
            return (set(nodes), set())
        return (set(), set(nodes))
    b_set = attractor(nodes, owner, edges, w_opp_sub, opp)
    rem2 = nodes.difference(b_set)
    w0_2, w1_2 = zielonka(rem2, owner, prio, edges)
    if opp == 0:
        return (w0_2.union(b_set), w1_2)
    return (w0_2, w1_2.union(b_set))


# ---------- Fully Enriched mu-Calculus AST & Exact Tarski Evaluator ----------
# Formulas as tuples:
#   ("true",) / ("false",)
#   ("prop", p) / ("nprop", p)
#   ("nom", o) / ("nnom", o)
#   ("var", y)
#   ("or", f1, f2) / ("and", f1, f2)
#   ("atleast", n, beta, f1)   where beta = (alpha, is_inv)
#   ("allbut", n, beta, f1)
#   ("mu", y, f1) / ("nu", y, f1)

def subformula_ids(phi):
    # Returns dict sid -> (formula, children_sids), binders dict y -> (kind, sid, prio)
    nodes = {}
    binders = {}

    def rec(f):
        sid = len(nodes)
        nodes[sid] = [f, ()]
        tag = f[0]
        if tag in ("or", "and"):
            c1 = rec(f[1])
            c2 = rec(f[2])
            h = max(c1[1], c2[1])
            nodes[sid][1] = (c1[0], c2[0])
            return (sid, h)
        if tag in ("atleast", "allbut"):
            c1 = rec(f[3])
            nodes[sid][1] = (c1[0],)
            return (sid, c1[1])
        if tag in ("mu", "nu"):
            c1 = rec(f[2])
            nodes[sid][1] = (c1[0],)
            h = c1[1] + 1
            y = f[1]
            assert y not in binders, f"duplicate binder {y}"
            pr = (h + h) if tag == "nu" else (h + h + 1)
            binders[y] = (tag, sid, pr)
            return (sid, h)
        return (sid, -1)

    rec(phi)
    # Verify outer binder strictly dominates inner binder
    for y, (_, ysid, ypr) in binders.items():
        # BFS inside body of y
        stack = list(nodes[ysid][1])
        seen = set()
        while stack:
            cur = stack.pop()
            if cur in seen:
                continue
            seen.add(cur)
            cf = nodes[cur][0]
            if cf[0] in ("mu", "nu"):
                assert ypr > binders[cf[1]][2]
            for nxt in nodes[cur][1]:
                stack.append(nxt)
    return nodes, binders


def eval_tarski(universe, rel_map, prop_map, nom_map, phi, val=None):
    if val is None:
        val = {}
    tag = phi[0]
    if tag == "true":
        return set(universe)
    if tag == "false":
        return set()
    if tag == "prop":
        return set(prop_map.get(phi[1], ())).intersection(universe)
    if tag == "nprop":
        return set(universe).difference(prop_map.get(phi[1], ()))
    if tag == "nom":
        s = nom_map[phi[1]]
        return {s} if s in universe else set()
    if tag == "nnom":
        s = nom_map[phi[1]]
        return set(universe).difference({s})
    if tag == "var":
        return set(val[phi[1]])
    if tag == "or":
        return eval_tarski(universe, rel_map, prop_map, nom_map, phi[1], val).union(
            eval_tarski(universe, rel_map, prop_map, nom_map, phi[2], val)
        )
    if tag == "and":
        return eval_tarski(universe, rel_map, prop_map, nom_map, phi[1], val).intersection(
            eval_tarski(universe, rel_map, prop_map, nom_map, phi[2], val)
        )
    if tag in ("atleast", "allbut"):
        n_bound, (alpha, is_inv), f1 = phi[1], phi[2], phi[3]
        sub_sat = eval_tarski(universe, rel_map, prop_map, nom_map, f1, val)
        r_pairs = rel_map[alpha]
        res = set()
        for w in universe:
            if not is_inv:
                nbrs = {w2 for (a, w2) in r_pairs if a == w and w2 in universe}
            else:
                nbrs = {w1 for (w1, b) in r_pairs if b == w and w1 in universe}
            if tag == "atleast":
                good = sum(1 for u in nbrs if u in sub_sat)
                if good >= n_bound + 1:
                    res.add(w)
            else:
                bad = sum(1 for u in nbrs if u not in sub_sat)
                if bad <= n_bound:
                    res.add(w)
        return res
    if tag == "mu":
        y, f1 = phi[1], phi[2]
        cur = set()
        while True:
            nv = dict(val)
            nv[y] = cur
            nxt = eval_tarski(universe, rel_map, prop_map, nom_map, f1, nv)
            if nxt == cur:
                return cur
            cur = nxt
    if tag == "nu":
        y, f1 = phi[1], phi[2]
        cur = set(universe)
        while True:
            nv = dict(val)
            nv[y] = cur
            nxt = eval_tarski(universe, rel_map, prop_map, nom_map, f1, nv)
            if nxt == cur:
                return cur
            cur = nxt
    raise AssertionError(f"unknown tag {tag}")


# ---------- FSMC Scan-Gadget Parity Game ----------

def build_fsmc_game(universe, rel_map, prop_map, nom_map, phi):
    sub_nodes, binders = subformula_ids(phi)
    max_p = max([0] + [b[2] for b in binders.values()])
    nodes = set()
    owner = {}
    prio = {}
    edges = {}

    win0 = ("WIN0",)
    win1 = ("WIN1",)
    for wn, ow, pr in ((win0, 0, 0), (win1, 1, 1)):
        nodes.add(wn)
        owner[wn] = ow
        prio[wn] = pr
        edges[wn] = [wn]

    def add(v, ow, pr):
        if v not in nodes:
            nodes.add(v)
            owner[v] = ow
            prio[v] = pr
            edges[v] = []

    for w in universe:
        for sid, (f, ch) in sub_nodes.items():
            v = ("M", w, sid)
            tag = f[0]
            if tag == "true":
                add(v, 0, 0)
                edges[v].append(win0)
            elif tag == "false":
                add(v, 0, 0)
                edges[v].append(win1)
            elif tag == "prop":
                add(v, 0, 0)
                edges[v].append(win0 if w in prop_map.get(f[1], ()) else win1)
            elif tag == "nprop":
                add(v, 0, 0)
                edges[v].append(win1 if w in prop_map.get(f[1], ()) else win0)
            elif tag == "nom":
                add(v, 0, 0)
                edges[v].append(win0 if w == nom_map[f[1]] else win1)
            elif tag == "nnom":
                add(v, 0, 0)
                edges[v].append(win1 if w == nom_map[f[1]] else win0)
            elif tag == "var":
                _, bsid, bpr = binders[f[1]]
                add(v, 0, bpr)
                edges[v].append(("M", w, bsid))
            elif tag == "or":
                add(v, 0, 0)
                edges[v].extend([("M", w, ch[0]), ("M", w, ch[1])])
            elif tag == "and":
                add(v, 1, 0)
                edges[v].extend([("M", w, ch[0]), ("M", w, ch[1])])
            elif tag in ("mu", "nu"):
                add(v, 0, 0)
                edges[v].append(("M", w, ch[0]))
            elif tag in ("atleast", "allbut"):
                n_bound, (alpha, is_inv), _ = f[1], f[2], f[3]
                if not is_inv:
                    nbrs = sorted({w2 for (a, w2) in rel_map[alpha] if a == w and w2 in universe})
                else:
                    nbrs = sorted({w1 for (w1, b) in rel_map[alpha] if b == w and w1 in universe})
                picker = 0 if tag == "atleast" else 1
                verifier = 1 - picker
                lose = win1 if tag == "atleast" else win0
                win_sc = win0 if tag == "atleast" else win1
                m = len(nbrs)
                t = n_bound + 1
                add(v, picker, 0)
                if t > m:
                    edges[v].append(lose)
                else:
                    edges[v].append(("S", w, sid, 0, t))
                    for i in range(m + 1):
                        for c in range(t + 1):
                            sv = ("S", w, sid, i, c)
                            add(sv, picker, 0)
                            if c == 0:
                                edges[sv].append(win_sc)
                            elif i == m:
                                edges[sv].append(lose)
                            else:
                                edges[sv].append(("S", w, sid, i + 1, c))
                                bv = ("B", w, sid, i, c)
                                add(bv, verifier, 0)
                                edges[sv].append(bv)
                                edges[bv].append(("S", w, sid, i + 1, c - 1))
                                edges[bv].append(("M", nbrs[i], ch[0]))
    return nodes, owner, prio, edges


def test_fsmc_suite():
    # Rich Kripke structure with cycles, self-loops, multi-programs, nominals, inverse edges
    universe = [0, 1, 2, 3, 4]
    rel_map = {
        "a": {(0, 1), (0, 2), (0, 3), (1, 1), (1, 4), (2, 0), (2, 3), (3, 4), (4, 0), (4, 2)},
        "b": {(0, 0), (1, 2), (2, 2), (3, 0), (3, 1), (4, 3)},
    }
    prop_map = {
        "p": {0, 2, 4},
        "q": {1, 2, 3},
    }
    nom_map = {"o0": 0, "o3": 3}

    huge = 2 ** 60
    formulas = [
        ("atleast", 1, ("a", False), ("prop", "q")),
        ("atleast", 2, ("a", False), ("prop", "q")),
        ("atleast", huge, ("a", False), ("prop", "p")),
        ("allbut", 0, ("a", True), ("nprop", "p")),
        ("allbut", 1, ("a", True), ("prop", "p")),
        ("allbut", huge, ("b", True), ("false",)),
        ("mu", "x", ("or", ("nom", "o3"), ("atleast", 1, ("a", True), ("var", "x")))),
        ("nu", "y", ("and", ("allbut", 1, ("a", False), ("var", "y")), ("or", ("prop", "p"), ("atleast", 0, ("b", True), ("var", "y"))))),
        # Alt depth 2: nu y. mu x. ((p & [1,a^-]y) | <0,a>x)
        ("nu", "y", ("mu", "x", ("or",
            ("and", ("prop", "p"), ("allbut", 1, ("a", True), ("var", "y"))),
            ("atleast", 0, ("a", False), ("var", "x")),
        ))),
        # Alt depth 3: mu z. nu y. mu x. (o0 | (q & <1,a>y) | (<0,b^->x & [0,a]z))
        ("mu", "z", ("nu", "y", ("mu", "x", ("or",
            ("nom", "o0"),
            ("or",
                ("and", ("prop", "q"), ("atleast", 1, ("a", False), ("var", "y"))),
                ("and", ("atleast", 0, ("b", True), ("var", "x")), ("allbut", 0, ("a", False), ("var", "z"))),
            ),
        )))),
    ]
    checked = 0
    for phi in formulas:
        expected = eval_tarski(universe, rel_map, prop_map, nom_map, phi)
        nodes, owner, prio, edges = build_fsmc_game(universe, rel_map, prop_map, nom_map, phi)
        w0, w1 = zielonka(nodes, owner, prio, edges)
        assert w0.union(w1) == nodes and not w0.intersection(w1)
        got = {w for w in universe if ("M", w, 0) in w0}
        assert got == expected, f"FSMC mismatch on {phi}: got {got}, expected {expected}"
        checked = checked + 1
    return checked


# ---------- PDS Representation & Lemma 1 Distinctness Check ----------
# Rule: (alpha, q_src, A_top, q_dst, gamma_tuple)
# Stack: tuple of symbols top-first ending in BOT.

def pds_apply_fwd(rule, conf):
    alpha, q_src, a_top, q_dst, gamma = rule
    q, stack = conf
    if q != q_src or stack[0] != a_top:
        return None
    if a_top == BOT:
        assert len(stack) == 1 and gamma[-1] == BOT and BOT not in gamma[:-1]
        return (q_dst, gamma)
    assert BOT not in gamma
    return (q_dst, gamma + stack[1:])


def pds_apply_bwd(rule, conf):
    alpha, q_src, a_top, q_dst, gamma = rule
    q, stack = conf
    if q != q_dst:
        return None
    if a_top == BOT:
        if stack == gamma:
            return (q_src, (BOT,))
        return None
    k = len(gamma)
    if len(stack) >= k + 1 and stack[:k] == gamma:
        return (q_src, (a_top,) + stack[k:])
    return None


def make_test_pds():
    states = ["q0", "q1", "q2"]
    gamma_syms = ["A", "B"]
    rules = [
        # Push lengths 0, 1, 2, 3, bot-rules, overlapping targets
        ("a", "q0", BOT, "q0", ("A", BOT)),
        ("a", "q0", BOT, "q1", ("A", "B", BOT)),
        ("a", "q0", BOT, "q1", (BOT,)),
        ("a", "q0", "A", "q1", ("B", "A")),
        ("a", "q0", "A", "q1", ()),          # pure pop!
        ("a", "q1", "A", "q0", ("A",)),      # replace
        ("a", "q1", "B", "q0", ("A", "B")),  # push len 2
        ("a", "q1", "B", "q2", ("B", "A", "B")),  # push len 3
        ("a", "q2", "B", "q1", ()),
        ("a", "q2", "A", "q0", ("A",)),
        ("a", "q2", BOT, "q0", ("B", BOT)),
        ("b", "q0", "A", "q0", ("A",)),
        ("b", "q1", "B", "q2", ()),
        ("b", "q2", "B", "q1", ("B", "B")),
        ("b", "q0", BOT, "q1", ("A", BOT)),
    ]
    # Deduplicate check
    assert len(rules) == len(set(rules))
    rho1 = {
        "p": {("q0", BOT), ("q0", "A"), ("q2", "B")},
        "r": {("q1", "A"), ("q1", "B"), ("q2", "A")},
    }
    rho2 = {
        "o_init": ("q0", (BOT,)),
        "o_ab": ("q1", ("A", "B", BOT)),
    }
    return states, gamma_syms, rules, rho1, rho2


def test_lemma1_distinctness():
    states, gamma_syms, rules, _, _ = make_test_pds()
    stacks = [
        (BOT,),
        ("A", BOT), ("B", BOT),
        ("A", "A", BOT), ("A", "B", BOT), ("B", "A", BOT), ("B", "B", BOT),
        ("B", "A", "B", BOT), ("A", "B", "A", BOT), ("B", "B", "A", BOT),
    ]
    confs = [(q, st) for q in states for st in stacks]
    checked = 0
    for alpha in ("a", "b"):
        arules = [r for r in rules if r[0] == alpha]
        for w in confs:
            fwd_out = []
            bwd_out = []
            for r in arules:
                nf = pds_apply_fwd(r, w)
                if nf is not None:
                    assert nf[1][-1] == BOT and BOT not in nf[1][:-1]
                    fwd_out.append(nf)
                nb = pds_apply_bwd(r, w)
                if nb is not None:
                    assert nb[1][-1] == BOT and BOT not in nb[1][:-1]
                    # Verify forward rule maps nb back to w!
                    assert pds_apply_fwd(r, nb) == w
                    bwd_out.append(nb)
            assert len(fwd_out) == len(set(fwd_out)), f"dup fwd at {w}"
            assert len(bwd_out) == len(set(bwd_out)), f"dup bwd at {w}"
            checked = checked + 1
    return checked


# ---------- Lemma 2 Normal-Form Pushdown Parity Game Builder ----------
# Normal-form rule: (p_src, X_top) -> (op, p_dst, sym)
#   op == "rep": replace X_top by sym (sym == BOT iff X_top == BOT)
#   op == "push": replace X_top by (sym, X_top) with sym != BOT
#   op == "pop": pop X_top (only when X_top != BOT)

def build_normal_form_pdg(states, gamma_syms, rules, rho1, rho2, phi, c0):
    gamma_bot = tuple(gamma_syms) + (BOT,)
    sub_nodes, binders = subformula_ids(phi)
    max_p = max([0] + [b[2] for b in binders.values()])
    owner = {}
    prio = {}
    trans = {}  # (p, X) -> list of (op, p_dst, sym)

    def add_state(p, ow, pr):
        if p not in owner:
            owner[p] = ow
            prio[p] = pr

    def add_rule(p, x, op, pd, sym):
        if op == "rep":
            assert (x == BOT) == (sym == BOT)
        elif op == "push":
            assert sym != BOT
        elif op == "pop":
            assert x != BOT and sym is None
        else:
            raise AssertionError(op)
        trans.setdefault((p, x), []).append((op, pd, sym))

    win0 = ("WIN0",)
    win1 = ("WIN1",)
    add_state(win0, 0, 0)
    add_state(win1, 1, 1)
    for x in gamma_bot:
        add_rule(win0, x, "rep", win0, x)
        add_rule(win1, x, "rep", win1, x)

    # Init chain from (p_init, BOT) to (q0, w0)
    q0, w0 = c0
    assert w0[-1] == BOT and BOT not in w0[:-1]
    prefix = w0[:-1]
    p_start = ("M", q0, 0)
    if not prefix:
        p_init = p_start
    else:
        ell = len(prefix)
        p_init = ("INIT", ell)
        for j in range(ell, 0, -1):
            st = ("INIT", j)
            nxt = p_start if j == 1 else ("INIT", j - 1)
            add_state(st, 0, 0)
            for x in gamma_bot:
                add_rule(st, x, "push", nxt, prefix[j - 1])

    for q in states:
        for sid, (f, ch) in sub_nodes.items():
            v = ("M", q, sid)
            tag = f[0]
            if tag == "true":
                add_state(v, 0, 0)
                for x in gamma_bot:
                    add_rule(v, x, "rep", win0, x)
            elif tag == "false":
                add_state(v, 0, 0)
                for x in gamma_bot:
                    add_rule(v, x, "rep", win1, x)
            elif tag in ("prop", "nprop"):
                add_state(v, 0, 0)
                pset = rho1.get(f[1], set())
                for x in gamma_bot:
                    hit = (q, x) in pset
                    if tag == "nprop":
                        hit = not hit
                    add_rule(v, x, "rep", win0 if hit else win1, x)
            elif tag in ("nom", "nnom"):
                add_state(v, 0, 0)
                qo, wo = rho2[f[1]]
                ok = win0 if tag == "nom" else win1
                bad = win1 if tag == "nom" else win0
                if q != qo:
                    for x in gamma_bot:
                        add_rule(v, x, "rep", bad, x)
                else:
                    syms = wo[:-1]
                    s_len = len(syms)
                    first_ch = ("NOM", sid, 0)
                    for x in gamma_bot:
                        add_rule(v, x, "rep", first_ch, x)
                    for j in range(s_len):
                        ns = ("NOM", sid, j)
                        nxt = ("NOM", sid, j + 1)
                        add_state(ns, 0, 0)
                        for x in gamma_bot:
                            if x == syms[j]:
                                add_rule(ns, x, "pop", nxt, None)
                            else:
                                add_rule(ns, x, "rep", bad, x)
                    last_ns = ("NOM", sid, s_len)
                    add_state(last_ns, 0, 0)
                    for x in gamma_bot:
                        add_rule(last_ns, x, "rep", ok if x == BOT else bad, x)
            elif tag == "var":
                _, bsid, bpr = binders[f[1]]
                add_state(v, 0, bpr)
                for x in gamma_bot:
                    add_rule(v, x, "rep", ("M", q, bsid), x)
            elif tag == "or":
                add_state(v, 0, 0)
                for x in gamma_bot:
                    add_rule(v, x, "rep", ("M", q, ch[0]), x)
                    add_rule(v, x, "rep", ("M", q, ch[1]), x)
            elif tag == "and":
                add_state(v, 1, 0)
                for x in gamma_bot:
                    add_rule(v, x, "rep", ("M", q, ch[0]), x)
                    add_rule(v, x, "rep", ("M", q, ch[1]), x)
            elif tag in ("mu", "nu"):
                add_state(v, 0, 0)
                for x in gamma_bot:
                    add_rule(v, x, "rep", ("M", q, ch[0]), x)
            elif tag in ("atleast", "allbut"):
                n_bound, (alpha, is_inv), _ = f[1], f[2], f[3]
                if not is_inv:
                    rel_rules = [r for r in rules if r[0] == alpha and r[1] == q]
                else:
                    rel_rules = [r for r in rules if r[0] == alpha and r[3] == q]
                picker = 0 if tag == "atleast" else 1
                verifier = 1 - picker
                lose = win1 if tag == "atleast" else win0
                win_sc = win0 if tag == "atleast" else win1
                m = len(rel_rules)
                t = n_bound + 1
                add_state(v, picker, 0)
                if t > m:
                    for x in gamma_bot:
                        add_rule(v, x, "rep", lose, x)
                else:
                    for x in gamma_bot:
                        add_rule(v, x, "rep", ("S", q, sid, 0, t), x)
                    for i in range(m + 1):
                        for c in range(t + 1):
                            sv = ("S", q, sid, i, c)
                            add_state(sv, picker, 0)
                            if c == 0:
                                for x in gamma_bot:
                                    add_rule(sv, x, "rep", win_sc, x)
                            elif i == m:
                                for x in gamma_bot:
                                    add_rule(sv, x, "rep", lose, x)
                            else:
                                bv = ("B", q, sid, i, c)
                                add_state(bv, verifier, 0)
                                r_idx = i
                                app = ("APP", q, sid, r_idx)
                                for x in gamma_bot:
                                    add_rule(sv, x, "rep", ("S", q, sid, i + 1, c), x)
                                    add_rule(sv, x, "rep", bv, x)
                                    add_rule(bv, x, "rep", ("S", q, sid, i + 1, c - 1), x)
                                    add_rule(bv, x, "rep", app, x)
                    for r_idx, rule in enumerate(rel_rules):
                        _, q_src, a_top, q_dst, gamma_r = rule
                        app = ("APP", q, sid, r_idx)
                        if not is_inv:
                            dst_m = ("M", q_dst, ch[0])
                            add_state(app, picker, 0)
                            if a_top == BOT:
                                syms = gamma_r[:-1]
                                s_len = len(syms)
                                for x in gamma_bot:
                                    if x != BOT:
                                        add_rule(app, x, "rep", lose, x)
                                    elif s_len == 0:
                                        add_rule(app, BOT, "rep", dst_m, BOT)
                                    else:
                                        nxt = dst_m if s_len == 1 else ("FWD", q, sid, r_idx, s_len - 2)
                                        add_rule(app, BOT, "push", nxt, syms[s_len - 1])
                                for k in range(s_len - 2, -1, -1):
                                    fs = ("FWD", q, sid, r_idx, k)
                                    add_state(fs, picker, 0)
                                    nxt = dst_m if k == 0 else ("FWD", q, sid, r_idx, k - 1)
                                    for x in gamma_bot:
                                        add_rule(fs, x, "push", nxt, syms[k])
                            else:
                                s_len = len(gamma_r)
                                for x in gamma_bot:
                                    if x != a_top:
                                        add_rule(app, x, "rep", lose, x)
                                    elif s_len == 0:
                                        add_rule(app, a_top, "pop", dst_m, None)
                                    elif s_len == 1:
                                        add_rule(app, a_top, "rep", dst_m, gamma_r[0])
                                    else:
                                        nxt = ("FWD", q, sid, r_idx, s_len - 2)
                                        add_rule(app, a_top, "rep", nxt, gamma_r[s_len - 1])
                                for k in range(s_len - 2, -1, -1):
                                    fs = ("FWD", q, sid, r_idx, k)
                                    add_state(fs, picker, 0)
                                    nxt = dst_m if k == 0 else ("FWD", q, sid, r_idx, k - 1)
                                    for x in gamma_bot:
                                        add_rule(fs, x, "push", nxt, gamma_r[k])
                        else:
                            dst_m = ("M", q_src, ch[0])
                            if a_top == BOT:
                                syms = gamma_r[:-1]
                                s_len = len(syms)
                                # app IS step 0
                                for j in range(s_len):
                                    rs = app if j == 0 else ("REV", q, sid, r_idx, j)
                                    nxt = ("REV", q, sid, r_idx, j + 1)
                                    add_state(rs, picker, 0)
                                    for x in gamma_bot:
                                        if x == syms[j]:
                                            add_rule(rs, x, "pop", nxt, None)
                                        else:
                                            add_rule(rs, x, "rep", lose, x)
                                last_rs = app if s_len == 0 else ("REV", q, sid, r_idx, s_len)
                                add_state(last_rs, picker, 0)
                                for x in gamma_bot:
                                    add_rule(last_rs, x, "rep", dst_m if x == BOT else lose, x)
                            else:
                                s_len = len(gamma_r)
                                for j in range(s_len):
                                    rs = app if j == 0 else ("REV", q, sid, r_idx, j)
                                    nxt = ("REV", q, sid, r_idx, j + 1)
                                    add_state(rs, picker, 0)
                                    for x in gamma_bot:
                                        if x == gamma_r[j]:
                                            add_rule(rs, x, "pop", nxt, None)
                                        else:
                                            add_rule(rs, x, "rep", lose, x)
                                last_rs = app if s_len == 0 else ("REV", q, sid, r_idx, s_len)
                                add_state(last_rs, picker, 0)
                                for x in gamma_bot:
                                    add_rule(last_rs, x, "push", dst_m, a_top)

    # Check polynomial size bound from PROOF.md Lemma 2
    phi_len = len(sub_nodes)
    d_total = len(rules)
    norm_delta = sum(1 + len(r[4]) for r in rules)
    norm_rho2 = max([0] + [len(v[1]) + 1 for v in rho2.values()])
    q_bound = phi_len * (3 * len(states) + norm_rho2 + 2 * (d_total + 1) * (d_total + 1) + norm_delta + d_total) + len(prefix) + 2
    assert len(owner) <= q_bound, f"|P|={len(owner)} > bound {q_bound}"
    assert max_p + 1 <= 2 * phi_len + 2
    return p_init, owner, prio, trans, gamma_bot, len(owner), q_bound


def eval_pdg_on_slice(p_init, owner, prio, trans, max_height=4):
    # Reachable configurations truncated at max_height (stack len <= max_height)
    # Used strictly to verify Lemma 2 gadgets on exact finite-height sub-instances.
    start = (p_init, (BOT,))
    nodes = set()
    g_owner = {}
    g_prio = {}
    g_edges = {}
    stack = [start]
    nodes.add(start)
    while stack:
        p, st = stack.pop()
        g_owner[(p, st)] = owner[p]
        g_prio[(p, st)] = prio[p]
        succs = []
        for op, pd, sym in trans.get((p, st[0]), ()):
            if op == "rep":
                nst = (sym,) + st[1:]
            elif op == "push":
                nst = (sym,) + st
                if len(nst) > max_height:
                    continue
            else:
                nst = st[1:]
            assert nst[-1] == BOT and BOT not in nst[:-1]
            nv = (pd, nst)
            succs.append(nv)
            if nv not in nodes:
                nodes.add(nv)
                stack.append(nv)
        g_edges[(p, st)] = succs
    w0, w1 = zielonka(nodes, g_owner, g_prio, g_edges)
    return start in w0, nodes


def build_pds_slice(states, rules, rho1, rho2, max_height=3):
    # Exact reachable configuration slice for stack length <= max_height
    gamma_syms = sorted({r[2] for r in rules if r[2] != BOT}.union({s for r in rules for s in r[4] if s != BOT}))
    stacks = []
    for length in range(1, max_height + 1):
        for prod in itertools.product(gamma_syms, repeat=length - 1):
            stacks.append(prod + (BOT,))
    universe = [(q, st) for q in states for st in stacks]
    rel_map = {}
    for r in rules:
        alpha = r[0]
        rel_map.setdefault(alpha, set())
        for w in universe:
            nf = pds_apply_fwd(r, w)
            if nf is not None and len(nf[1]) <= max_height:
                rel_map[alpha].add((w, nf))
    prop_map = {}
    for p_name, pairs in rho1.items():
        prop_map[p_name] = {w for w in universe if (w[0], w[1][0]) in pairs}
    return universe, rel_map, prop_map, rho2


def test_lemma2_pdg_gadgets():
    # Subtest 2a: exact closed component of the FULL infinite PDS (max stack height 3;
    # every BOT-rule pushes 0, 1, or 2 symbols onto BOT, and every non-BOT rule replaces
    # top symbol with length 1 — so neither fwd nor bwd can ever escape height <= 3!).
    states = ["q0", "q1"]
    gamma_syms = ["A", "B"]
    rules = [
        ("a", "q0", BOT, "q0", ("A", BOT)),
        ("a", "q0", BOT, "q1", ("A", "B", BOT)),
        ("a", "q0", "A", "q1", ("B",)),
        ("a", "q0", "A", "q0", ("B",)),
        ("a", "q1", "A", "q0", ("B",)),
        ("a", "q1", "B", "q0", ("A",)),
        ("a", "q1", "B", "q1", ("A",)),
        ("a", "q1", BOT, "q0", ("B", BOT)),
        ("b", "q0", "A", "q0", ("B",)),
        ("b", "q1", "B", "q0", ("A",)),
        ("b", "q0", BOT, "q1", (BOT,)),
        ("b", "q1", BOT, "q0", ("A", "B", BOT)),
    ]
    rho1 = {
        "p": {("q0", BOT), ("q0", "A"), ("q1", "B")},
        "q": {("q1", BOT), ("q1", "A"), ("q0", "B")},
    }
    rho2 = {
        "o_bot": ("q0", (BOT,)),
        "o_ab": ("q1", ("A", "B", BOT)),
    }
    universe, rel_map, prop_map, nom_map = build_pds_slice(states, rules, rho1, rho2, max_height=3)
    for r in rules:
        for w in universe:
            nf = pds_apply_fwd(r, w)
            if nf is not None:
                assert len(nf[1]) <= 3, f"fwd rule {r} escaped universe from {w} -> {nf}"
            nb = pds_apply_bwd(r, w)
            if nb is not None:
                assert len(nb[1]) <= 3, f"bwd rule {r} escaped universe from {w} -> {nb}"

    huge = 2 ** 40
    formulas = [
        ("nom", "o_ab"),
        ("nnom", "o_bot"),
        ("atleast", 1, ("a", False), ("prop", "q")),
        ("atleast", 1, ("a", True), ("prop", "p")),
        ("allbut", 0, ("a", True), ("prop", "p")),
        ("atleast", huge, ("a", True), ("true",)),
        ("allbut", huge, ("b", False), ("false",)),
        ("mu", "x", ("or", ("nom", "o_ab"), ("atleast", 0, ("a", True), ("var", "x")))),
        ("nu", "y", ("mu", "x", ("or",
            ("and", ("prop", "p"), ("allbut", 0, ("a", False), ("var", "y"))),
            ("and", ("nnom", "o_bot"), ("atleast", 0, ("b", True), ("var", "x"))),
        ))),
        ("atleast", 1, ("a", True), ("mu", "x", ("or", ("nom", "o_bot"), ("atleast", 0, ("a", False), ("var", "x"))))),
    ]
    test_confs = [("q0", (BOT,)), ("q1", ("A", "B", BOT)), ("q0", ("A", BOT)), ("q1", ("B", BOT))]
    checked = 0
    for phi in formulas:
        expected = eval_tarski(universe, rel_map, prop_map, nom_map, phi)
        for c0 in test_confs:
            p_init, owner, prio, trans, gbot, p_cnt, q_bnd = build_normal_form_pdg(
                states, gamma_syms, rules, rho1, rho2, phi, c0
            )
            got, _ = eval_pdg_on_slice(p_init, owner, prio, trans, max_height=3)
            assert got == (c0 in expected), f"PDG mismatch phi={phi} c0={c0}: got={got}, exp={c0 in expected}"
            checked = checked + 1

    # Subtest 2b: verify push-len-0 (pure pop), push-len-2, push-len-3, and BOT-rules
    # on APP/FWD/REV gadgets directly against pds_apply_fwd and pds_apply_bwd!
    st2, gs2, r2, r1_2, r2_2 = make_test_pds()
    test_phi = ("and",
        ("atleast", 0, ("a", False), ("prop", "p")),
        ("atleast", 1, ("a", True), ("prop", "r")),
    )
    _, owner2, prio2, trans2, _, pc2, qb2 = build_normal_form_pdg(
        st2, gs2, r2, r1_2, r2_2, test_phi, ("q1", ("A", "B", BOT))
    )
    assert pc2 <= qb2

    def follow_det_gadget(start_state, start_stack, owner_d, trans_d):
        cur_p = start_state
        cur_st = start_stack
        steps = 0
        while cur_p not in (("WIN0",), ("WIN1",)) and cur_p[0] != "M":
            opts = trans_d.get((cur_p, cur_st[0]), ())
            assert len(opts) == 1, f"expected det step at {(cur_p, cur_st)}: {opts}"
            op, pd, sym = opts[0]
            if op == "rep":
                cur_st = (sym,) + cur_st[1:]
            elif op == "push":
                cur_st = (sym,) + cur_st
            else:
                cur_st = cur_st[1:]
            assert cur_st[-1] == BOT and BOT not in cur_st[:-1]
            cur_p = pd
            steps = steps + 1
            assert steps <= 20
        return (cur_p, cur_st)

    # Check every fwd rule gadget (sid 1) and rev rule gadget (sid 3) on multiple stacks!
    sample_stacks = [(BOT,), ("A", BOT), ("B", BOT), ("A", "B", BOT), ("B", "A", "B", BOT), ("A", "A", BOT)]
    # Find sids for atleast-a-fwd and atleast-a-inv
    sn2, _ = subformula_ids(test_phi)
    sid_fwd = [s for s, (f, _) in sn2.items() if f[0] == "atleast" and not f[2][1]][0]
    sid_inv = [s for s, (f, _) in sn2.items() if f[0] == "atleast" and f[2][1]][0]
    for q in st2:
        fwd_rules = [r for r in r2 if r[0] == "a" and r[1] == q]
        for r_idx, rule in enumerate(fwd_rules):
            for st in sample_stacks:
                app = ("APP", q, sid_fwd, r_idx)
                if app not in owner2:
                    continue
                res_p, res_st = follow_det_gadget(app, st, owner2, trans2)
                exp = pds_apply_fwd(rule, (q, st))
                if exp is None:
                    assert res_p == ("WIN1",), f"fwd miss mismatch {rule} at {(q, st)}: {res_p}"
                else:
                    assert res_p[0] == "M" and res_p[1] == exp[0] and res_st == exp[1]
                checked = checked + 1
        inv_rules = [r for r in r2 if r[0] == "a" and r[3] == q]
        for r_idx, rule in enumerate(inv_rules):
            for st in sample_stacks:
                app = ("APP", q, sid_inv, r_idx)
                if app not in owner2:
                    continue
                res_p, res_st = follow_det_gadget(app, st, owner2, trans2)
                exp = pds_apply_bwd(rule, (q, st))
                if exp is None:
                    assert res_p == ("WIN1",), f"inv miss mismatch {rule} at {(q, st)}: {res_p}"
                else:
                    assert res_p[0] == "M" and res_p[1] == exp[0] and res_st == exp[1]
                checked = checked + 1
    return checked


# ---------- Lemma 3 Walukiewicz Finite Summary Game G_hat ----------

def solve_walukiewicz(p_list, g_bot, trans, owner, prio, p_init):
    # Priorities in {0..d-1}
    d = max(prio.values()) + 1
    all_subsets = []
    for mask in range(len(p_list) + 1):
        for comb in itertools.combinations(p_list, mask):
            all_subsets.append(frozenset(comb))
    # T = tuple of d frozensets
    all_T = list(itertools.product(all_subsets, repeat=d))
    S_bot = tuple(frozenset() for _ in range(d))

    win0 = ("W0",)
    win1 = ("W1",)
    nodes = set()
    h_owner = {}
    h_prio = {}
    h_edges = {}

    def add(v, ow, pr):
        if v not in nodes:
            nodes.add(v)
            h_owner[v] = ow
            h_prio[v] = pr
            h_edges[v] = []

    add(win0, 0, 0)
    h_edges[win0].append(win0)
    add(win1, 1, 1)
    h_edges[win1].append(win1)

    start = ("M", p_init, BOT, S_bot, prio[p_init])
    queue = [start]
    add(start, owner[p_init], prio[p_init])
    idx = 0
    while idx < len(queue):
        v = queue[idx]
        idx = idx + 1
        tag = v[0]
        if tag == "M":
            _, p, x, S, r = v
            rlist = trans.get((p, x), ())
            if not rlist:
                h_edges[v].append(win1 if owner[p] == 0 else win0)
            else:
                for op, pd, sym in rlist:
                    if op == "rep":
                        nxt = ("M", pd, sym, S, max(r, prio[pd]))
                        if nxt not in nodes:
                            add(nxt, owner[pd], prio[pd])
                            queue.append(nxt)
                        h_edges[v].append(nxt)
                    elif op == "pop":
                        h_edges[v].append(win0 if pd in S[r] else win1)
                    elif op == "push":
                        pv = ("P", p, pd, sym, x, S, r)
                        if pv not in nodes:
                            add(pv, 0, 0)
                            queue.append(pv)
                        h_edges[v].append(pv)
        elif tag == "P":
            _, p, pd, z, x, S, r = v
            for T in all_T:
                cv = ("C", pd, z, x, S, r, T)
                if cv not in nodes:
                    add(cv, 1, 0)
                    queue.append(cv)
                h_edges[v].append(cv)
        elif tag == "C":
            _, pd, z, x, S, r, T = v
            # Option (i): enter excursion on z
            ev = ("M", pd, z, T, prio[pd])
            if ev not in nodes:
                add(ev, owner[pd], prio[pd])
                queue.append(ev)
            h_edges[v].append(ev)
            # Option (ii): skip excursion
            for j in range(d):
                for q in T[j]:
                    rn = max(r, j, prio[q])
                    jv = ("J", q, x, S, rn, j)
                    if jv not in nodes:
                        add(jv, 1, j)
                        queue.append(jv)
                    h_edges[v].append(jv)
        elif tag == "J":
            _, q, x, S, rn, j = v
            nv = ("M", q, x, S, rn)
            if nv not in nodes:
                add(nv, owner[q], prio[q])
                queue.append(nv)
            h_edges[v].append(nv)

    w0, w1 = zielonka(nodes, h_owner, h_prio, h_edges)
    return start in w0, len(nodes)


def test_lemma3_walukiewicz():
    # Suite of UNBOUNDED-STACK 3-type pushdown parity games with exact known winners!
    # |P| = 2 or 3, d = 2 (priorities 0, 1) -> |T| = 16 (or 64), reachable graph tiny!
    cases = []

    # Case 1: P0 must push A twice (unlimited) then pop back to p1 (prio 0 loop) -> P0 WINS
    cases.append((
        "push_pop_win0",
        ["p0", "p1"], ["A"],
        {"p0": 0, "p1": 0}, {"p0": 1, "p1": 0},
        {
            ("p0", BOT): [("push", "p0", "A")],
            ("p0", "A"): [("push", "p0", "A"), ("pop", "p1", None)],
            ("p1", "A"): [("pop", "p1", None)],
            ("p1", BOT): [("rep", "p1", BOT)],
        },
        "p0", True
    ))

    # Case 2: Unbounded push-pop where pushing visits prio 1 (odd) and popping returns to prio 0;
    # P1 controls p0 and forces infinite push-pop -> limsup = 1 (odd) -> P1 WINS!
    cases.append((
        "infinite_odd_excursion_win1",
        ["p0", "p1"], ["A"],
        {"p0": 1, "p1": 0}, {"p0": 0, "p1": 1},
        {
            ("p0", BOT): [("push", "p1", "A")],
            ("p0", "A"): [("push", "p1", "A")],
            ("p1", "A"): [("pop", "p0", None)],
        },
        "p0", False
    ))

    # Case 3: P0 enters infinite excursion with NO pop (T = (empty, empty));
    # inside excursion, prio 0 loops forever -> P0 WINS!
    cases.append((
        "no_pop_even_loop_win0",
        ["p0", "p1"], ["A"],
        {"p0": 0, "p1": 0}, {"p0": 1, "p1": 0},
        {
            ("p0", BOT): [("push", "p1", "A")],
            ("p1", "A"): [("push", "p1", "A")],
        },
        "p0", True
    ))

    # Case 4a: (p0, BOT) pushes A -> (p1, A BOT) (prio 1), which MUST pop back to (p0, BOT) -> limsup 1 -> P1 WINS!
    cases.append((
        "forced_odd_loop_at_bot_win1",
        ["p0", "p1"], ["A"],
        {"p0": 0, "p1": 0}, {"p0": 0, "p1": 1},
        {
            ("p0", BOT): [("push", "p1", "A")],
            ("p1", "A"): [("pop", "p0", None)],
            ("p0", "A"): [("push", "p1", "A"), ("rep", "p0", "A")],
        },
        "p0", False
    ))

    # Case 4b: (p0, BOT) pushes A -> (p0, A BOT), where P0 chooses ("rep", "p0", "A") (prio 0 loop) -> P0 WINS!
    cases.append((
        "optional_odd_excursion_win0",
        ["p0", "p1"], ["A"],
        {"p0": 0, "p1": 0}, {"p0": 0, "p1": 1},
        {
            ("p0", BOT): [("push", "p0", "A")],
            ("p1", "A"): [("pop", "p0", None)],
            ("p0", "A"): [("push", "p1", "A"), ("rep", "p0", "A")],
        },
        "p0", True
    ))

    # Case 5: Context-free parity win: P1 forces push A (leaving p0), inside A P0 MUST pop at p1 (odd)
    # Wait: test d = 3 (priorities 0, 1, 2) with |P| = 2 (|T| = 64)!
    # p0 (P0, prio 0) pushes A -> p1 (prio 1), p1 pops -> p0; OR p0 replaces with p0?
    # Make p0 (P1, prio 1) push A -> p1 (prio 2); p1 pops -> p0.
    # Because excursion sees max prio 2 (even!), limsup is 2 -> P0 WINS!
    # (Tests that max(r, j) carries prio 2 across the skip jump, NOT swallowed by prio 1!)
    cases.append((
        "d3_even_max_excursion_win0",
        ["p0", "p1"], ["A"],
        {"p0": 1, "p1": 0}, {"p0": 1, "p1": 2},
        {
            ("p0", BOT): [("push", "p1", "A")],
            ("p0", "A"): [("push", "p1", "A")],
            ("p1", "A"): [("pop", "p0", None)],
        },
        "p0", True
    ))

    # Case 6: d = 3, P0 pushes A -> p0 (prio 0), p0 can pop -> p1 (prio 2) or push A -> p0.
    # Only way to win is to stay pushing forever? No, p0 has prio 0 (even) so staying pushing wins!
    # Change p0 to prio 1 (odd), p1 to prio 2 (even): p0 (P0) can push A to p0 (must pop later to get prio 2!)
    # Check: if p0 pushes A infinitely, limsup = 1 (odd, P1 wins!). If p0 pops A -> p1, on BOT p1 has no move -> P1 wins!
    # Add ("p1", "A"): [("pop", "p1", None)] and ("p1", BOT): [("rep", "p0", BOT)] -> P0 wins by hitting p1 i.o. (Wait: from BOT push A, pop to p1, BOT->p0 repeats prio 2!).
    cases.append((
        "d3_must_pop_for_p2_win0",
        ["p0", "p1"], ["A"],
        {"p0": 0, "p1": 0}, {"p0": 1, "p1": 2},
        {
            ("p0", BOT): [("push", "p0", "A")],
            ("p0", "A"): [("push", "p0", "A"), ("pop", "p1", None)],
            ("p1", "A"): [("pop", "p1", None)],
            ("p1", BOT): [("rep", "p0", BOT)],
        },
        "p0", True
    ))

    # Case 7: d = 3, same as Case 6 except on ("p1", "A"), P1 controls p1 and can push A back to p0 (or pop to p1).
    # Wait: p0 (P0) can just pop immediately at p0 -> p1 (prio 2), then p1 (P1) pushes A to p0 (prio 1),
    # p0 pops -> p1 (prio 2), so p1 (prio 2) is STILL visited infinitely often -> P0 WINS!
    # To make P1 win: on ("p0", BOT), P1 pushes A to p1 (prio 1); p1 must pop to p0 (prio 0) -> wait prio 1 wins!
    cases.append((
        "d3_p1_pushes_still_win0",
        ["p0", "p1"], ["A"],
        {"p0": 0, "p1": 1}, {"p0": 1, "p1": 2},
        {
            ("p0", BOT): [("push", "p0", "A")],
            ("p0", "A"): [("pop", "p1", None)],
            ("p1", "A"): [("push", "p0", "A"), ("pop", "p1", None)],
            ("p1", BOT): [("rep", "p0", BOT)],
        },
        "p0", True
    ))

    # Case 8: d = 3, P0 pushes p1 (prio 2) before popping to p0 (prio 1) -> limsup = 2 -> P0 WINS!
    cases.append((
        "d3_push_hits_p2_win0",
        ["p0", "p1"], ["A"],
        {"p0": 0, "p1": 1}, {"p0": 1, "p1": 2},
        {
            ("p0", BOT): [("push", "p0", "A")],
            ("p0", "A"): [("push", "p1", "A"), ("pop", "p0", None)],
            ("p1", "A"): [("pop", "p0", None)],
        },
        "p0", True
    ))

    # Case 8b: d = 3, P1 controls p0 (prio 1) and can push to p0 (prio 1) or p1 (prio 2);
    # P1 always pushes p0 (never visits prio 2) -> limsup = 1 (odd) -> P1 WINS!
    cases.append((
        "d3_p1_avoids_p2_win1",
        ["p0", "p1"], ["A"],
        {"p0": 1, "p1": 0}, {"p0": 1, "p1": 2},
        {
            ("p0", BOT): [("push", "p0", "A")],
            ("p0", "A"): [("push", "p0", "A"), ("push", "p1", "A")],
            ("p1", "A"): [("pop", "p0", None)],
        },
        "p0", False
    ))

    # Case 8c: d = 3, P0 controls p0 (prio 0), P1 controls p1 (prio 2);
    # on BOT P0 pushes A to p0; on A P0 must pop to p1 (prio 2) OR push A to p0;
    # wait: make p0 prio 1, p1 prio 2, p1 on A pushes A to p0; on BOT p1 goes to dead-end (so P1 cannot stay at BOT!)
    cases.append((
        "d3_bot_dead_after_pop_win1",
        ["p0", "p1"], ["A"],
        {"p0": 0, "p1": 0}, {"p0": 1, "p1": 2},
        {
            ("p0", BOT): [("push", "p0", "A")],
            ("p0", "A"): [("push", "p0", "A"), ("pop", "p1", None)],
            ("p1", "A"): [("pop", "p1", None)],
        },
        "p0", False
    ))

    # Case 9: Make p1 prio 1 (odd), p0 prio 0 (even) -> P1 forces push A -> p1 (prio 1) -> pops to p0 -> P1 WINS!
    cases.append((
        "d2_p1_odd_excursion_win1",
        ["p0", "p1"], ["A"],
        {"p0": 1, "p1": 0}, {"p0": 0, "p1": 1},
        {
            ("p0", BOT): [("push", "p1", "A")],
            ("p0", "A"): [("push", "p1", "A"), ("rep", "p0", "A")],
            ("p1", "A"): [("pop", "p0", None)],
        },
        "p0", False
    ))

    # Case 10: Deep excursion trap — p0 (P0, prio 0) pushes A to p1 (prio 1), p1 pops to p0;
    # p0 on A can push B (no pop for B, loops in p2 prio 2 -> even? No, prio 1 odd!).
    # Test |P|=3, d=2 (|T|=64, no pop on B, loops in p2 prio 0 even -> P0 WINS by entering no-pop loop!)
    cases.append((
        "p3_d2_infinite_excursion_win0",
        ["p0", "p1", "p2"], ["A"],
        {"p0": 0, "p1": 0, "p2": 0}, {"p0": 1, "p1": 1, "p2": 0},
        {
            ("p0", BOT): [("push", "p1", "A")],
            ("p1", "A"): [("push", "p2", "A")],
            ("p2", "A"): [("rep", "p2", "A")],
        },
        "p0", True
    ))

    checked = 0
    for name, p_list, g_syms, owner, prio, trans, p_init, expected in cases:
        got, vcount = solve_walukiewicz(p_list, tuple(g_syms) + (BOT,), trans, owner, prio, p_init)
        assert got == expected, f"Walukiewicz failed on {name}: got {got}, expected {expected}"
        checked = checked + 1
    return checked


def test_zielonka_recurrence():
    # T(n, d) <= binom(n + d, d) <= (n + 1)^d for all n, d >= 0
    dp = [[1 for _ in range(13)] for _ in range(13)]
    for n in range(1, 13):
        for d in range(1, 13):
            dp[n][d] = dp[n][d - 1] + dp[n - 1][d]
            pow_val = 1
            for _ in range(d):
                pow_val = pow_val * (n + 1)
            assert dp[n][d] <= pow_val
    return 12 * 12


def test_up_co_up_closure():
    # Exact witness count verification for intersection and union of L1, L2 in UP cap coUP
    # Each state is (in_L1, in_L2) in {False, True}^2; unambiguous witnesses have count 1 iff true else 0.
    for in1 in (False, True):
        for in2 in (False, True):
            w1_pos = [0] if in1 else []
            w1_neg = [] if in1 else [0]
            w2_pos = [0] if in2 else []
            w2_neg = [] if in2 else [0]
            # Intersection: pair (u1, u2)
            wit_and = [(u1, u2) for u1 in w1_pos for u2 in w2_pos]
            assert len(wit_and) == (1 if (in1 and in2) else 0)
            # Complement of intersection = union of complements:
            wit_nand = [(1, v1) for v1 in w1_neg] + [(2, u1, v2) for u1 in w1_pos for v2 in w2_neg]
            assert len(wit_nand) == (1 if (not (in1 and in2)) else 0)
            # Union: (1, u1) or (2, v1, u2)
            wit_or = [(1, u1) for u1 in w1_pos] + [(2, v1, u2) for v1 in w1_neg for u2 in w2_pos]
            assert len(wit_or) == (1 if (in1 or in2) else 0)
            # Complement of union = intersection of complements:
            wit_nor = [(v1, v2) for v1 in w1_neg for v2 in w2_neg]
            assert len(wit_nor) == (1 if (not (in1 or in2)) else 0)
    return 4


def main():
    script_path = os.path.abspath(__file__)
    nodes = ast_self_audit(script_path)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")

    c_l1 = test_lemma1_distinctness()
    print(f"LEMMA1_DISTINCTNESS_OK checks={c_l1}")

    c_fsmc = test_fsmc_suite()
    print(f"FSMC_SCAN_PARITY_OK formulas={c_fsmc}")

    c_l2 = test_lemma2_pdg_gadgets()
    print(f"LEMMA2_PDG_GADGETS_OK checks={c_l2}")

    c_l3 = test_lemma3_walukiewicz()
    print(f"LEMMA3_WALUKIEWICZ_OK cases={c_l3}")

    c_rec = test_zielonka_recurrence()
    print(f"ZIELONKA_RECURRENCE_OK pairs={c_rec}")

    c_up = test_up_co_up_closure()
    print(f"UP_COUP_CLOSURE_OK states={c_up}")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
