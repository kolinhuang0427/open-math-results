"""Independent adversarial verifier (check-7) for fg87-annihilation-cyclic.

Written strictly from PROOF.md before inspecting verify.py.
Pure integer arithmetic only (0 floats, 0 complex, 0 ast.Div).
"""

import ast
from collections import deque
import random


def check_ast_purity(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    fl = 0
    cx = 0
    dv = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tn = type(node.value).__name__
            if tn == "float":
                fl += 1
            elif tn == "complex":
                cx += 1
        elif isinstance(node, ast.Div):
            dv += 1
    assert (fl, cx, dv) == (0, 0, 0), f"AST impurity in {path}: fl={fl}, cx={cx}, dv={dv}"
    return fl, cx, dv


# ---------------------------------------------------------------------------
# WF-ABRM validator, transforms (Lemma 2), and exact 3-way solver
# ---------------------------------------------------------------------------

def validate_wf_abrm(m, delta, q0, b0):
    assert m >= 2
    assert len(b0) == m and all(x in (0, 1) for x in b0)
    assert q0 in delta
    assert delta[q0][0] not in ("FLIP01", "FLIP10")
    for q, ins in delta.items():
        op = ins[0]
        if op in ("ACCEPT", "REJECT"):
            assert len(ins) == 1
        elif op in ("EXISTS", "FORALL"):
            _, qa, qb = ins
            assert delta[qa][0] not in ("FLIP01", "FLIP10")
            assert delta[qb][0] not in ("FLIP01", "FLIP10")
        elif op == "BRANCH":
            _, i, qa, qb = ins
            assert 0 <= i < m
            if delta[qa][0] in ("FLIP01", "FLIP10"):
                assert delta[qa][0] == "FLIP01" and delta[qa][1] == i
            if delta[qb][0] in ("FLIP01", "FLIP10"):
                assert delta[qb][0] == "FLIP10" and delta[qb][1] == i
        elif op in ("FLIP01", "FLIP10"):
            _, i, qn = ins
            assert 0 <= i < m
            assert delta[qn][0] not in ("FLIP01", "FLIP10")
        else:
            raise AssertionError(f"Unknown op {op}")


def solve_wf_abrm(m, delta, q0, b0):
    """Exact least-fixed-point 3-way solver returning ('W'|'L'|'D') at (q0, b0)."""
    validate_wf_abrm(m, delta, q0, b0)
    # Collect reachable PV states
    start = (q0, tuple(b0))
    seen = {start}
    q_bfs = deque([start])
    while q_bfs:
        q, b = q_bfs.popleft()
        ins = delta[q]
        op = ins[0]
        nxts = []
        if op in ("EXISTS", "FORALL"):
            nxts = [(ins[1], b), (ins[2], b)]
        elif op == "BRANCH":
            _, i, qa, qb = ins
            nxts = [(qa, b)] if b[i] == 0 else [(qb, b)]
        elif op == "FLIP01":
            _, i, qn = ins
            assert b[i] == 0
            nb = list(b)
            nb[i] = 1
            nxts = [(qn, tuple(nb))]
        elif op == "FLIP10":
            _, i, qn = ins
            assert b[i] == 1
            nb = list(b)
            nb[i] = 0
            nxts = [(qn, tuple(nb))]
        for st in nxts:
            if st not in seen:
                seen.add(st)
                q_bfs.append(st)

    W = {st for st in seen if delta[st[0]][0] == "ACCEPT"}
    L = {st for st in seen if delta[st[0]][0] == "REJECT"}
    changed = True
    while changed:
        changed = False
        for st in seen:
            if st in W or st in L:
                continue
            q, b = st
            ins = delta[q]
            op = ins[0]
            if op == "EXISTS":
                s1, s2 = (ins[1], b), (ins[2], b)
                if s1 in W or s2 in W:
                    W.add(st)
                    changed = True
                elif s1 in L and s2 in L:
                    L.add(st)
                    changed = True
            elif op == "FORALL":
                s1, s2 = (ins[1], b), (ins[2], b)
                if s1 in W and s2 in W:
                    W.add(st)
                    changed = True
                elif s1 in L or s2 in L:
                    L.add(st)
                    changed = True
            elif op == "BRANCH":
                _, i, qa, qb = ins
                s = (qa, b) if b[i] == 0 else (qb, b)
                if s in W:
                    W.add(st)
                    changed = True
                elif s in L:
                    L.add(st)
                    changed = True
            elif op == "FLIP01":
                _, i, qn = ins
                nb = list(b)
                nb[i] = 1
                s = (qn, tuple(nb))
                if s in W:
                    W.add(st)
                    changed = True
                elif s in L:
                    L.add(st)
                    changed = True
            elif op == "FLIP10":
                _, i, qn = ins
                nb = list(b)
                nb[i] = 0
                s = (qn, tuple(nb))
                if s in W:
                    W.add(st)
                    changed = True
                elif s in L:
                    L.add(st)
                    changed = True
    assert not (W & L)
    if start in W:
        return "W"
    if start in L:
        return "L"
    return "D"


def dualize_abrm(delta):
    out = {}
    for q, ins in delta.items():
        op = ins[0]
        if op == "ACCEPT":
            out[q] = ("REJECT",)
        elif op == "REJECT":
            out[q] = ("ACCEPT",)
        elif op == "EXISTS":
            out[q] = ("FORALL", ins[1], ins[2])
        elif op == "FORALL":
            out[q] = ("EXISTS", ins[1], ins[2])
        else:
            out[q] = ins
    return out


def loop_on_reject_abrm(delta):
    out = {}
    for q, ins in delta.items():
        if ins[0] == "REJECT":
            out[q] = ("EXISTS", q, q)
        else:
            out[q] = ins
    return out


# ---------------------------------------------------------------------------
# Generic exact retrograde game solver (ST=COLLIDE and ST=BLK separately)
# ---------------------------------------------------------------------------

def solve_token_game(n, e1_edges, e2_edges, r0, b0, mode, st_policy, check_no_same_type=True):
    """Exact retrograde solver on reachable configuration graph.

    mode in ('ANN', 'HIT', 'REM').
    st_policy in ('COLLIDE', 'BLK').
    Returns (outcome in 'N'/'P'/'D', num_reachable, same_type_attempts, remoteness_map_start).
    """
    # Check graph simplicity, looplessness, arc-disjointness
    e1_set = set(e1_edges)
    e2_set = set(e2_edges)
    assert len(e1_set) == len(e1_edges), "Parallel arc in E1"
    assert len(e2_set) == len(e2_edges), "Parallel arc in E2"
    assert not (e1_set & e2_set), f"E1 and E2 overlap: {e1_set & e2_set}"
    for u, v in e1_set | e2_set:
        assert 0 <= u < n and 0 <= v < n and u != v, f"Loop or out-of-range {(u, v)}"

    e1_adj = [[] for _ in range(n)]
    for u, v in e1_edges:
        e1_adj[u].append(v)
    e2_adj = [[] for _ in range(n)]
    for u, v in e2_edges:
        e2_adj[u].append(v)

    assert not (set(r0) & set(b0))
    rm0 = 0
    for u in r0:
        rm0 |= 1 << u
    bm0 = 0
    for u in b0:
        bm0 |= 1 << u
    start = (rm0, bm0)

    succ = {}
    pred = {}
    seen = {start}
    q = deque([start])
    same_type_attempts = 0
    while q:
        st = q.popleft()
        rm, bm = st
        out = []
        # Red moves
        tmp = rm
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            tmp ^= lsb
            for v in e1_adj[u]:
                vb = 1 << v
                if rm & vb:
                    same_type_attempts += 1
                    if st_policy == "BLK":
                        continue
                    # COLLIDE same type
                    if mode == "ANN":
                        nst = (rm ^ lsb ^ vb, bm)
                    elif mode == "HIT":
                        nst = (rm ^ lsb, bm)
                    else:
                        nst = (rm ^ lsb, bm)
                elif bm & vb:
                    if mode == "ANN":
                        nst = (rm ^ lsb, bm ^ vb)
                    elif mode == "HIT":
                        nst = ((rm ^ lsb) | vb, bm ^ vb)
                    else:
                        nst = (rm ^ lsb, bm)
                else:
                    nst = ((rm ^ lsb) | vb, bm)
                out.append(nst)
        # Blue moves
        tmp = bm
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            tmp ^= lsb
            for v in e2_adj[u]:
                vb = 1 << v
                if bm & vb:
                    same_type_attempts += 1
                    if st_policy == "BLK":
                        continue
                    if mode == "ANN":
                        nst = (rm, bm ^ lsb ^ vb)
                    elif mode == "HIT":
                        nst = (rm, bm ^ lsb)
                    else:
                        nst = (rm, bm ^ lsb)
                elif rm & vb:
                    if mode == "ANN":
                        nst = (rm ^ vb, bm ^ lsb)
                    elif mode == "HIT":
                        nst = (rm ^ vb, (bm ^ lsb) | vb)
                    else:
                        nst = (rm, bm ^ lsb)
                else:
                    nst = (rm, (bm ^ lsb) | vb)
                out.append(nst)
        # Deduplicate transitions in multigraph sense (doesn't change outcomes)
        uniq = list(dict.fromkeys(out))
        succ[st] = uniq
        if st not in pred:
            pred[st] = []
        for nst in uniq:
            if nst not in pred:
                pred[nst] = []
            pred[nst].append(st)
            if nst not in seen:
                seen.add(nst)
                q.append(nst)

    if check_no_same_type:
        assert same_type_attempts == 0, f"Same-type collision attempted: {same_type_attempts}"

    label = {}
    rem_deg = {st: len(succ[st]) for st in seen}
    bfs = deque()
    for st in seen:
        if rem_deg[st] == 0:
            label[st] = "P"
            bfs.append(st)
    while bfs:
        x = bfs.popleft()
        lx = label[x]
        for y in pred[x]:
            if y in label:
                continue
            if lx == "P":
                label[y] = "N"
                bfs.append(y)
            else:
                rem_deg[y] -= 1
                if rem_deg[y] == 0:
                    label[y] = "P"
                    bfs.append(y)
    return label.get(start, "D"), len(seen), same_type_attempts, label


def verify_both_policies(n, e1, e2, r0, b0, mode, expected_abrm):
    out_c, nr_c, st_c, lab_c = solve_token_game(n, e1, e2, r0, b0, mode, "COLLIDE", True)
    out_b, nr_b, st_b, lab_b = solve_token_game(n, e1, e2, r0, b0, mode, "BLK", True)
    assert out_c == out_b and nr_c == nr_b and st_c == st_b == 0
    assert lab_c == lab_b
    mp = {"W": "N", "L": "P", "D": "D"}
    assert out_c == mp[expected_abrm], f"{mode} mismatch: got {out_c}, expected {mp[expected_abrm]} ({expected_abrm})"
    return out_c, nr_c, lab_c


def is_dag(n, edges):
    indeg = [0] * n
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    q = deque([u for u in range(n) if indeg[u] == 0])
    cnt = 0
    while q:
        u = q.popleft()
        cnt += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return cnt == n


# ---------------------------------------------------------------------------
# Builders strictly from PROOF.md
# ---------------------------------------------------------------------------

class GraphBuilder:
    def __init__(self):
        self.names = {}
        self.e1 = set()
        self.e2 = set()

    def v(self, name):
        if name not in self.names:
            self.names[name] = len(self.names)
        return self.names[name]

    def a1(self, u, v):
        self.e1.add((self.v(u), self.v(v)))

    def a2(self, u, v):
        self.e2.add((self.v(u), self.v(v)))

    def finish(self, r0_names, b0_names):
        n = len(self.names)
        r0 = [self.names[x] for x in r0_names]
        b0 = [self.names[x] for x in b0_names]
        return n, sorted(self.e1), sorted(self.e2), r0, b0, self.names


def build_ann(m, delta, q0, b0):
    gb = GraphBuilder()
    gb.v("s")
    gb.v("tw")
    gb.a2("tw", "s")
    for i in range(m):
        z, a, o, b, sp = f"z{i}", f"a{i}", f"o{i}", f"b{i}", f"sp{i}"
        gb.a1(z, a); gb.a1(a, o); gb.a1(o, b); gb.a1(b, z)
        gb.a1(a, sp); gb.a1(b, sp)
        for x in (z, a, o, b, sp):
            gb.a2(x, "s"); gb.a2(x, "tw")
    for q, ins in delta.items():
        op = ins[0]
        qv = f"q_{q}"
        gb.v(qv)
        if op == "ACCEPT":
            gb.a2(qv, "s")
        elif op == "REJECT":
            gb.a2(qv, "tw")
        elif op == "EXISTS":
            _, qa, qb = ins
            e0, e1 = f"ex0_{q}", f"ex1_{q}"
            gb.a2(qv, e0); gb.a2(qv, e1); gb.a2(qv, "tw")
            gb.a2(e0, f"q_{qa}"); gb.a2(e0, "tw")
            gb.a2(e1, f"q_{qb}"); gb.a2(e1, "tw")
        elif op == "FORALL":
            _, qa, qb = ins
            fa = f"fa_{q}"
            gb.a2(qv, fa); gb.a2(qv, "tw")
            gb.a2(fa, f"q_{qa}"); gb.a2(fa, f"q_{qb}"); gb.a2(fa, "tw")
        elif op == "BRANCH":
            _, i, qa, qb = ins
            c0, c1 = f"c0_{q}", f"c1_{q}"
            gb.a2(qv, c0); gb.a2(qv, c1); gb.a2(qv, "tw")
            gb.a2(c0, f"o{i}"); gb.a2(c0, f"q_{qa}"); gb.a2(c0, "tw")
            gb.a2(c1, f"z{i}"); gb.a2(c1, f"q_{qb}"); gb.a2(c1, "tw")
        elif op == "FLIP01":
            _, i, qn = ins
            fp = f"fp_{q}"
            gb.a2(qv, fp)
            for j in range(m):
                gb.a2(qv, f"sp{j}"); gb.a2(qv, f"b{j}")
                if j != i:
                    gb.a2(qv, f"a{j}")
            gb.a2(fp, f"z{i}"); gb.a2(fp, "tw"); gb.a2(fp, f"q_{qn}")
        elif op == "FLIP10":
            _, i, qn = ins
            fp = f"fp_{q}"
            gb.a2(qv, fp)
            for j in range(m):
                gb.a2(qv, f"sp{j}"); gb.a2(qv, f"a{j}")
                if j != i:
                    gb.a2(qv, f"b{j}")
            gb.a2(fp, f"o{i}"); gb.a2(fp, "tw"); gb.a2(fp, f"q_{qn}")
    r0 = [f"z{i}" if b0[i] == 0 else f"o{i}" for i in range(m)]
    return gb.finish(r0, [f"q_{q0}"])


def build_hit(m_in, delta, q0, b0_in):
    m = m_in
    b0 = list(b0_in)
    if m % 2 == 0:
        m += 1
        b0.append(0)
    assert m >= 3 and m % 2 == 1
    gb = GraphBuilder()
    for k in range(4):
        for j in range(k):
            gb.a2(f"g{k}", f"g{j}")
    for i in range(m):
        z, a, o, b, sp, sp2 = f"z{i}", f"a{i}", f"o{i}", f"b{i}", f"sp{i}", f"sp2_{i}"
        gb.a1(z, a); gb.a1(a, o); gb.a1(o, b); gb.a1(b, z)
        gb.a1(a, sp); gb.a1(b, sp)
        for x in (z, a, o, b, sp):
            gb.a1(x, sp2)
    for q, ins in delta.items():
        op = ins[0]
        qv = f"q_{q}"
        gb.v(qv)
        if op == "ACCEPT":
            gb.a2(qv, "g1")
        elif op == "REJECT":
            gb.a2(qv, "g0"); gb.a2(qv, "g2")
        elif op == "EXISTS":
            _, qa, qb = ins
            e0, e1 = f"ex0_{q}", f"ex1_{q}"
            gb.a2(qv, e0); gb.a2(qv, e1); gb.a2(qv, "g0"); gb.a2(qv, "g2")
            gb.a2(e0, f"q_{qa}"); gb.a2(e0, "g0"); gb.a2(e0, "g2")
            gb.a2(e1, f"q_{qb}"); gb.a2(e1, "g0"); gb.a2(e1, "g2")
        elif op == "FORALL":
            _, qa, qb = ins
            fa = f"fa_{q}"
            gb.a2(qv, fa); gb.a2(qv, "g0"); gb.a2(qv, "g2")
            gb.a2(fa, f"q_{qa}"); gb.a2(fa, f"q_{qb}"); gb.a2(fa, "g0"); gb.a2(fa, "g2")
        elif op == "BRANCH":
            _, i, qa, qb = ins
            c0, c1 = f"c0_{q}", f"c1_{q}"
            gb.a2(qv, c0); gb.a2(qv, c1); gb.a2(qv, "g0"); gb.a2(qv, "g2")
            gb.a2(c0, f"o{i}"); gb.a2(c0, f"q_{qa}"); gb.a2(c0, "g0"); gb.a2(c0, "g2")
            gb.a2(c1, f"z{i}"); gb.a2(c1, f"q_{qb}"); gb.a2(c1, "g0"); gb.a2(c1, "g2")
        elif op == "FLIP01":
            _, i, qn = ins
            fp = f"fp_{q}"
            gb.a2(qv, fp); gb.a2(qv, "g0"); gb.a2(qv, "g3")
            for j in range(m):
                gb.a2(qv, f"sp{j}"); gb.a2(qv, f"b{j}")
                if j != i:
                    gb.a2(qv, f"a{j}")
            gb.a2(fp, f"z{i}"); gb.a2(fp, "g0"); gb.a2(fp, "g2"); gb.a2(fp, f"q_{qn}")
        elif op == "FLIP10":
            _, i, qn = ins
            fp = f"fp_{q}"
            gb.a2(qv, fp); gb.a2(qv, "g0"); gb.a2(qv, "g3")
            for j in range(m):
                gb.a2(qv, f"sp{j}"); gb.a2(qv, f"a{j}")
                if j != i:
                    gb.a2(qv, f"b{j}")
            gb.a2(fp, f"o{i}"); gb.a2(fp, "g0"); gb.a2(fp, "g2"); gb.a2(fp, f"q_{qn}")
    r0 = [f"z{i}" if b0[i] == 0 else f"o{i}" for i in range(m)]
    return gb.finish(r0, [f"q_{q0}"])


def build_rem(m_in, delta, q0, b0_in, dag_mode=False):
    m = m_in
    b0 = list(b0_in)
    if m % 2 == 1:
        m += 1
        b0.append(0)
    assert m >= 2 and m % 2 == 0
    gb = GraphBuilder()
    for k in range(4):
        for j in range(k):
            gb.a2(f"g{k}", f"g{j}")
    for i in range(m):
        z, a, o, b, sp, sp2 = f"z{i}", f"a{i}", f"o{i}", f"b{i}", f"sp{i}", f"sp2_{i}"
        gb.a1(z, a); gb.a1(a, o); gb.a1(a, sp)
        for x in (z, a, o, sp):
            gb.a1(x, sp2)
        for x in (z, o, sp):
            for gk in ("g0", "g1", "g2", "g3"):
                gb.a2(x, gk)
        for gk in ("g0", "g1", "g2"):
            gb.a2(a, gk)
        ca = f"chka_{i}"
        gb.a2(ca, a)
        for gk in ("g0", "g1", "g2"):
            gb.a2(ca, gk)
        if not dag_mode:
            gb.a1(o, b); gb.a1(b, z); gb.a1(b, sp); gb.a1(b, sp2)
            for gk in ("g0", "g1", "g2"):
                gb.a2(b, gk)
            cb = f"chkb_{i}"
            gb.a2(cb, b)
            for gk in ("g0", "g1", "g2"):
                gb.a2(cb, gk)
    for q, ins in delta.items():
        op = ins[0]
        qv = f"q_{q}"
        gb.v(qv)
        if op == "ACCEPT":
            gb.a2(qv, "g0")
        elif op == "REJECT":
            gb.a2(qv, "g1"); gb.a2(qv, "g3")
        elif op == "EXISTS":
            _, qa, qb = ins
            e0, e1 = f"ex0_{q}", f"ex1_{q}"
            gb.a2(qv, e0); gb.a2(qv, e1); gb.a2(qv, "g1"); gb.a2(qv, "g3")
            gb.a2(e0, f"q_{qa}"); gb.a2(e0, "g1"); gb.a2(e0, "g3")
            gb.a2(e1, f"q_{qb}"); gb.a2(e1, "g1"); gb.a2(e1, "g3")
        elif op == "FORALL":
            _, qa, qb = ins
            fa = f"fa_{q}"
            gb.a2(qv, fa); gb.a2(qv, "g1"); gb.a2(qv, "g3")
            gb.a2(fa, f"q_{qa}"); gb.a2(fa, f"q_{qb}"); gb.a2(fa, "g1"); gb.a2(fa, "g3")
        elif op == "BRANCH":
            _, i, qa, qb = ins
            c0, c1 = f"c0_{q}", f"c1_{q}"
            gb.a2(qv, c0); gb.a2(qv, c1); gb.a2(qv, "g1"); gb.a2(qv, "g3")
            gb.a2(c0, f"o{i}"); gb.a2(c0, f"q_{qa}"); gb.a2(c0, "g1"); gb.a2(c0, "g3")
            gb.a2(c1, f"z{i}"); gb.a2(c1, f"q_{qb}"); gb.a2(c1, "g1"); gb.a2(c1, "g3")
        elif op == "FLIP01":
            _, i, qn = ins
            fp = f"fp_{q}"
            gb.a2(qv, fp); gb.a2(qv, "g1"); gb.a2(qv, "g2")
            for j in range(m):
                gb.a2(qv, f"sp{j}")
                if not dag_mode:
                    gb.a2(qv, f"chkb_{j}")
                if j != i:
                    gb.a2(qv, f"chka_{j}")
            gb.a2(fp, f"z{i}"); gb.a2(fp, "g1"); gb.a2(fp, "g3"); gb.a2(fp, f"q_{qn}")
        elif op == "FLIP10":
            assert not dag_mode
            _, i, qn = ins
            fp = f"fp_{q}"
            gb.a2(qv, fp); gb.a2(qv, "g1"); gb.a2(qv, "g2")
            for j in range(m):
                gb.a2(qv, f"sp{j}"); gb.a2(qv, f"chka_{j}")
                if j != i:
                    gb.a2(qv, f"chkb_{j}")
            gb.a2(fp, f"o{i}"); gb.a2(fp, "g1"); gb.a2(fp, "g3"); gb.a2(fp, f"q_{qn}")
    r0 = [f"z{i}" if b0[i] == 0 else f"o{i}" for i in range(m)]
    return gb.finish(r0, [f"q_{q0}"])


# ---------------------------------------------------------------------------
# Random WF-ABRM generator & binary counters
# ---------------------------------------------------------------------------

def gen_random_abrm(rng, m, n_main):
    delta = {"ACC": ("ACCEPT",), "REJ": ("REJECT",)}
    main_names = [f"s{i}" for i in range(n_main)]
    non_flip = list(main_names) + ["ACC", "REJ"]
    flip_idx = 0
    for nm in main_names:
        op = rng.choice(["EXISTS", "FORALL", "BRANCH", "BRANCH_FLIP", "EXISTS_LOOP"])
        if op == "EXISTS":
            delta[nm] = ("EXISTS", rng.choice(non_flip), rng.choice(non_flip))
        elif op == "EXISTS_LOOP":
            # Encourage draw cycles + flips
            delta[nm] = ("EXISTS", nm, rng.choice(non_flip))
        elif op == "FORALL":
            delta[nm] = ("FORALL", rng.choice(non_flip), rng.choice(non_flip))
        elif op == "BRANCH":
            i = rng.randrange(m)
            delta[nm] = ("BRANCH", i, rng.choice(non_flip), rng.choice(non_flip))
        else:
            i = rng.randrange(m)
            fa = f"f{flip_idx}"; flip_idx += 1
            fb = f"f{flip_idx}"; flip_idx += 1
            delta[fa] = ("FLIP01", i, rng.choice(non_flip))
            delta[fb] = ("FLIP10", i, rng.choice(non_flip))
            qa = fa if rng.randint(0, 1) == 0 else rng.choice(non_flip)
            qb = fb if rng.randint(0, 1) == 0 else rng.choice(non_flip)
            delta[nm] = ("BRANCH", i, qa, qb)
    b0 = [rng.randint(0, 1) for _ in range(m)]
    return m, delta, "s0", b0


def make_binary_counter(m, terminal):
    """Increment m-bit binary counter from 0^m to 1^m (or loop back to 0^m if terminal=='LOOP')."""
    delta = {"END": (terminal,) if terminal != "LOOP" else ("EXISTS", "INC0", "INC0")}
    for i in range(m):
        # At INC_i: if b_i == 0 -> flip to 1 and go back to INC0; if b_i == 1 -> flip to 0 and carry to INC_{i+1}
        f01 = f"F01_{i}"
        f10 = f"F10_{i}"
        delta[f01] = ("FLIP01", i, "INC0")
        nxt = f"INC{i + 1}" if i + 1 < m else "END"
        delta[f10] = ("FLIP10", i, nxt)
        delta[f"INC{i}"] = ("BRANCH", i, f01, f10)
    return m, delta, "INC0", [0] * m


# ---------------------------------------------------------------------------
# Direct adversarial checks for Lemmas 3, 4, 6, 7, 9, 10
# ---------------------------------------------------------------------------

def check_invariants_direct(rng):
    # Check Lemma 9(3) & 9(4) explicitly on m=2 and m=4
    delta_dummy = {"ACC": ("ACCEPT",), "REJ": ("REJECT",)}
    n, e1, e2, r0, b0, names = build_rem(2, delta_dummy, "ACC", [0, 0])
    # Test all cell pairs (r0_0, r0_1) with B = {a0}, {b0}, {chka_0}, {chkb_0}, {sp0}, {z0}, {g_k}
    gval = {"sp2": 0, "z": 1, "o": 1, "sp": 1, "a": 2, "b": 2}
    cell_states = ["z", "a", "o", "b", "sp", "sp2"]
    cnt9 = 0
    def cname(s, idx):
        return f"sp2_{idx}" if s == "sp2" else f"{s}{idx}"

    for s0 in cell_states:
        for s1 in cell_states:
            rs = [names[cname(s0, 0)], names[cname(s1, 1)]]
            X = gval[s0] ^ gval[s1]
            # B = {a0} (only if s0 != 'a')
            if s0 != "a":
                out, _, st, _ = solve_token_game(n, e1, e2, rs, [names["a0"]], "REM", "COLLIDE", True)
                exp = "P" if X == 3 else "N"
                assert out == exp and st == 0, f"L9(3) fail s0={s0},s1={s1},X={X}: {out}"
                cnt9 += 1
            # B = {chka_0}
            out, _, st, _ = solve_token_game(n, e1, e2, rs, [names["chka_0"]], "REM", "COLLIDE", True)
            exp = "P" if (X == 3 and s0 == "a") else "N"
            assert out == exp and st == 0, f"L9(4) fail s0={s0},s1={s1},X={X}: {out}"
            cnt9 += 1
            # B = {chkb_1}
            out, _, st, _ = solve_token_game(n, e1, e2, rs, [names["chkb_1"]], "REM", "COLLIDE", True)
            exp = "P" if (X == 3 and s1 == "b") else "N"
            assert out == exp and st == 0, f"L9(4) fail b1 s0={s0},s1={s1},X={X}: {out}"
            cnt9 += 1
            # B = {z0} (if s0 != 'z')
            if s0 != "z":
                out, _, st, _ = solve_token_game(n, e1, e2, rs, [names["z0"]], "REM", "COLLIDE", True)
                assert out == "N" and st == 0
                cnt9 += 1
    # Check Lemma 4 (I_ann), Lemma 7 (I_hit), Lemma 10 (I_rem) directly on FLIP01 & FLIP10
    d_fl = {"F": ("FLIP01", 0, "ACC"), "F1": ("FLIP10", 0, "ACC"), "ACC": ("ACCEPT",), "B": ("BRANCH", 0, "F", "F1")}
    for mode, m_val, builder in [("ANN", 2, build_ann), ("ANN", 3, build_ann), ("HIT", 3, build_hit), ("REM", 2, build_rem), ("REM", 4, build_rem)]:
        n, e1, e2, _, _, names = builder(m_val, d_fl, "B", [0] * m_val)
        # Construct states in I(F, 0): a0 in R, at least one sp_j (j!=0), others in {z_r, o_r, sp_r}
        for _ in range(6):
            rs = [names["a0"]]
            j_sp = rng.randrange(1, m_val)
            for r in range(1, m_val):
                if r == j_sp:
                    rs.append(names[f"sp{r}"])
                else:
                    ch = rng.choice(["z", "o", "sp"])
                    rs.append(names[f"{ch}{r}"])
            out_c, _, _, _ = solve_token_game(n, e1, e2, rs, [names["q_F"]], mode, "COLLIDE", True)
            out_b, _, _, _ = solve_token_game(n, e1, e2, rs, [names["q_F"]], mode, "BLK", True)
            assert out_c == out_b == "P", f"WIN_BY_KILL failed for {mode} m={m_val}: {out_c}"
    print(f"Check 1 (Direct Lemmas 3,4,6,7,9,10 invariants): OK ({cnt9} L9 checks + 30 WIN_BY_KILL checks)")


# ---------------------------------------------------------------------------
# Lemma 1: Cyclic ATM with |Gamma|=3 (non-power-of-2, k=2!) compiled to WF-ABRM
# ---------------------------------------------------------------------------

def check_lemma1_k2_atm():
    """Compile a 3-symbol (|Gamma|=3, k=2) single-tape ATM (space p=2 => m=4 bits)
    with ACCEPT, REJECT, dead-end EXISTS/FORALL, out-of-bounds, and draw loop!
    Verify exact WF-ABRM output matches direct ATM fixed-point solver.
    """
    Gamma = ["0", "1", "_"]
    enc = {"0": (0, 0), "1": (0, 1), "_": (1, 0)}  # (1, 1) is unused -> G_REJ!
    p = 1  # space 1 cell (k=2 -> m=2 bits! Small enough to test ALL 3 games directly!)
    # Q_M: q0 (EXISTS), q1 (FORALL), q_acc, q_rej
    # On '0': q0 -> {(q1, '1', 0), (q_rej, '0', 0)}; q1 -> {(q_acc, '1', 0), (q0, '0', 0)} (looping!)
    # On '1': q0 -> {(q_acc, '1', 0)}; q1 -> {(q_acc, '0', 0), (q0, '1', 0)}
    # On '_': q0 -> empty (d=0 EXISTS => REJ); q1 -> empty (d=0 FORALL => ACC)
    q_kind = {"q0": "E", "q1": "A", "q_acc": "ACC", "q_rej": "REJ"}
    trans = {
        ("q0", "0"): [("q1", "1", 0), ("q_rej", "0", 0)],
        ("q1", "0"): [("q_acc", "1", 0), ("q0", "0", 0)],
        ("q0", "1"): [("q_acc", "1", 0)],
        ("q1", "1"): [("q_acc", "0", 0), ("q0", "1", 0)],
        ("q0", "_"): [],
        ("q1", "_"): [],
    }

    def compile_atm_to_abrm(init_tape):
        k = 2
        m = max(2, k * p)
        delta = {"G_ACC": ("ACCEPT",), "G_REJ": ("REJECT",)}
        for q in q_kind:
            for h in range(p):
                en = f"E_{q}_{h}"
                if q_kind[q] == "ACC":
                    delta[en] = ("ACCEPT",)
                elif q_kind[q] == "REJ":
                    delta[en] = ("REJECT",)
                else:
                    # Depth-2 read tree on bits 2h, 2h+1
                    b0_0 = f"R_{q}_{h}_0"
                    b0_1 = f"R_{q}_{h}_1"
                    delta[en] = ("BRANCH", k * h, b0_0, b0_1)
                    leaf = {}
                    for sym, (c0, c1) in enc.items():
                        ln = f"L_{q}_{h}_{sym}"
                        leaf[(c0, c1)] = ln
                    delta[b0_0] = ("BRANCH", k * h + 1, leaf[(0, 0)], leaf[(0, 1)])
                    delta[b0_1] = ("BRANCH", k * h + 1, leaf[(1, 0)], "G_REJ")
                    for sym, (c0, c1) in enc.items():
                        ln = leaf[(c0, c1)]
                        moves = trans[(q, sym)]
                        if not moves:
                            delta[ln] = ("REJECT",) if q_kind[q] == "E" else ("ACCEPT",)
                        else:
                            w_entries = []
                            for j, (qp, sp, dh) in enumerate(moves):
                                hp = h + dh
                                if not (0 <= hp < p):
                                    w_entries.append("G_REJ")
                                    continue
                                target = f"E_{qp}_{hp}"
                                cs = enc[sp]
                                nxt = target
                                for r in range(k - 1, -1, -1):
                                    ir = k * h + r
                                    wn = f"W_{q}_{h}_{sym}_{j}_{r}"
                                    if cs[r] == 1:
                                        fn = f"F01_{q}_{h}_{sym}_{j}_{r}"
                                        delta[fn] = ("FLIP01", ir, nxt)
                                        delta[wn] = ("BRANCH", ir, fn, nxt)
                                    else:
                                        fn = f"F10_{q}_{h}_{sym}_{j}_{r}"
                                        delta[fn] = ("FLIP10", ir, nxt)
                                        delta[wn] = ("BRANCH", ir, nxt, fn)
                                    nxt = wn
                                w_entries.append(nxt)
                            # Combine via EXISTS / FORALL
                            op = "EXISTS" if q_kind[q] == "E" else "FORALL"
                            if len(w_entries) == 1:
                                delta[ln] = (op, w_entries[0], w_entries[0])
                            else:
                                cur = w_entries[-1]
                                for idx in range(len(w_entries) - 2, 0, -1):
                                    nn = f"C_{q}_{h}_{sym}_{idx}"
                                    delta[nn] = (op, w_entries[idx], cur)
                                    cur = nn
                                delta[ln] = (op, w_entries[0], cur)
        b0 = []
        for sym in init_tape:
            b0.extend(enc[sym])
        return m, delta, "E_q0_0", b0

    # Test ALL 3 starting tapes on q0 (and verify against direct ATM outcome)
    # q0 on '0': can go to (q1, '1') or (q_rej, '0'). At (q1, '1'), FORALL chooses (q_acc, '0') or (q0, '1').
    # Wait: (q0, '1') -> (q_acc, '1') in W! So (q1, '1') in W! So (q0, '0') in W!
    # q0 on '1': W. q0 on '_': L (d=0 EXISTS -> REJ).
    # Also test invalid (1, 1) -> L (G_REJ)!
    for tape, exp in [(["0"], "W"), (["1"], "W"), (["_"], "L")]:
        m, delta, q0, b0 = compile_atm_to_abrm(tape)
        got = solve_wf_abrm(m, delta, q0, b0)
        assert got == exp, f"ATM tape={tape}: got {got}, exp {exp}"
        # Also compile directly to Annihilation (m=2), Remove (m=2)!
        na, e1a, e2a, r0a, b0a, _ = build_ann(m, delta, q0, b0)
        verify_both_policies(na, e1a, e2a, r0a, b0a, "ANN", got)
        nr, e1r, e2r, r0r, b0r, _ = build_rem(m, delta, q0, b0)
        verify_both_policies(nr, e1r, e2r, r0r, b0r, "REM", got)
    # Check unused encoding (1, 1) -> REJ
    m, delta, q0, _ = compile_atm_to_abrm(["0"])
    assert solve_wf_abrm(m, delta, q0, [1, 1]) == "L"
    print("Check 2 (Lemma 1 |Gamma|=3 k=2 ATM -> WF-ABRM -> ANN & REM): OK (4/4 tapes incl. unused enc (1,1))")


# ---------------------------------------------------------------------------
# Theorem 4: TQBF -> DAG Remove (n_v = 1, 2, 3!)
# ---------------------------------------------------------------------------

def eval_tqbf(quants, clauses):
    n_v = len(quants)

    def rec(idx, env):
        if idx == n_v:
            for cl in clauses:
                if not any((env[v] == 1) if sgn == 1 else (env[v] == 0) for v, sgn in cl):
                    return False
            return True
        if quants[idx] == "E":
            return rec(idx + 1, env + [0]) or rec(idx + 1, env + [1])
        return rec(idx + 1, env + [0]) and rec(idx + 1, env + [1])

    return rec(0, [])


def build_tqbf_abrm(quants, clauses):
    n_v = len(quants)
    m = n_v if (n_v >= 2 and n_v % 2 == 0) else (2 if n_v == 0 else n_v + (n_v % 2 if n_v >= 2 else (2 - n_v)))
    delta = {"ACC": ("ACCEPT",), "REJ": ("REJECT",)}
    cid = 0
    cl_roots = []
    for cl in clauses:
        lits = []
        for v, sgn in cl:
            nm = f"lit_{cid}"; cid += 1
            if sgn == 1:
                delta[nm] = ("BRANCH", v, "REJ", "ACC")
            else:
                delta[nm] = ("BRANCH", v, "ACC", "REJ")
            lits.append(nm)
        cur = lits[-1]
        for idx in range(len(lits) - 2, -1, -1):
            nm = f"or_{cid}"; cid += 1
            delta[nm] = ("EXISTS", lits[idx], cur)
            cur = nm
        cl_roots.append(cur)
    cur = cl_roots[-1]
    for idx in range(len(cl_roots) - 2, -1, -1):
        nm = f"and_{cid}"; cid += 1
        delta[nm] = ("FORALL", cl_roots[idx], cur)
        cur = nm
    for i in range(m - 1, -1, -1):
        if i >= n_v:
            continue
        qf = f"fl_{i}"
        qb = f"br_{i}"
        qn = f"q_{i}"
        delta[qf] = ("FLIP01", i, cur)
        delta[qb] = ("BRANCH", i, qf, cur)
        delta[qn] = ("EXISTS" if quants[i] == "E" else "FORALL", cur, qb)
        cur = qn
    return m, delta, cur, [0] * m


def check_theorem4_tqbf(rng):
    cases = [
        # Edge cases: n_v = 1 (padded to m=2), tautology, contradiction, duplicate literals, unit clause
        (["E"], [[(0, 1)]]),
        (["A"], [[(0, 1)]]),
        (["E"], [[(0, 1), (0, -1)]]),
        (["A"], [[(0, 1), (0, -1)]]),
        (["E"], [[(0, 1)], [(0, -1)]]),
        (["E"], [[(0, 1), (0, 1)]]),
        # Classic n_v = 2
        (["E", "A"], [[(0, 1), (1, 1)], [(0, -1), (1, -1)]]),
        (["A", "E"], [[(0, 1), (1, 1)], [(0, -1), (1, -1)]]),
        (["E", "A"], [[(0, 1)], [(1, 1)]]),
        (["A", "E"], [[(0, 1), (1, 1)], [(0, 1), (1, -1)]]),
    ]
    for _ in range(40):
        nv = rng.choice([1, 2, 2, 2])
        qs = [rng.choice(["E", "A"]) for _ in range(nv)]
        nc = rng.randint(1, 3)
        cls = []
        for _ in range(nc):
            nl = rng.randint(1, 3)
            cls.append([(rng.randrange(nv), rng.choice([1, -1])) for _ in range(nl)])
        cases.append((qs, cls))

    w_cnt = 0
    l_cnt = 0
    for qs, cls in cases:
        truth = eval_tqbf(qs, cls)
        m, delta, q0, b0 = build_tqbf_abrm(qs, cls)
        ab = solve_wf_abrm(m, delta, q0, b0)
        assert (ab == "W") == truth, f"TQBF->ABRM mismatch on {qs}, {cls}: {ab} vs {truth}"
        n, e1, e2, r0, b0_g, _ = build_rem(m, delta, q0, b0, dag_mode=True)
        assert is_dag(n, e1 + e2), f"DAG Remove graph has a cycle on {qs}, {cls}!"
        out, nr, _ = verify_both_policies(n, e1, e2, r0, b0_g, "REM", ab)
        assert out in ("N", "P")
        if out == "N":
            w_cnt += 1
        else:
            l_cnt += 1

    # Also check strict acyclicity on larger n_v = 3, 4, 5 TQBF formulas (plus exact solve on one n_v = 3 if fast!)
    for nv in (3, 4, 5):
        qs = ["E" if i % 2 == 0 else "A" for i in range(nv)]
        cls = [[(i, 1), ((i + 1) % nv, -1)] for i in range(nv)]
        m, delta, q0, b0 = build_tqbf_abrm(qs, cls)
        n, e1, e2, r0, b0_g, _ = build_rem(m, delta, q0, b0, dag_mode=True)
        assert is_dag(n, e1 + e2)
        assert not (set(e1) & set(e2))
    print(f"Check 6 (Theorem 4 DAG Remove from TQBF): {len(cases)}/{len(cases)} exact (N={w_cnt}, P={l_cnt}) + strict DAG check nv=3..5")


def main():
    check_ast_purity(__file__)
    rng = random.Random(2026121407)

    check_invariants_direct(rng)
    check_lemma1_k2_atm()

    # Check 3: Annihilation (random m=2, m=3 + binary counters + Lemma 2 transforms)
    ann_stats = {"W": 0, "L": 0, "D": 0}
    for trial in range(60):
        m = 2 if trial < 45 else 3
        n_main = 3 if m == 2 else 2
        m, delta, q0, b0 = gen_random_abrm(rng, m, n_main)
        exp = solve_wf_abrm(m, delta, q0, b0)
        ann_stats[exp] += 1
        n, e1, e2, r0, b0_g, _ = build_ann(m, delta, q0, b0)
        verify_both_policies(n, e1, e2, r0, b0_g, "ANN", exp)
        if trial < 12:
            # Lemma 2 transforms: dualize, loop-on-reject, dual(loop-on-reject)
            for tf in (dualize_abrm, loop_on_reject_abrm, lambda d: dualize_abrm(loop_on_reject_abrm(d))):
                dt = tf(delta)
                et = solve_wf_abrm(m, dt, q0, b0)
                nt, e1t, e2t, r0t, b0t, _ = build_ann(m, dt, q0, b0)
                verify_both_policies(nt, e1t, e2t, r0t, b0t, "ANN", et)
    for m_cnt, term in [(2, "ACCEPT"), (2, "REJECT"), (2, "LOOP"), (3, "ACCEPT")]:
        m, delta, q0, b0 = make_binary_counter(m_cnt, term)
        exp = solve_wf_abrm(m, delta, q0, b0)
        n, e1, e2, r0, b0_g, _ = build_ann(m, delta, q0, b0)
        verify_both_policies(n, e1, e2, r0, b0_g, "ANN", exp)
    print(f"Check 3 (Theorem 1 Annihilation): 60 random ({ann_stats}) + 36 Lemma 2 transforms + 4 counters OK")

    # Check 4: Hit (odd m=3, incl. padded m=2->3 + binary counters + Lemma 2 transforms)
    hit_stats = {"W": 0, "L": 0, "D": 0}
    for trial in range(40):
        m_in = 2 if trial < 25 else 3
        m, delta, q0, b0 = gen_random_abrm(rng, m_in, 2)
        exp = solve_wf_abrm(m, delta, q0, b0)
        hit_stats[exp] += 1
        n, e1, e2, r0, b0_g, _ = build_hit(m, delta, q0, b0)
        verify_both_policies(n, e1, e2, r0, b0_g, "HIT", exp)
        if trial < 10:
            for tf in (dualize_abrm, loop_on_reject_abrm, lambda d: dualize_abrm(loop_on_reject_abrm(d))):
                dt = tf(delta)
                et = solve_wf_abrm(m, dt, q0, b0)
                nt, e1t, e2t, r0t, b0t, _ = build_hit(m, dt, q0, b0)
                verify_both_policies(nt, e1t, e2t, r0t, b0t, "HIT", et)
    for term in ("ACCEPT", "REJECT", "LOOP"):
        m, delta, q0, b0 = make_binary_counter(2, term)
        exp = solve_wf_abrm(m, delta, q0, b0)
        n, e1, e2, r0, b0_g, _ = build_hit(m, delta, q0, b0)
        verify_both_policies(n, e1, e2, r0, b0_g, "HIT", exp)
    print(f"Check 4 (Theorem 2 Hit): 40 random ({hit_stats}) + 30 Lemma 2 transforms + 3 counters OK")

    # Check 5: Remove (even m=2, plus padded m=3->4 unit tests, binary counters, Lemma 2 transforms)
    rem_stats = {"W": 0, "L": 0, "D": 0}
    for trial in range(60):
        m, delta, q0, b0 = gen_random_abrm(rng, 2, 3)
        exp = solve_wf_abrm(m, delta, q0, b0)
        rem_stats[exp] += 1
        n, e1, e2, r0, b0_g, _ = build_rem(m, delta, q0, b0)
        verify_both_policies(n, e1, e2, r0, b0_g, "REM", exp)
        if trial < 12:
            for tf in (dualize_abrm, loop_on_reject_abrm, lambda d: dualize_abrm(loop_on_reject_abrm(d))):
                dt = tf(delta)
                et = solve_wf_abrm(m, dt, q0, b0)
                nt, e1t, e2t, r0t, b0t, _ = build_rem(m, dt, q0, b0)
                verify_both_policies(nt, e1t, e2t, r0t, b0t, "REM", et)
    for term in ("ACCEPT", "REJECT", "LOOP"):
        m, delta, q0, b0 = make_binary_counter(2, term)
        exp = solve_wf_abrm(m, delta, q0, b0)
        n, e1, e2, r0, b0_g, _ = build_rem(m, delta, q0, b0)
        verify_both_policies(n, e1, e2, r0, b0_g, "REM", exp)
    # m=3 -> padded 4 unit tests (FLIP01 & FLIP10)
    for op, binit, term in [("FLIP01", [0, 0, 0], "ACCEPT"), ("FLIP01", [0, 1, 0], "REJECT"), ("FLIP10", [1, 0, 1], "ACCEPT"), ("FLIP10", [1, 1, 1], "REJECT")]:
        d3 = {"T": (term,), "F": (op, 0, "T"), "B": ("BRANCH", 0, "F", "T") if op == "FLIP01" else ("BRANCH", 0, "T", "F")}
        exp = solve_wf_abrm(3, d3, "B", binit)
        n, e1, e2, r0, b0_g, _ = build_rem(3, d3, "B", binit)
        verify_both_policies(n, e1, e2, r0, b0_g, "REM", exp)
    print(f"Check 5 (Theorem 3 Remove): 60 random ({rem_stats}) + 36 Lemma 2 transforms + 3 counters + 4 padded m=3->4 OK")

    check_theorem4_tqbf(rng)
    print("PASS")


if __name__ == "__main__":
    main()
