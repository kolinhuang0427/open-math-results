"""Independent exact-arithmetic verifier for targets/komarath-1503.00275-n5-m3-comparator.

Written solely from TARGET.md, PROOF.md, and arXiv:1503.00275v2 (verify.py strictly unread).
Zero float, zero ast.Div.
"""

import ast
from collections import deque
from itertools import product
import random


def self_audit_ast(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Forbidden float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden float ref at line {node.lineno}")


# ---------------------------------------------------------------------------
# Generic finite lattice helpers
# ---------------------------------------------------------------------------
def make_lattice(elems, cover_edges):
    idx = {e: i for i, e in enumerate(elems)}
    n = len(elems)
    le = [[i == j for j in range(n)] for i in range(n)]
    for u, v in cover_edges:
        le[idx[u]][idx[v]] = True
    for k in range(n):
        for i in range(n):
            if le[i][k]:
                for j in range(n):
                    if le[k][j]:
                        le[i][j] = True
    for i in range(n):
        for j in range(n):
            if i != j:
                assert not (le[i][j] and le[j][i]), f"Cycle {elems[i]} <-> {elems[j]}"
    meet = {}
    join = {}
    for i, x in enumerate(elems):
        for j, y in enumerate(elems):
            lbs = [k for k in range(n) if le[k][i] and le[k][j]]
            mlbs = [k for k in lbs if not any(k2 != k and le[k][k2] for k2 in lbs)]
            ubs = [k for k in range(n) if le[i][k] and le[j][k]]
            mubs = [k for k in ubs if not any(k2 != k and le[k2][k] for k2 in ubs)]
            assert len(mlbs) == 1 and len(mubs) == 1, f"Not a lattice at ({x}, {y})"
            meet[(x, y)] = elems[mlbs[0]]
            join[(x, y)] = elems[mubs[0]]
    return elems, le, idx, meet, join


def make_Nr(r):
    assert r >= 5
    d = r - 3
    elems = ["0"] + [f"a{i}" for i in range(1, d + 1)] + ["c", "1"]
    edges = [("0", "a1"), ("0", "c"), ("c", "1"), (f"a{d}", "1")]
    for i in range(1, d):
        edges.append((f"a{i}", f"a{i+1}"))
    return make_lattice(elems, edges)


def product_lattice(lat1, lat2):
    e1, _, _, m1, j1 = lat1
    e2, _, _, m2, j2 = lat2
    elems = [(x, y) for x in e1 for y in e2]
    meet = {((x1, y1), (x2, y2)): (m1[(x1, x2)], m2[(y1, y2)]) for x1, y1 in elems for x2, y2 in elems}
    join = {((x1, y1), (x2, y2)): (j1[(x1, x2)], j2[(y1, y2)]) for x1, y1 in elems for x2, y2 in elems}
    return elems, meet, join


def eval_cc(meet, join, init_vals, gates):
    vals = list(init_vals)
    for i, j in gates:
        vi, vj = vals[i], vals[j]
        vals[i] = meet[(vi, vj)]
        vals[j] = join[(vi, vj)]
    return vals


# ---------------------------------------------------------------------------
# 1. Lemma 1 verification on N_5 .. N_9
# ---------------------------------------------------------------------------
def preds_Nr(r):
    d = r - 3
    alpha = lambda y: 1 if (y == "1" or y.startswith("a")) else 0
    gamma = lambda y: 1 if y in ("c", "1") else 0
    betas = {}
    for ell in range(2, d + 1):
        betas[ell] = (lambda y, L=ell: 1 if (y == "1" or (y.startswith("a") and int(y[1:]) >= L)) else 0)
    return alpha, gamma, betas


def verify_lemma1():
    for r in range(5, 10):
        d = r - 3
        elems, le, idx, meet, join = make_Nr(r)
        alpha, gamma, betas = preds_Nr(r)
        for x in elems:
            for y in elems:
                mx, jx = meet[(x, y)], join[(x, y)]
                assert alpha(mx) == (alpha(x) & alpha(y))
                assert alpha(jx) == (alpha(x) | alpha(y))
                assert gamma(mx) == (gamma(x) & gamma(y))
                assert gamma(jx) == (gamma(x) | gamma(y))
                assert (1 - alpha(mx)) == ((1 - alpha(x)) | (1 - alpha(y)))
                assert (1 - alpha(jx)) == ((1 - alpha(x)) & (1 - alpha(y)))
                assert (1 - gamma(mx)) == ((1 - gamma(x)) | (1 - gamma(y)))
                assert (1 - gamma(jx)) == ((1 - gamma(x)) & (1 - gamma(y)))
                for ell in range(2, d + 1):
                    bl = betas[ell]
                    assert bl(mx) == (bl(x) & bl(y))
                    assert bl(jx) == (bl(x) | bl(y) | (alpha(jx) & gamma(jx)))
                    assert (1 - bl(mx)) == ((1 - bl(x)) | (1 - bl(y)))
                    assert (1 - bl(jx)) == ((1 - bl(x)) & (1 - bl(y)) & ((1 - alpha(jx)) | (1 - gamma(jx))))
        for z in elems:
            for y in elems:
                if z == "0":
                    val = (1 - alpha(y)) & (1 - gamma(y))
                elif z == "c":
                    val = (1 - alpha(y)) & gamma(y)
                elif z == "1":
                    val = alpha(y) & gamma(y)
                elif z == "a1":
                    val = alpha(y) & (1 - betas[2](y)) & (1 - gamma(y))
                elif z == f"a{d}":
                    val = betas[d](y) & (1 - gamma(y))
                else:
                    ell = int(z[1:])
                    val = betas[ell](y) & (1 - betas[ell + 1](y)) & (1 - gamma(y))
                assert val == (1 if y == z else 0), f"Mismatch z={z}, y={y} in N_{r}"
    print("[PASS] Lemma 1 exact across all pairs in N_5..N_9")


# ---------------------------------------------------------------------------
# 2. Theorem 1: N_r-CCVP -> Boolean CCVP (incl. m=0, self-gates, N_5^2)
# ---------------------------------------------------------------------------
def reduce_Nr_to_bool_cc(r, z, r_w, init_vals, gates):
    """Exact translation of PROOF.md lines 78-100."""
    d = r - 3
    alpha, gamma, betas = preds_Nr(r)
    h_map = {"a": alpha, "g": gamma, "ab": lambda y: 1 - alpha(y), "gb": lambda y: 1 - gamma(y)}
    for ell in range(2, d + 1):
        h_map[f"b{ell}"] = betas[ell]
        h_map[f"bb{ell}"] = lambda y, L=ell: 1 - betas[L](y)

    if len(gates) == 0:
        return [1 if init_vals[0] == z else 0], [], 0

    b_init = []
    b_gates = []

    def alloc(vals):
        start = len(b_init)
        b_init.extend(vals)
        return start

    def emit_prefix(hname, t):
        hf = h_map[hname]
        base = alloc([hf(y) for y in init_vals])
        neg = hname in ("ab", "gb")
        for s in range(t):
            i_s, j_s = gates[s]
            if i_s == j_s:
                continue
            if neg:
                b_gates.append((base + j_s, base + i_s))
            else:
                b_gates.append((base + i_s, base + j_s))
        return base

    def emit_beta(ell):
        bf = betas[ell]
        base = alloc([bf(y) for y in init_vals])
        for t, (i_t, j_t) in enumerate(gates):
            if i_t == j_t:
                continue
            At = emit_prefix("a", t + 1)
            Gt = emit_prefix("g", t + 1)
            at_line = At + j_t
            gt_line = Gt + j_t
            b_gates.append((at_line, gt_line))
            b_gates.append((base + i_t, base + j_t))
            b_gates.append((at_line, base + j_t))
        return base

    def emit_betabar(ell):
        bbf = h_map[f"bb{ell}"]
        base = alloc([bbf(y) for y in init_vals])
        for t, (i_t, j_t) in enumerate(gates):
            if i_t == j_t:
                continue
            Abt = emit_prefix("ab", t + 1)
            Gbt = emit_prefix("gb", t + 1)
            abt_line = Abt + j_t
            gbt_line = Gbt + j_t
            b_gates.append((abt_line, gbt_line))
            b_gates.append((base + j_t, base + i_t))
            b_gates.append((base + j_t, gbt_line))
        return base

    if z == "0":
        lits = ["ab", "gb"]
    elif z == "c":
        lits = ["ab", "g"]
    elif z == "1":
        lits = ["a", "g"]
    elif z == "a1":
        lits = ["a", "bb2", "gb"]
    elif z == f"a{d}":
        lits = [f"b{d}", "gb"]
    else:
        ell = int(z[1:])
        lits = [f"b{ell}", f"bb{ell+1}", "gb"]

    # Reserve wire 0 as dummy w'_1 initialized to 0
    out_dummy = alloc([0])
    outs = []
    for hn in lits:
        if hn in ("a", "g", "ab", "gb"):
            blk = emit_prefix(hn, len(gates))
        elif hn.startswith("bb"):
            blk = emit_betabar(int(hn[2:]))
        else:
            blk = emit_beta(int(hn[1:]))
        outs.append(blk)  # line 0 inside block

    o1 = outs[0]
    for oq in outs[1:]:
        b_gates.append((o1, oq))
    b_gates.append((o1, out_dummy))
    return b_init, b_gates, out_dummy


def verify_theorem1():
    b_meet = {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 1}
    b_join = {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 1}
    rng = random.Random(20261214)

    # Test N_5, N_6, N_7 across all z, including m=0 and self-gates
    for r in (5, 6, 7):
        elems, _, _, meet, join = make_Nr(r)
        # m = 0 case
        for z in elems:
            for y0 in elems:
                bi, bg, oi = reduce_Nr_to_bool_cc(r, z, 2, [y0, "0"], [])
                assert eval_cc(b_meet, b_join, bi, bg)[oi] == (1 if y0 == z else 0)
        # Random circuits (incl. self-gates)
        for trial in range(15):
            r_w = rng.randint(2, 5)
            m = rng.randint(1, 12)
            init_vals = [rng.choice(elems) for _ in range(r_w)]
            gates = []
            for _ in range(m):
                i = rng.randrange(r_w)
                j = rng.randrange(r_w)  # allows self-gates
                gates.append((i, j))
            true_out = eval_cc(meet, join, init_vals, gates)[0]
            for z in elems:
                bi, bg, oi = reduce_Nr_to_bool_cc(r, z, r_w, init_vals, gates)
                got = eval_cc(b_meet, b_join, bi, bg)[oi]
                exp = 1 if true_out == z else 0
                assert got == exp, f"Thm 1 fail r={r} z={z} trial={trial}: got {got} exp {exp}"
                # Check size bounds from PROOF.md L102:
                assert len(bi) <= 1 + 3 * (2 * m + 1) * r_w
                assert len(bg) <= 3 * (2 * m * m + 4 * m) + 3

    # Test N_5 x N_5 product lattice coordinatewise reduction
    lat5 = make_Nr(5)
    e5, _, _, m5, j5 = lat5
    p_elems, p_meet, p_join = product_lattice((e5, None, None, m5, j5), (e5, None, None, m5, j5))
    for trial in range(10):
        r_w = rng.randint(2, 4)
        m = rng.randint(1, 8)
        inits = [rng.choice(p_elems) for _ in range(r_w)]
        gates = [(rng.randrange(r_w), rng.randrange(r_w)) for _ in range(m)]
        true_out = eval_cc(p_meet, p_join, inits, gates)[0]
        for z in (true_out, rng.choice(p_elems)):
            b1, g1, o1 = reduce_Nr_to_bool_cc(5, z[0], r_w, [v[0] for v in inits], gates)
            b2, g2, o2 = reduce_Nr_to_bool_cc(5, z[1], r_w, [v[1] for v in inits], gates)
            off = len(b1)
            comb_init = b1 + b2
            comb_gates = g1 + [(a + off, b + off) for a, b in g2] + [(o1, o2 + off)]
            got = eval_cc(b_meet, b_join, comb_init, comb_gates)[o1]
            assert got == (1 if true_out == z else 0)

    # Test reverse direction CC -> (N_5, z)-CC (incl. z=0 De Morgan dual)
    for z in e5:
        for trial in range(10):
            r_w = rng.randint(2, 4)
            m = rng.randint(1, 8)
            bi = [rng.randint(0, 1) for _ in range(r_w)]
            bg = [(rng.randrange(r_w), rng.randrange(r_w)) for _ in range(m)]
            exp = eval_cc(b_meet, b_join, bi, bg)[0]
            if z != "0":
                li = ["1" if b == 1 else "0" for b in bi] + [z]
                lg = list(bg) + [(0, r_w)]
                got = 1 if eval_cc(m5, j5, li, lg)[0] == z else 0
            else:
                li = ["0" if b == 1 else "1" for b in bi]
                lg = [(b, a) for a, b in bg]
                got = 1 if eval_cc(m5, j5, li, lg)[0] == "0" else 0
            assert got == exp
    print("[PASS] Theorem 1 exact (N_5..N_7, m=0, self-gates, N_5^2, reverse CC->(N_5,z)-CC)")


# ---------------------------------------------------------------------------
# 3. Theorem 2: (N_r, z)-SkewCC = L (wire-DAG, syntactic & semantic skewness)
# ---------------------------------------------------------------------------
def build_wire_dag(r_w, gates):
    """Returns (verts, cur_wires, gate_info, w1_fin, can_reach_out, syn_used_and)."""
    cur = [("init", i) for i in range(r_w)]
    verts = list(cur)
    ginfo = []  # list of (t, a, b, u, v, is_local_skew)
    adj = {w: [] for w in verts}
    for t, (i_t, j_t) in enumerate(gates):
        if i_t == j_t:
            continue
        a, b = cur[i_t], cur[j_t]
        u, v = ("u", t), ("v", t)
        verts.extend([u, v])
        adj[u] = []
        adj[v] = []
        adj[a].append(u); adj[a].append(v)
        adj[b].append(u); adj[b].append(v)
        is_skew = (a[0] == "init") or (b[0] == "init")
        ginfo.append((t, a, b, u, v, is_skew))
        cur[i_t] = u
        cur[j_t] = v
    w1_fin = cur[0]
    # Reverse BFS for semantic reachability to w1_fin
    rev = {w: [] for w in verts}
    for w in verts:
        for nb in adj[w]:
            rev[nb].append(w)
    can_reach = {w1_fin}
    q = deque([w1_fin])
    while q:
        x = q.popleft()
        for p in rev[x]:
            if p not in can_reach:
                can_reach.add(p)
                q.append(p)
    # Syntactic used AND: u_t == w1_fin or line i_t touched later
    syn_used = set()
    active_gates = [(t, i, j) for t, (i, j) in enumerate(gates) if i != j]
    for idx_g, (t, i, j) in enumerate(active_gates):
        u = ("u", t)
        if u == w1_fin or any(i in (i2, j2) for _, i2, j2 in active_gates[idx_g + 1:]):
            syn_used.add(u)
    return verts, ginfo, w1_fin, can_reach, syn_used


def solve_skew_Nr_logspace(r, z, init_vals, gates):
    """Exact implementation of Theorem 2's out-degree-<=1 G_h and G_{beta_ell} reachability."""
    d = r - 3
    alpha, gamma, betas = preds_Nr(r)
    verts, ginfo, w1_fin, _, _ = build_wire_dag(len(init_vals), gates)

    def val_init(w):
        assert w[0] == "init"
        return init_vals[w[1]]

    def build_Gh(hf, extra_s_edges=None):
        s_edges = set()
        out = {w: None for w in verts}
        for w in verts:
            if w[0] == "init" and hf(val_init(w)) == 1:
                s_edges.add(w)
        for t, a, b, u, v, is_skew in ginfo:
            if is_skew:
                if b[0] == "init":
                    q, p = b, a
                else:
                    q, p = a, b
                if hf(val_init(q)) == 1:
                    assert out[p] is None and out[q] is None
                    out[p] = u
                    out[q] = v
                else:
                    assert out[p] is None
                    out[p] = v
            else:
                assert out[a] is None and out[b] is None
                out[a] = v
                out[b] = v
        if extra_s_edges is not None:
            s_edges |= extra_s_edges
        return s_edges, out

    def reaches(s_edges, out, target):
        for start in s_edges:
            cur = start
            steps = 0
            while cur is not None:
                if cur == target:
                    return True
                cur = out[cur]
                steps += 1
                assert steps <= len(verts) + 1
        return False

    sa, oa = build_Gh(alpha)
    sg, og = build_Gh(gamma)
    a_bit = 1 if reaches(sa, oa, w1_fin) else 0
    g_bit = 1 if reaches(sg, og, w1_fin) else 0

    b_bits = {}
    for ell in range(2, d + 1):
        extra = set()
        for t, a, b, u, v, is_skew in ginfo:
            if reaches(sa, oa, v) and reaches(sg, og, v):
                extra.add(v)
        sb, ob = build_Gh(betas[ell], extra_s_edges=extra)
        b_bits[ell] = 1 if reaches(sb, ob, w1_fin) else 0

    if z == "0":
        return (1 - a_bit) & (1 - g_bit)
    if z == "c":
        return (1 - a_bit) & g_bit
    if z == "1":
        return a_bit & g_bit
    if z == "a1":
        return a_bit & (1 - b_bits[2]) & (1 - g_bit)
    if z == f"a{d}":
        return b_bits[d] & (1 - g_bit)
    ell = int(z[1:])
    return b_bits[ell] & (1 - b_bits[ell + 1]) & (1 - g_bit)


def verify_theorem2():
    rng = random.Random(20261215)
    # Build random circuits that are semantically skew (possibly with DEAD non-skew gates!)
    tested_sem_only = 0
    for r in (5, 6):
        elems, _, _, meet, join = make_Nr(r)
        for trial in range(40):
            r_w = rng.randint(3, 6)
            m = rng.randint(0, 12)
            init_vals = [rng.choice(elems) for _ in range(r_w)]
            # Generate skew gates + occasional dead non-skew gates
            gates = []
            # Track which lines are still unmodified
            unmod = [True] * r_w
            for _ in range(m):
                if rng.randrange(4) == 0:
                    # Insert a pair of gates on lines not touching line 0? Better: validate semantic skewness
                    i, j = rng.randrange(r_w), rng.randrange(r_w)
                else:
                    init_ls = [x for x in range(r_w) if unmod[x]]
                    if init_ls:
                        q = rng.choice(init_ls)
                        p = rng.randrange(r_w)
                        i, j = (p, q) if rng.randrange(2) == 0 else (q, p)
                    else:
                        i, j = rng.randrange(r_w), rng.randrange(r_w)
                gates.append((i, j))
                if i != j:
                    unmod[i] = False
                    unmod[j] = False
            verts, ginfo, w1_fin, can_reach, syn_used = build_wire_dag(r_w, gates)
            sem_ok = all(is_skew for _, _, _, u, _, is_skew in ginfo if u in can_reach)
            if not sem_ok:
                continue
            syn_ok = all(is_skew for _, _, _, u, _, is_skew in ginfo if u in syn_used)
            if not syn_ok:
                tested_sem_only += 1
            true_out = eval_cc(meet, join, init_vals, gates)[0]
            for z in elems:
                got = solve_skew_Nr_logspace(r, z, init_vals, gates)
                assert got == (1 if true_out == z else 0), f"Thm 2 fail r={r} z={z}"

    # Adversarial semantic-only skew circuit: non-skew AND output is dead (syntactically used by a dead gate!)
    elems5, _, _, m5, j5 = make_Nr(5)
    # lines: 0=a1, 1=c, 2=a2, 3=0
    # g0=(0,1): modifies 0,1 (skew: both initial), puts a1^c=0 on 0, a1vc=1 on 1
    # g1=(0,1): NON-SKEW (neither 0 nor 1 initial!), puts 0 on 0, 1 on 1 (dead? no, line 0 IS output -> invalid!)
    # Instead: g0=(2,3) skew, g1=(1,2) non-skew (1 is modified, 2 is modified), u_1 on line 1 touched by g2=(1,3) which never touches 0!
    adv_init = ["a1", "c", "a2", "0", "c"]
    adv_gates = [
        (0, 1),  # g0: line 0 gets a1^c=0, line 1 gets a1vc=1 (skew)
        (2, 3),  # g1: line 2 gets 0, line 3 gets a2 (skew)
        (1, 2),  # g2: NON-SKEW! u_2 on line 1, v_2 on line 2
        (1, 3),  # g3: reads u_2 on line 1 (so u_2 is syntactically used!) — neither touches line 0
    ]
    _, ginfo, _, can_reach, syn_used = build_wire_dag(5, adv_gates)
    assert all(is_skew for _, _, _, u, _, is_skew in ginfo if u in can_reach)
    assert not all(is_skew for _, _, _, u, _, is_skew in ginfo if u in syn_used)
    t_out = eval_cc(m5, j5, adv_init, adv_gates)[0]
    for z in elems5:
        assert solve_skew_Nr_logspace(5, z, adv_init, adv_gates) == (1 if t_out == z else 0)

    # Also test Claim B edge case where non-skew gate v_t reaches w1_fin!
    # g0=(1,2) skew -> 1=c, 2=a1; g1=(0,3) skew; g2=(1,2) non-skew -> v_2=a1vc=1 reaches line 0 via (0,2)
    adv2_init = ["0", "c", "a1", "0"]
    adv2_gates = [
        (1, 2),  # g0 skew: line1=0, line2=1 (wait use a1, c via constants)
        (0, 3),  # g1 skew: line0=0, line3=0
        (2, 3),  # g2 non-skew! v_2 = 1 on line 3
        (0, 3),  # g3 wait: u_3 on line 0 is non-skew! Instead put OR onto line 0: (3, 0)!
    ]
    adv2_gates[3] = (3, 0)  # v_3 on line 0 gets 3 v 0 = 1 (u_3 on line 3 is dead!)
    _, ginfo2, _, can_reach2, _ = build_wire_dag(4, adv2_gates)
    assert all(is_skew for _, _, _, u, _, is_skew in ginfo2 if u in can_reach2)
    t_out2 = eval_cc(m5, j5, adv2_init, adv2_gates)[0]
    assert t_out2 == "1"
    for z in elems5:
        assert solve_skew_Nr_logspace(5, z, adv2_init, adv2_gates) == (1 if t_out2 == z else 0)

    print(f"[PASS] Theorem 2 exact (G_h & G_beta_ell, incl. sem-only={tested_sem_only} + 2 adversarial circuits)")


# ---------------------------------------------------------------------------
# 4. Theorem 3(a) M_3-SkewCC >= CC & Theorem 3(b) modular metric contraction
# ---------------------------------------------------------------------------
def verify_theorem3():
    # M_3 = {0, a, b, c, 1}
    m3 = make_lattice(["0", "a", "b", "c", "1"], [("0", "a"), ("0", "b"), ("0", "c"), ("a", "1"), ("b", "1"), ("c", "1")])
    e3, _, _, mm, jj = m3

    # Check 10-gate Boolean comparator gadget in M_3 on all (u, v) in {0, 1}^2
    enc = {0: ("0", "0"), 1: ("a", "b")}
    for u, v in product((0, 1), repeat=2):
        ua, ub = enc[u]
        va, vb = enc[v]
        # Allocate lines: 0=ua, 1=ub, 2=va, 3=vb, 4=c, 5=c, 6=b, 7=a, 8=a, 9=b, 10=a, 11=b
        init = [ua, ub, va, vb, "c", "c", "b", "a", "a", "b", "a", "b"]
        gates = [
            (0, 3),  # 1: s1 on 3
            (1, 2),  # 2: s2 on 2
            (3, 4),  # 3: p1 on 3, q1 on 4 (skew: 4 is const c)
            (2, 5),  # 4: p2 on 2, q2 on 5 (skew: 5 is const c)
            (3, 6),  # 5: t1 on 6
            (6, 7),  # 6: (u&v)_a on 6 (skew: 7 is const a)
            (2, 8),  # 7: t2 on 8
            (8, 9),  # 8: (u&v)_b on 8 (skew: 9 is const b)
            (4, 10), # 9: (u|v)_a on 4 (skew: 10 is const a)
            (5, 11), # 10: (u|v)_b on 5 (skew: 11 is const b)
        ]
        # Verify syntactic skewness for output lines {6, 8, 4, 5}
        vals = eval_cc(mm, jj, init, gates)
        assert (vals[6], vals[8]) == enc[u & v]
        assert (vals[4], vals[5]) == enc[u | v]
        # Check syntactic skewness of every gate whose AND output is used by a later gate or is in {6,8,4,5}
        out_set = {6, 8, 4, 5}
        const_init = {4, 5, 6, 7, 8, 9, 10, 11}
        mod_lines = set()
        for t, (i, j) in enumerate(gates):
            used = (i in out_set) or any(i in g for g in gates[t + 1:])
            if used:
                assert (i in const_init and i not in mod_lines) or (j in const_init and j not in mod_lines)
            mod_lines.add(i); mod_lines.add(j)

    # Check output decoding for all z in M_3 and both out in {0, 1}
    for z in e3:
        for out in (0, 1):
            oa, ob = enc[out]
            if z != "0":
                init = ["0", oa, ob, z]
                gates = [(1, 2), (2, 3), (2, 0)]  # s on 2, s&z on 2, s&z on 0
                got = 1 if eval_cc(mm, jj, init, gates)[0] == z else 0
                assert got == out
            else:
                init = ["0", oa, ob]
                gates = [(1, 2), (2, 0)]
                got = 1 if eval_cc(mm, jj, init, gates)[0] == "0" else 0
                assert got == (1 - out)

    # Check Theorem 3(b) modular rank metric contraction on M_3, M_4, M_5, and M_3 x M_3
    def check_modular_contraction(elems, meet, join, rank_fn):
        for x in elems:
            for y in elems:
                assert rank_fn(meet[(x, y)]) + rank_fn(join[(x, y)]) == rank_fn(x) + rank_fn(y)
        d = lambda x, y: rank_fn(join[(x, y)]) - rank_fn(meet[(x, y)])
        if len(elems) <= 7:
            for u1, u2, v1, v2 in product(elems, repeat=4):
                assert d(meet[(u1, u2)], meet[(v1, v2)]) + d(join[(u1, u2)], join[(v1, v2)]) <= d(u1, v1) + d(u2, v2)
        else:
            rng = random.Random(42)
            for _ in range(500):
                u1, u2, v1, v2 = [rng.choice(elems) for _ in range(4)]
                assert d(meet[(u1, u2)], meet[(v1, v2)]) + d(join[(u1, u2)], join[(v1, v2)]) <= d(u1, v1) + d(u2, v2)

    for k in (3, 4, 5):
        ek = ["0"] + [f"a{i}" for i in range(k)] + ["1"]
        cov = [("0", f"a{i}") for i in range(k)] + [(f"a{i}", "1") for i in range(k)]
        el, _, _, mk, jk = make_lattice(ek, cov)
        rk = lambda x: 0 if x == "0" else (2 if x == "1" else 1)
        check_modular_contraction(el, mk, jk, rk)

    # M_3 x M_3
    pe, pm, pj = product_lattice((e3, None, None, mm, jj), (e3, None, None, mm, jj))
    rk3 = lambda x: 0 if x == "0" else (2 if x == "1" else 1)
    check_modular_contraction(pe, pm, pj, lambda p: rk3(p[0]) + rk3(p[1]))

    print("[PASS] Theorem 3(a) M_3-SkewCC 10-gate gadget + decoding & Theorem 3(b) modular contraction")


def main():
    self_audit_ast(__file__)
    verify_lemma1()
    verify_theorem1()
    verify_theorem2()
    verify_theorem3()
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
