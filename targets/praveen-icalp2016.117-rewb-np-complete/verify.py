"""Zero-float exact verification for praveen-icalp2016.117-rewb-np-complete.

Verifies:
1. Exact Thompson epsilon-NFA state/transition bounds (|Q|<=2*size_top, |Delta|<=4*size_top).
2. Exact witness-tree builder + independent deterministic witness-tree verifier agrees
   with exact memoized REWB semantics across F_0, E_1, F_1, E_2, F_2, E_3, F_3 (incl.
   Def. 3.1 r_1/r_2/r_3, variable shadowing, nested stars, epsilon-loops, Boolean
   conditions, and the paper's Lemma 4.9 gadget G_1, e_1).
3. Witness node counts obey |W| <= 2*s*(7*s^2*n)^(i-1) for E_i and |W| <= (7*s^2*n)^i
   for F_i, plus exact algebraic check of the inductive step.
4. Direct 3-SAT -> E_1 reduction agrees with brute-force satisfiability on corner
   cases and 120 random formulas.
"""

import ast
import collections
import random


def ast_self_check(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"disallowed division node: {type(node).__name__}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex", "Decimal", "Fraction"}:
                raise AssertionError(f"disallowed call: {node.func.id}")
    print("AST_CLEAN_OK")


# --- REWB AST constructors ---
def Eps():
    return ("eps",)

def Lit(a):
    return ("lit", a)

def Cond(a, c):
    return ("cond", a, c)

def Alt(r1, r2):
    return ("alt", r1, r2)

def Cat(r1, r2):
    return ("cat", r1, r2)

def Star(r1):
    return ("star", r1)

def Bind(a, x, r1):
    return ("bind", a, x, r1)


# Boolean condition AST: ("eq", x), ("ne", x), ("and", c1, c2), ("or", c1, c2), ("not", c1)
def eval_cond(c, d, env):
    tag = c[0]
    if tag == "eq":
        return env[c[1]] == d
    if tag == "ne":
        return env[c[1]] != d
    if tag == "and":
        return eval_cond(c[1], d, env) and eval_cond(c[2], d, env)
    if tag == "or":
        return eval_cond(c[1], d, env) or eval_cond(c[2], d, env)
    if tag == "not":
        return not eval_cond(c[1], d, env)
    raise ValueError(c)


def rewb_size(r):
    tag = r[0]
    if tag in ("eps", "lit", "cond"):
        return 1
    if tag in ("alt", "cat"):
        return 1 + rewb_size(r[1]) + rewb_size(r[2])
    if tag in ("star", "bind"):
        return 1 + rewb_size(r[-1])
    raise ValueError(r)


def free_vars_cond(c):
    if c[0] in ("eq", "ne"):
        return {c[1]}
    if c[0] == "not":
        return free_vars_cond(c[1])
    return free_vars_cond(c[1]) | free_vars_cond(c[2])


def free_vars(r):
    tag = r[0]
    if tag in ("eps", "lit"):
        return set()
    if tag == "cond":
        return free_vars_cond(r[2])
    if tag in ("alt", "cat"):
        return free_vars(r[1]) | free_vars(r[2])
    if tag == "star":
        return free_vars(r[1])
    if tag == "bind":
        return free_vars(r[3]) - {r[2]}
    raise ValueError(r)


def in_F(r, i):
    if i == 0:
        tag = r[0]
        if tag in ("eps", "lit", "cond"):
            return True
        if tag in ("alt", "cat"):
            return in_F(r[1], 0) and in_F(r[2], 0)
        if tag == "star":
            return in_F(r[1], 0)
        return False
    if in_E(r, i):
        return True
    if r[0] in ("alt", "cat"):
        return in_F(r[1], i) and in_F(r[2], i)
    if r[0] == "star":
        return in_F(r[1], i)
    return False


def in_E(r, i):
    assert i >= 1
    if in_F(r, i - 1):
        return True
    if r[0] in ("alt", "cat"):
        return in_E(r[1], i) and in_E(r[2], i)
    if r[0] == "bind":
        return in_E(r[3], i)
    return False


def top_level_size(r, i):
    if i == 0:
        if r[0] in ("eps", "lit", "cond"):
            return 1
    else:
        if in_E(r, i):
            return 1
    if r[0] in ("alt", "cat"):
        return 1 + top_level_size(r[1], i) + top_level_size(r[2], i)
    if r[0] == "star":
        return 1 + top_level_size(r[1], i)
    raise ValueError(r)


# --- Thompson epsilon-NFA over top-level atoms of F_i ---
def build_thompson(r, i):
    """Return (num_states, q0, q_acc, trans) where trans = [(q, label_or_None, q')]."""
    nxt = 0
    trans = []

    def fresh():
        nonlocal nxt
        q = nxt
        nxt += 1
        return q

    def rec(node):
        is_atom = (node[0] in ("eps", "lit", "cond")) if i == 0 else in_E(node, i)
        if is_atom:
            s = fresh()
            t = fresh()
            if node[0] == "eps" and i == 0:
                trans.append((s, None, t))
            else:
                trans.append((s, node, t))
            return s, t
        if node[0] == "alt":
            s1, t1 = rec(node[1])
            s2, t2 = rec(node[2])
            s = fresh()
            t = fresh()
            trans.append((s, None, s1))
            trans.append((s, None, s2))
            trans.append((t1, None, t))
            trans.append((t2, None, t))
            return s, t
        if node[0] == "cat":
            s1, t1 = rec(node[1])
            s2, t2 = rec(node[2])
            trans.append((t1, None, s2))
            return s1, t2
        if node[0] == "star":
            s1, t1 = rec(node[1])
            s = fresh()
            t = fresh()
            trans.append((s, None, s1))
            trans.append((s, None, t))
            trans.append((t1, None, s1))
            trans.append((t1, None, t))
            return s, t
        raise ValueError(node)

    q0, q_acc = rec(r)
    st = top_level_size(r, i)
    assert q0 != q_acc
    assert nxt <= 2 * st
    assert len(trans) <= 4 * st
    return nxt, q0, q_acc, trans


# --- Exact ground-truth REWB evaluation (fixed-point over pairs (u, v) for star) ---
def eval_all_pairs(r, n_verts, edges, env):
    """Return set of (u, v) connected by a data path in L(r, env)."""
    tag = r[0]
    if tag == "eps":
        return {(v, v) for v in range(n_verts)}
    if tag == "lit":
        a = r[1]
        return {(u, v) for (u, lbl, _, v) in edges if lbl == a}
    if tag == "cond":
        a, c = r[1], r[2]
        return {(u, v) for (u, lbl, d, v) in edges if lbl == a and eval_cond(c, d, env)}
    if tag == "alt":
        return eval_all_pairs(r[1], n_verts, edges, env) | eval_all_pairs(r[2], n_verts, edges, env)
    if tag == "cat":
        p1 = eval_all_pairs(r[1], n_verts, edges, env)
        p2 = eval_all_pairs(r[2], n_verts, edges, env)
        by_mid = collections.defaultdict(list)
        for u, w in p1:
            by_mid[w].append(u)
        res = set()
        for w, v in p2:
            for u in by_mid[w]:
                res.add((u, v))
        return res
    if tag == "star":
        step = eval_all_pairs(r[1], n_verts, edges, env)
        adj = collections.defaultdict(list)
        for u, v in step:
            adj[u].append(v)
        res = set()
        for s in range(n_verts):
            seen = {s}
            q = collections.deque([s])
            while q:
                cur = q.popleft()
                res.add((s, cur))
                for w in adj[cur]:
                    if w not in seen:
                        seen.add(w)
                        q.append(w)
        return res
    if tag == "bind":
        a, x, body = r[1], r[2], r[3]
        res = set()
        for (u, lbl, d, w) in edges:
            if lbl == a:
                nenv = dict(env)
                nenv[x] = d
                bp = eval_all_pairs(body, n_verts, edges, nenv)
                for (w2, v) in bp:
                    if w2 == w:
                        res.add((u, v))
        return res
    raise ValueError(r)


def f0_reachable(f0, n_verts, edges, env, u, v):
    """Deterministic BFS on H(f0, G, env) as in Corollary 1."""
    assert in_F(f0, 0)
    nq, q0, q_acc, trans = build_thompson(f0, 0)
    adj_eps = collections.defaultdict(list)
    adj_atom = collections.defaultdict(list)
    for qa, lbl, qb in trans:
        if lbl is None:
            adj_eps[qa].append(qb)
        else:
            adj_atom[qa].append((lbl, qb))
    edge_by_src = collections.defaultdict(list)
    for src, a, d, dst in edges:
        edge_by_src[src].append((a, d, dst))
    seen = {(q0, u)}
    q = collections.deque([(q0, u)])
    while q:
        cq, cp = q.popleft()
        if cq == q_acc and cp == v:
            return True
        for nq_next in adj_eps[cq]:
            st = (nq_next, cp)
            if st not in seen:
                seen.add(st)
                q.append(st)
        for atom, nq_next in adj_atom[cq]:
            for a, d, dst in edge_by_src[cp]:
                if atom[0] == "lit" and a == atom[1]:
                    st = (nq_next, dst)
                    if st not in seen:
                        seen.add(st)
                        q.append(st)
                elif atom[0] == "cond" and a == atom[1] and eval_cond(atom[2], d, env):
                    st = (nq_next, dst)
                    if st not in seen:
                        seen.add(st)
                        q.append(st)
    return False


# --- Witness-tree builder and independent deterministic verifier ---

def build_witness_F(r, i, n_verts, edges, env, u, v):
    assert in_F(r, i)
    if i == 0:
        if f0_reachable(r, n_verts, edges, env, u, v):
            return ("F0", u, v)
        return None
    nq, q0, q_acc, trans = build_thompson(r, i)
    # Build product graph H(r, G, env) and find shortest simple path
    adj = collections.defaultdict(list)
    cache = {}
    for qa, lbl, qb in trans:
        if lbl is None:
            for p in range(n_verts):
                adj[(qa, p)].append((None, (qb, p), None))
        else:
            if id(lbl) not in cache:
                pairs = {}
                for p1 in range(n_verts):
                    for p2 in range(n_verts):
                        w_sub = build_witness_E(lbl, i, n_verts, edges, env, p1, p2)
                        if w_sub is not None:
                            pairs[(p1, p2)] = w_sub
                cache[id(lbl)] = pairs
            for (p1, p2), w_sub in cache[id(lbl)].items():
                adj[(qa, p1)].append((lbl, (qb, p2), w_sub))
    start = (q0, u)
    goal = (q_acc, v)
    prev = {start: None}
    q = collections.deque([start])
    found = False
    while q:
        cur = q.popleft()
        if cur == goal:
            found = True
            break
        for lbl, nxt, w_sub in adj[cur]:
            if nxt not in prev:
                prev[nxt] = (cur, lbl, w_sub)
                q.append(nxt)
    if not found:
        return None
    seq = []
    cur = goal
    while prev[cur] is not None:
        par, lbl, w_sub = prev[cur]
        seq.append((par, lbl, cur, w_sub))
        cur = par
    seq.reverse()
    assert 1 <= len(seq) <= 2 * rewb_size(r) * n_verts - 1
    return ("F", u, v, seq)


def build_witness_E(r, i, n_verts, edges, env, u, v):
    assert i >= 1 and in_E(r, i)
    if in_F(r, i - 1):
        w_sub = build_witness_F(r, i - 1, n_verts, edges, env, u, v)
        if w_sub is None:
            return None
        return ("wrap", u, v, w_sub)
    tag = r[0]
    if tag == "alt":
        w1 = build_witness_E(r[1], i, n_verts, edges, env, u, v)
        w2 = build_witness_E(r[2], i, n_verts, edges, env, u, v)
        if w1 is None and w2 is None:
            return None
        if w2 is None or (w1 is not None and witness_size(w1) <= witness_size(w2)):
            return ("or", 1, u, v, w1)
        return ("or", 2, u, v, w2)
    if tag == "cat":
        best = None
        for mid in range(n_verts):
            w1 = build_witness_E(r[1], i, n_verts, edges, env, u, mid)
            if w1 is None:
                continue
            w2 = build_witness_E(r[2], i, n_verts, edges, env, mid, v)
            if w2 is None:
                continue
            cand = ("cat", mid, u, v, w1, w2)
            if best is None or witness_size(cand) < witness_size(best):
                best = cand
        return best
    if tag == "bind":
        a, x, body = r[1], r[2], r[3]
        best = None
        for e_idx, (src, lbl, d, dst) in enumerate(edges):
            if src == u and lbl == a:
                nenv = dict(env)
                nenv[x] = d
                w1 = build_witness_E(body, i, n_verts, edges, nenv, dst, v)
                if w1 is not None:
                    cand = ("bind", e_idx, u, v, w1)
                    if best is None or witness_size(cand) < witness_size(best):
                        best = cand
        return best
    raise ValueError(r)


def witness_size(w):
    tag = w[0]
    if tag == "F0":
        return 1
    if tag == "wrap":
        return 1 + witness_size(w[3])
    if tag == "or":
        return 1 + witness_size(w[4])
    if tag == "cat":
        return 1 + witness_size(w[4]) + witness_size(w[5])
    if tag == "bind":
        return 1 + witness_size(w[4])
    if tag == "F":
        seq = w[3]
        total = 1
        for _, lbl, _, w_sub in seq:
            total += 1
            if lbl is not None:
                total += witness_size(w_sub)
        return total
    raise ValueError(w)


def verify_witness_F(r, i, n_verts, edges, env, u, v, w):
    if i == 0:
        return w == ("F0", u, v) and f0_reachable(r, n_verts, edges, env, u, v)
    if w[0] != "F" or w[1] != u or w[2] != v:
        return False
    seq = w[3]
    if not (1 <= len(seq) <= 2 * rewb_size(r) * n_verts - 1):
        return False
    _, q0, q_acc, trans = build_thompson(r, i)
    trans_set = set(trans)
    cur = (q0, u)
    for par, lbl, nxt, w_sub in seq:
        if par != cur:
            return False
        qa, pa = par
        qb, pb = nxt
        if (qa, lbl, qb) not in trans_set:
            return False
        if lbl is None:
            if pa != pb or w_sub is not None:
                return False
        else:
            if not verify_witness_E(lbl, i, n_verts, edges, env, pa, pb, w_sub):
                return False
        cur = nxt
    return cur == (q_acc, v)


def verify_witness_E(r, i, n_verts, edges, env, u, v, w):
    if in_F(r, i - 1):
        return w[0] == "wrap" and w[1] == u and w[2] == v and verify_witness_F(r, i - 1, n_verts, edges, env, u, v, w[3])
    tag = r[0]
    if tag == "alt":
        if w[0] != "or" or w[2] != u or w[3] != v or w[1] not in (1, 2):
            return False
        return verify_witness_E(r[w[1]], i, n_verts, edges, env, u, v, w[4])
    if tag == "cat":
        if w[0] != "cat" or w[2] != u or w[3] != v:
            return False
        mid = w[1]
        if not (0 <= mid < n_verts):
            return False
        return (
            verify_witness_E(r[1], i, n_verts, edges, env, u, mid, w[4])
            and verify_witness_E(r[2], i, n_verts, edges, env, mid, v, w[5])
        )
    if tag == "bind":
        if w[0] != "bind" or w[2] != u or w[3] != v:
            return False
        e_idx = w[1]
        if not (0 <= e_idx < len(edges)):
            return False
        src, lbl, d, dst = edges[e_idx]
        if src != u or lbl != r[1]:
            return False
        nenv = dict(env)
        nenv[r[2]] = d
        return verify_witness_E(r[3], i, n_verts, edges, nenv, dst, v, w[4])
    return False


def bound_F(s, n, i):
    return (7 * s * s * n) ** i


def bound_E(s, n, i):
    return 2 * s * ((7 * s * s * n) ** (i - 1))


def verify_algebraic_bounds():
    checked = 0
    for i in range(1, 6):
        for s in range(1, 10):
            for n in range(1, 10):
                base = (7 * s * s * n) ** (i - 1)
                # E_i step bound: s + base <= 2 * s * base
                assert s + base <= bound_E(s, n, i)
                # F_i step bound: 1 + 2*s*n*(1 + bound_E(s, n, i)) <= bound_F(s, n, i)
                assert 1 + 2 * s * n * (1 + bound_E(s, n, i)) <= bound_F(s, n, i)
                checked += 1
    print(f"ALGEBRAIC_BOUNDS_OK checks={checked}")


def verify_witness_suite():
    # Def 3.1 expressions r_1 in F_1, r_2 in F_2, r_3 in F_3
    r1 = Star(Bind("a1", "x1", Cond("b1", ("eq", "x1"))))
    r2 = Star(Bind("a2", "x2", Cat(r1, Cond("b2", ("eq", "x2")))))
    r3 = Star(Bind("a3", "x3", Cat(r2, Cond("b3", ("eq", "x3")))))

    # Variable shadowing test in E_1: a down x ( (b down x (c[x=])) . d[x=] )
    # Outer x must survive after inner binding closes!
    shadow_e1 = Bind("a", "x", Cat(Bind("b", "x", Cond("c", ("eq", "x"))), Cond("d", ("eq", "x"))))

    # Nested stars + Boolean conditions in F_2
    nested_f2 = Star(Cat(Bind("a", "x", Star(Bind("b", "y", Cond("c", ("and", ("eq", "x"), ("ne", "y")))))), Eps()))

    # Lemma 4.9 universal gadget G_1, e_1 for PR = [1, 2]
    e0 = Alt(Lit("t"), Cond("skip", ("and", ("eq", "x1"), ("ne", "x1"))))
    e1_gad = Star(Cat(Lit("b1"), Cat(Bind("a1", "x1", Cat(e0, Cond("a1", ("eq", "x1")))), Lit("c1"))))

    # Build graph G_1 for PR=[1,2]: 0 --b1--> 1 --a1,1--> 2 --t--> 3 --a1,1--> 4 --c1--> 5 --b1--> ...
    g1_edges = [
        (0, "b1", 0, 1),
        (1, "a1", 1, 2),
        (2, "t", 0, 3),
        (3, "a1", 1, 4),
        (4, "c1", 0, 5),
        (5, "b1", 0, 6),
        (6, "a1", 2, 7),
        (7, "t", 0, 8),
        (8, "a1", 2, 9),
        (9, "c1", 0, 10),
    ]
    g1_edges_fail = [e for e in g1_edges if not (e[0] == 7 and e[1] == "t")]

    # Shadow graphs: YES has a:7, b:9, c:9, d:7; NO has a:7, b:9, c:9, d:9 (tests outer x=7 not overwritten by 9!)
    shadow_yes = [(0, "a", 7, 1), (1, "b", 9, 2), (2, "c", 9, 3), (3, "d", 7, 4)]
    shadow_no = [(0, "a", 7, 1), (1, "b", 9, 2), (2, "c", 9, 3), (3, "d", 9, 4)]

    # Graph for r_3: nested matched data values
    r3_yes = [
        (0, "a3", 10, 1),
        (1, "a2", 20, 2),
        (2, "a1", 30, 3), (3, "b1", 30, 4),
        (4, "b2", 20, 5),
        (5, "b3", 10, 0),
    ]
    r3_no = [
        (0, "a3", 10, 1),
        (1, "a2", 20, 2),
        (2, "a1", 30, 3), (3, "b1", 30, 4),
        (4, "b2", 20, 5),
        (5, "b3", 99, 6),
    ]

    cases = [
        ("F0_eps", Eps(), 0, 2, [], {}, 0, 0, True),
        ("F0_eps_no", Eps(), 0, 2, [], {}, 0, 1, False),
        ("r1_yes", r1, 1, 3, [(0, "a1", 5, 1), (1, "b1", 5, 2), (2, "a1", 6, 1)], {}, 0, 2, True),
        ("r1_no", r1, 1, 3, [(0, "a1", 5, 1), (1, "b1", 6, 2)], {}, 0, 2, False),
        ("r2_yes", r2, 2, 4, [(0, "a2", 1, 1), (1, "a1", 2, 2), (2, "b1", 2, 3), (3, "b2", 1, 0)], {}, 0, 0, True),
        ("r2_yes2", r2, 2, 4, [(0, "a2", 1, 1), (1, "a1", 2, 2), (2, "b1", 2, 1), (1, "b2", 1, 3)], {}, 0, 3, True),
        ("r2_no", r2, 2, 4, [(0, "a2", 1, 1), (1, "a1", 2, 2), (2, "b1", 3, 1), (1, "b2", 9, 3)], {}, 0, 3, False),
        ("r3_yes", r3, 3, 6, r3_yes, {}, 0, 0, True),
        ("r3_no", r3, 3, 6, r3_no, {}, 0, 6, False),
        ("shadow_yes", shadow_e1, 1, 5, shadow_yes, {}, 0, 4, True),
        ("shadow_no", shadow_e1, 1, 5, shadow_no, {}, 0, 4, False),
        ("nested_f2_yes", nested_f2, 2, 3, [(0, "a", 1, 1), (1, "b", 2, 2), (2, "c", 1, 1), (1, "b", 1, 2)], {}, 0, 1, True),
        ("nested_f2_no", nested_f2, 2, 3, [(0, "a", 1, 1), (1, "b", 2, 2), (2, "c", 2, 0)], {}, 0, 2, False),
        ("gad_yes", e1_gad, 1, 11, g1_edges, {}, 0, 10, True),
        ("gad_no", e1_gad, 1, 11, g1_edges_fail, {}, 0, 10, False),
        ("free_var_yes", Cond("a", ("and", ("eq", "z"), ("ne", "w"))), 0, 2, [(0, "a", 4, 1)], {"z": 4, "w": 5}, 0, 1, True),
        ("free_var_no", Cond("a", ("and", ("eq", "z"), ("ne", "w"))), 0, 2, [(0, "a", 4, 1)], {"z": 4, "w": 4}, 0, 1, False),
        ("e1_cat_loop", Cat(r1, Bind("a1", "x", Cond("b1", ("eq", "x")))), 2, 3, [(0, "a1", 1, 1), (1, "b1", 1, 2)], {}, 0, 2, True),
    ]

    checked = 0
    for name, expr, lvl, n_v, edges, env, u, v, expected in cases:
        assert in_F(expr, lvl), f"{name} not in F_{lvl}"
        pairs = eval_all_pairs(expr, n_v, edges, env)
        truth = (u, v) in pairs
        assert truth == expected, f"{name}: expected {expected}, got {truth}"
        w = build_witness_F(expr, lvl, n_v, edges, env, u, v)
        if expected:
            assert w is not None, f"{name}: missing witness"
            assert verify_witness_F(expr, lvl, n_v, edges, env, u, v, w), f"{name}: witness rejected"
            s = rewb_size(expr)
            assert witness_size(w) <= bound_F(s, n_v, lvl), f"{name}: size {witness_size(w)} > {bound_F(s, n_v, lvl)}"
        else:
            assert w is None, f"{name}: spurious witness"
        if lvl >= 1 and in_E(expr, lvl):
            we = build_witness_E(expr, lvl, n_v, edges, env, u, v)
            if expected:
                assert we is not None and verify_witness_E(expr, lvl, n_v, edges, env, u, v, we)
                s = rewb_size(expr)
                assert witness_size(we) <= bound_E(s, n_v, lvl)
            else:
                assert we is None
        checked += 1

    # Randomized small graphs for E_1, F_1, E_2, F_2
    rng = random.Random(20261224)
    for trial in range(40):
        n_v = rng.choice([2, 3])
        edges = []
        for _ in range(rng.randint(2, 7)):
            edges.append((rng.randrange(n_v), rng.choice(["a1", "b1", "a2", "b2"]), rng.choice([1, 2]), rng.randrange(n_v)))
        for lvl, expr in [(1, r1), (2, r2)]:
            pairs = eval_all_pairs(expr, n_v, edges, {})
            u = rng.randrange(n_v)
            v = rng.randrange(n_v)
            truth = (u, v) in pairs
            w = build_witness_F(expr, lvl, n_v, edges, {}, u, v)
            assert (w is not None) == truth
            if truth:
                assert verify_witness_F(expr, lvl, n_v, edges, {}, u, v, w)
                s = rewb_size(expr)
                assert witness_size(w) <= bound_F(s, n_v, lvl)
            checked += 1

    print(f"WITNESS_SUITE_OK checks={checked}")


# --- Direct 3-SAT -> E_1 reduction check ---
def sat_3sat(n_vars, clauses):
    for bits in range(1 << n_vars):
        if all(any((((bits >> v) & 1) == (1 if pos else 0)) for v, pos in cl) for cl in clauses):
            return True
    return False


def reduce_3sat_to_e1(n_vars, clauses):
    for cl in clauses:
        if not cl:
            return 2, [], Eps(), 0, 1
    if n_vars == 0 and not clauses:
        return 1, [], Eps(), 0, 0
    m_cls = len(clauses)
    n_v = n_vars + m_cls + 1
    edges = []
    for a in range(n_vars):
        edges.append((a, "t", 0, a + 1))
        edges.append((a, "t", 1, a + 1))
    seen_e = set()
    clause_exprs = []
    for r, cl in enumerate(clauses):
        w0 = n_vars + r
        w1 = n_vars + r + 1
        vars_in_cl = sorted({v for v, _ in cl})
        for v, pos in cl:
            e = (w0, f"c{v}", 1 if pos else 0, w1)
            if e not in seen_e:
                seen_e.add(e)
                edges.append(e)
        fr = Cond(f"c{vars_in_cl[0]}", ("eq", f"x{vars_in_cl[0]}"))
        for v in vars_in_cl[1:]:
            fr = Alt(fr, Cond(f"c{v}", ("eq", f"x{v}")))
        clause_exprs.append(fr)
    if not clause_exprs:
        body = Eps()
    else:
        body = clause_exprs[0]
        for fr in clause_exprs[1:]:
            body = Cat(body, fr)
    e = body
    for a in range(n_vars - 1, -1, -1):
        e = Bind("t", f"x{a}", e)
    assert in_E(e, 1)
    assert not free_vars(e)
    return n_v, edges, e, 0, n_v - 1


def verify_3sat_reduction():
    corners = [
        (0, []),
        (2, []),
        (0, [[]]),
        (1, [[(0, True)], [(0, False)]]),
        (1, [[(0, True), (0, False)]]),
        (1, [[(0, True), (0, True)], [(0, False)]]),
        (3, [[(0, p0), (1, p1), (2, p2)] for p0 in (False, True) for p1 in (False, True) for p2 in (False, True)]),
        (3, [[(0, p0), (1, p1), (2, p2)] for p0 in (False, True) for p1 in (False, True) for p2 in (False, True) if not (p0 and not p1 and p2)]),
    ]
    rng = random.Random(20261227)
    all_tests = list(corners)
    for _ in range(120):
        nv = rng.choice([1, 2, 3, 4])
        mc = rng.randint(1, 5)
        pool = [(v, p) for v in range(nv) for p in (False, True)]
        cls = [[rng.choice(pool) for _ in range(rng.randint(1, 3))] for _ in range(mc)]
        all_tests.append((nv, cls))
    for nv, cls in all_tests:
        n_v, edges, expr, u, v = reduce_3sat_to_e1(nv, cls)
        truth = sat_3sat(nv, cls)
        pairs = eval_all_pairs(expr, n_v, edges, {})
        assert ((u, v) in pairs) == truth, f"Mismatch nv={nv} cls={cls}"
        we = build_witness_E(expr, 1, n_v, edges, {}, u, v)
        assert (we is not None) == truth
        if truth:
            assert verify_witness_E(expr, 1, n_v, edges, {}, u, v, we)
            assert witness_size(we) <= bound_E(rewb_size(expr), n_v, 1)
    print(f"THREESAT_REDUCTION_OK checks={len(all_tests)}")


def main():
    ast_self_check(__file__)
    verify_algebraic_bounds()
    verify_witness_suite()
    verify_3sat_reduction()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
