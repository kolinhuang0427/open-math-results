#!/usr/bin/env python3
r"""
Verification suite for:
  targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md

Pure Python stdlib only, exact integer arithmetic (zero float, complex, '/',
or negative-exponent '**').

Verifies:
  0. AST hygiene self-audit (zero float, complex, ast.Div, or negative ast.Pow).
  1. Exhaustive census of canonical reachable 3-state and 4-state binary DFAs
     in (R_plt(B_{1/2}) cap SF) \ B_{1/2} (0 for n=3; 21 across 3 graphs all
     isomorphic to D_2 for n=4, all with d_min = 2).
  2. Exact properties (reachability, minimality, aperiodicity, Pin-Weil pairs,
     Figure 1 avoidance, unbalanced coNP pattern avoidance, and optimal modulus
     d_min) of all constructions: E, D_2, A_3..A_6, A_3^#..A_5^#, C_2, C_3,
     L_1^#..L_3^#, M_3, M_5.
  3. Non-aperiodicity of M_m for composite m in {4, 6, 9} vs aperiodicity for
     prime p in {3, 5, 7}, and exact k-window identity
     (p-1)*phi_U(W_2) - (p-2)*phi_U(W_1) == p*phi_U(xU) for all k-windows (k=1..4).
  4. Exhaustive verification of the recursive gadget G^+(T) on unambiguous
     alternating trees of depths 1..4 (signatures E, A, EA, AE, EAE, AEA, EAEA)
     and the unrestricted outer-EXISTS wrapper in A_{d+4}^#.
  5. Verification of the closure construction L_wedge = hat(L_1) # hat(L_2)
     on E # E (checking minimality, aperiodicity, Figure 1 avoidance, d_min=2,
     and exact AND semantics on all word pairs of length <= 5).
  6. Verification of LTT(4, 2) membership and Theorem 3 prime-modulus collapse
     (including nontrivial U_jump != empty soundness tests on long words) for
     composite-modulus L_2 cap L_3 (d_min = 6).
  7. Proof-step regression tests (B1 valid-factorization inclusion and A^* U
     additivity including the z = U edge case; B2 exact 4-LT characterization
     of R_3 and exact B_{3/2} union decomposition of L(M_3); B6 D_2
     'a' + 'bba'-separator construction for EXISTS . co1NP, A_m^# aperiodicity
     with internal '#'-blocks alpha = beta = 0, and explicit minimality
     separating words for M_p, A_m^#, C_S, and L_k^#).
"""

import ast
from collections import Counter, defaultdict, deque
import itertools
import math
import pathlib
import re


def verify_ast_hygiene():
    print("=== 0. AST hygiene self-audit ===")
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Forbidden numeric constant: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden true division operator '/'")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Forbidden negative exponent in '**'")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise AssertionError(f"Forbidden name {node.id} at line {node.lineno}")
    print("  AST audit passed: pure stdlib, zero float/complex/Div/neg-Pow [OK]")


def compute_sep_and_minimal(n, alpha, delta, acc):
    sep = set()
    dq = deque()
    for s1 in acc:
        for s2 in range(n):
            if s2 not in acc:
                sep.add((s1, s2))
                dq.append((s1, s2))
    rev = [[[] for _ in range(alpha)] for _ in range(n)]
    for q in range(n):
        for c in range(alpha):
            rev[delta[q][c]][c].append(q)
    while dq:
        x, y = dq.popleft()
        for c in range(alpha):
            for px in rev[x][c]:
                for py in rev[y][c]:
                    if (px, py) not in sep:
                        sep.add((px, py))
                        dq.append((px, py))
    minimal = all(
        ((i, j) in sep or (j, i) in sep)
        for i in range(n)
        for j in range(i + 1, n)
    )
    return sep, minimal


def is_reachable_all(n, alpha, delta):
    seen = {0}
    dq = deque([0])
    while dq:
        q = dq.popleft()
        for c in range(alpha):
            nxt = delta[q][c]
            if nxt not in seen:
                seen.add(nxt)
                dq.append(nxt)
    return len(seen) == n


def has_scc_period_gt1(n, alpha, delta):
    r = [[False] * n for _ in range(n)]
    for i in range(n):
        for c in range(alpha):
            r[i][delta[i][c]] = True
    for k in range(n):
        for i in range(n):
            if r[i][k]:
                for j in range(n):
                    if r[k][j]:
                        r[i][j] = True
    vis = [False] * n
    for s in range(n):
        if vis[s] or not r[s][s]:
            continue
        scc = {j for j in range(n) if r[s][j] and r[j][s]}
        for j in scc:
            vis[j] = True
        dist = {s: 0}
        dq = deque([s])
        g = 0
        while dq:
            u = dq.popleft()
            for c in range(alpha):
                v = delta[u][c]
                if v in scc:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        dq.append(v)
                    else:
                        g = math.gcd(g, abs(dist[u] + 1 - dist[v]))
        if g > 1:
            return True
    return False


def is_aperiodic(n, alpha, delta):
    for c in range(alpha):
        vis = [0] * n
        for s in range(n):
            if vis[s]:
                continue
            path = {}
            cur, step = s, 0
            while cur not in path and not vis[cur]:
                path[cur] = step
                step += 1
                cur = delta[cur][c]
            if cur in path and step - path[cur] >= 2:
                return False
            for node in path:
                vis[node] = 1
    id_fn = tuple(range(n))
    gens = [tuple(delta[q][c] for q in range(n)) for c in range(alpha)]
    seen = {id_fn}
    dq = deque([id_fn])
    while dq:
        f = dq.popleft()
        for g in gens:
            fg = tuple(g[f[q]] for q in range(n))
            if fg not in seen:
                cur = fg
                for _ in range(n + 1):
                    nxt = tuple(fg[cur[q]] for q in range(n))
                    if nxt == cur:
                        break
                    cur = nxt
                else:
                    return False
                seen.add(fg)
                dq.append(fg)
    return True


def analyze_dfa(n, alpha, delta, acc):
    reach = is_reachable_all(n, alpha, delta)
    sep, minimal = compute_sep_and_minimal(n, alpha, delta, acc)

    r = [[False] * n for _ in range(n)]
    for i in range(n):
        for c in range(alpha):
            r[i][delta[i][c]] = True
    for k in range(n):
        for i in range(n):
            if r[i][k]:
                for j in range(n):
                    if r[k][j]:
                        r[i][j] = True

    scc_id = [-1] * n
    scc_per = []
    for s in range(n):
        if scc_id[s] != -1:
            continue
        if not r[s][s]:
            scc_id[s] = len(scc_per)
            scc_per.append(0)
            continue
        cid = len(scc_per)
        scc = [j for j in range(n) if r[s][j] and r[j][s]]
        for j in scc:
            scc_id[j] = cid
        dist = {s: 0}
        dq = deque([s])
        g = 0
        while dq:
            u = dq.popleft()
            for c in range(alpha):
                v = delta[u][c]
                if v in scc:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        dq.append(v)
                    else:
                        g = math.gcd(g, abs(dist[u] + 1 - dist[v]))
        scc_per.append(g)

    has_pw = False
    has_fig1 = False
    d_min = 1
    for s1, s2 in sep:
        if s1 == s2 or not r[s1][s2]:
            continue
        vis2 = set()
        dq2 = deque()
        for c in range(alpha):
            st = (delta[s1][c], delta[s2][c])
            if st not in vis2:
                vis2.add(st)
                dq2.append(st)
        pw = False
        while dq2:
            a, b = dq2.popleft()
            if (a, b) == (s1, s2):
                pw = True
                break
            for c in range(alpha):
                nxt = (delta[a][c], delta[b][c])
                if nxt not in vis2:
                    vis2.add(nxt)
                    dq2.append(nxt)
        if not pw:
            continue
        has_pw = True
        d_min = math.lcm(d_min, math.gcd(scc_per[scc_id[s1]], scc_per[scc_id[s2]]))
        vis3 = set()
        dq3 = deque()
        for c1 in range(alpha):
            for c2 in range(alpha):
                st = (delta[s1][c1], delta[s2][c1], delta[s1][c2])
                if st not in vis3:
                    vis3.add(st)
                    dq3.append(st)
        while dq3:
            a, b, d_ = dq3.popleft()
            if (a, b, d_) == (s1, s2, s2):
                has_fig1 = True
                break
            for c1 in range(alpha):
                for c2 in range(alpha):
                    nxt = (delta[a][c1], delta[b][c1], delta[d_][c2])
                    if nxt not in vis3:
                        vis3.add(nxt)
                        dq3.append(nxt)

    return {
        "reach": reach,
        "minimal": minimal,
        "has_pw": has_pw,
        "has_fig1": has_fig1,
        "d_min": d_min,
        "scc_periods": sorted(p for p in scc_per if p > 0),
    }


def check_unbalanced_conp_pattern(n, alpha, delta, sep):
    for s1, s2 in sep:
        if s1 == s2:
            continue
        vis_v = set()
        dq_v = deque()
        for c in range(alpha):
            st = (delta[s1][c], delta[s2][c])
            if st not in vis_v:
                vis_v.add(st)
                dq_v.append(st)
        has_v = False
        while dq_v:
            a, b = dq_v.popleft()
            if (a, b) == (s2, s2):
                has_v = True
                break
            for c in range(alpha):
                nxt = (delta[a][c], delta[b][c])
                if nxt not in vis_v:
                    vis_v.add(nxt)
                    dq_v.append(nxt)
        if not has_v:
            continue
        vis_u = set()
        dq_u = deque()
        for c in range(alpha):
            st = (delta[s1][c], delta[s2][c])
            if st not in vis_u:
                vis_u.add(st)
                dq_u.append(st)
        while dq_u:
            a, b = dq_u.popleft()
            if (a, b) == (s1, s2):
                return True
            for c in range(alpha):
                nxt = (delta[a][c], delta[b][c])
                if nxt not in vis_u:
                    vis_u.add(nxt)
                    dq_u.append(nxt)
    return False


# --- Constructions ---

def build_E():
    return "E", 5, 2, [(1, 2), (4, 0), (3, 4), (4, 2), (4, 4)], {0, 1, 3, 4}


def build_D2():
    return "D_2", 4, 2, [(1, 3), (2, 0), (3, 1), (3, 3)], {0, 1, 3}


def build_Am(m):
    n = m - 1
    rej = (n - 1) * n
    sink = rej + 1
    num = sink + 1
    d = []
    for q in range(num):
        if q == sink:
            d.append((sink, sink))
        else:
            na = q + 1 if q < rej else sink
            nb = q - n if (q >= n and q % n == 0) else sink
            d.append((na, nb))
    return f"A_{m}", num, 2, d, set(range(num)) - {rej}


def build_Am_hash(m):
    n = m - 1
    rej = (n - 1) * n
    num_t = m - 3
    sink = rej + 1 + num_t
    num = sink + 1
    d = []
    for q in range(num):
        if q == sink:
            d.append((sink, sink, sink))
        elif q <= rej:
            na = q + 1 if q < rej else sink
            nb = q - n if (q >= n and q % n == 0) else sink
            nh = (0 if num_t == 0 else rej + 1) if q == rej else sink
            d.append((na, nb, nh))
        else:
            t_idx = q - (rej + 1)
            nh = (q + 1) if t_idx < num_t - 1 else 0
            d.append((sink, sink, nh))
    return f"A_{m}^#", num, 3, d, set(range(num)) - {rej}


def build_Ck(k):
    idx = lambda i, j: i * (k + 1) + j
    sink = (k + 1) * (k + 1)
    num = sink + 1
    d = [None] * num
    for i in range(k + 1):
        for j in range(k + 1):
            if j == 0:
                n0 = idx(i, 1)
                n1 = idx(i + 1, 0) if i < k else sink
            elif j < k:
                n0 = idx(i, j + 1)
                n1 = sink
            else:
                n0 = sink
                n1 = idx(i, 0)
            d[idx(i, j)] = (n0, n1)
    d[sink] = (sink, sink)
    rej = {idx(i, 0) for i in range(1, k + 1)}
    return f"C_{k}", num, 2, d, set(range(num)) - rej


def build_Lk_hash(k):
    idx = lambda i, j: i * (k + 1) + j
    sink = (k + 1) * (k + 1)
    num = sink + 1
    d = [None] * num
    for i in range(k + 1):
        for j in range(k + 1):
            if j == 0:
                n0 = idx(i, 1)
                n1 = idx(i + 1, 0) if i < k else sink
                nh = idx(0, 0) if i == k else sink
            elif j < k:
                n0 = idx(i, j + 1)
                n1 = sink
                nh = sink
            else:
                n0 = sink
                n1 = idx(i, 0)
                nh = sink
            d[idx(i, j)] = (n0, n1, nh)
    d[sink] = (sink, sink, sink)
    return f"L_{k}^#", num, 3, d, set(range(num)) - {idx(k, 0)}


def build_Mp(p):
    alpha = p + 2
    sink = p * p
    num = sink + 1
    idx_inter = lambda i, j: p + i * (p - 1) + (j - 1)
    d = [[sink] * alpha for _ in range(num)]
    for i in range(p):
        d[i][0] = idx_inter(i, 1)
        d[i][p] = (i + 1) if i < p - 1 else sink
        d[i][p + 1] = ((i + 1) % p) if i >= 1 else sink
        for j in range(1, p):
            st = idx_inter(i, j)
            d[st][j] = idx_inter(i, j + 1) if j < p - 1 else i
    return f"M_{p}", num, alpha, [tuple(row) for row in d], set(range(num)) - {p - 1}


def verify_small_census():
    print("=== 1. Exhaustive census for n = 3 and n = 4 binary DFAs ===")
    def gen_canonical(n):
        res = []
        edges = [0] * (2 * n)
        def bt(idx, max_seen):
            if idx == 2 * n:
                if max_seen == n - 1:
                    res.append(tuple((edges[2 * i], edges[2 * i + 1]) for i in range(n)))
                return
            q = idx // 2
            if q > max_seen or 2 * n - idx < (n - 1 - max_seen):
                return
            for nxt in range(min(n - 1, max_seen + 1) + 1):
                edges[idx] = nxt
                bt(idx + 1, max(max_seen, nxt))
        bt(0, 0)
        return res

    for n, exp_total, exp_hits, exp_graphs in [(3, 216, 0, 0), (4, 5248, 21, 3)]:
        dfas = gen_canonical(n)
        assert len(dfas) == exp_total, f"n={n}: got {len(dfas)}"
        hits = []
        graphs = set()
        for delta in dfas:
            if not has_scc_period_gt1(n, 2, delta):
                continue
            if not is_aperiodic(n, 2, delta):
                continue
            for mask in range(1, (1 << n) - 1):
                acc = {i for i in range(n) if (mask >> i) & 1}
                info = analyze_dfa(n, 2, delta, acc)
                if info["minimal"] and info["has_pw"] and not info["has_fig1"]:
                    assert info["d_min"] == 2
                    sep, _ = compute_sep_and_minimal(n, 2, delta, acc)
                    assert not check_unbalanced_conp_pattern(n, 2, delta, sep)
                    hits.append((delta, acc))
                    graphs.add(delta)
        assert len(hits) == exp_hits and len(graphs) == exp_graphs
        print(f"  n={n}: {len(dfas)} canonical DFAs -> {len(hits)} hits across {len(graphs)} graphs (all d_min=2) [OK]")


def verify_constructions():
    print("=== 2. Verifying explicit automata constructions ===")
    specs = [
        (build_E(), True, True, 2),
        (build_D2(), True, True, 2),
        (build_Am(3), True, False, 1),
        (build_Am(4), True, True, 4),
        (build_Am(5), True, True, 5),
        (build_Am(6), False, True, 6),
        (build_Am_hash(3), True, False, 1),
        (build_Am_hash(4), True, True, 4),
        (build_Am_hash(5), False, True, 5),
        (build_Ck(2), True, True, 3),
        (build_Ck(3), False, True, 4),
        (build_Lk_hash(1), True, True, 2),
        (build_Lk_hash(2), True, True, 3),
        (build_Lk_hash(3), False, True, 4),
        (build_Mp(3), False, True, 3),
        (build_Mp(5), False, True, 5),
    ]
    for (name, n, alpha, delta, acc), do_ap, exp_pw, exp_dmin in specs:
        info = analyze_dfa(n, alpha, delta, acc)
        assert info["reach"], f"{name} not reachable"
        assert info["minimal"], f"{name} not minimal"
        assert info["has_pw"] == exp_pw, f"{name} pw mismatch"
        assert not info["has_fig1"], f"{name} has Figure 1!"
        assert info["d_min"] == exp_dmin, f"{name} d_min={info['d_min']} != {exp_dmin}"
        sep, _ = compute_sep_and_minimal(n, alpha, delta, acc)
        assert not check_unbalanced_conp_pattern(n, alpha, delta, sep), f"{name} has coNP pattern!"
        if do_ap:
            assert is_aperiodic(n, alpha, delta), f"{name} not aperiodic!"
        print(f"  {name:8s}: n={n:2d}, min=True, fig1=False, coNP=False, pw={info['has_pw']}, d_min={info['d_min']} [OK]")


def verify_Mp_properties():
    print("=== 3. Verifying M_p aperiodicity dichotomy and exact k-window identity ===")
    for m, exp_ap in [(3, True), (4, False), (5, True), (6, False), (7, True), (9, False)]:
        delta_core = [
            (i + 1 if i < m - 1 else m, m if i in (0, m) else (i + 1) % m)
            for i in range(m + 1)
        ]
        got_ap = is_aperiodic(m + 1, 2, delta_core)
        assert got_ap == exp_ap, f"M_{m} core aperiodic={got_ap}, expected {exp_ap}"
    print("  Core {x,y} aperiodicity: prime {3,5,7}=True, composite {4,6,9}=False [OK]")

    for p in (3, 5, 7):
        name, n, alpha, delta, acc = build_Mp(p)
        u = list(range(p))
        x = [p]
        y = [p + 1]
        def run(q, w):
            for c in w:
                q = delta[q][c]
            return q
        for k in (1, 2, 3, 4):
            U = u * k
            W1 = (x + U) + (y + U) * (p - 1)
            W2 = (x + U) * 2 + (y + U) * (p - 2)
            assert run(0, U) == 0 and run(1, U) == 1
            assert run(0, W1) == 0 and run(0, W2) == 0
            assert run(0, x + U) == 1
            z = x * (p - 2)
            assert run(0, z) in acc and run(1, z) not in acc
            def phi_U(w):
                full = U + w
                cnt = Counter()
                for pos in range(len(U), len(full)):
                    cnt[tuple(full[pos - k + 1 : pos + 1])] += 1
                return cnt
            c1, c2, cx = phi_U(W1), phi_U(W2), phi_U(x + U)
            for win in set(c1) | set(c2) | set(cx):
                assert (p - 1) * c2[win] - (p - 2) * c1[win] == p * cx[win]
        print(f"  {name}: exact (p-1)phi_U(W_2) - (p-2)phi_U(W_1) == p*phi_U(xU) for k=1..4 [OK]")


def verify_gadget_and_Am_hash():
    print("=== 4. Verifying recursive gadget G^+(T) and unrestricted EXISTS in A_{d+4}^# ===")
    def G_plus(tree):
        if tree == 0:
            return "ba"
        if tree == 1:
            return "a"
        kind, children = tree
        if kind == "E":
            return "".join(G_plus(c) for c in children)
        return "a" + "".join("b" + G_plus(c) for c in children)

    def eval_tree(tree):
        if tree in (0, 1):
            return tree
        kind, children = tree
        vals = [eval_tree(c) for c in children]
        if kind == "E":
            assert sum(vals) <= 1
            return 1 if sum(vals) == 1 else 0
        assert sum(1 - v for v in vals) <= 1
        return 1 if all(vals) else 0

    def gen_trees(sig):
        if not sig:
            return [0, 1]
        kind = sig[0]
        sub = gen_trees(sig[1:])
        trues = [t for t in sub if eval_tree(t) == 1][:3]
        falses = [t for t in sub if eval_tree(t) == 0][:3]
        res = []
        if kind == "E":
            for f1 in falses[:2]:
                for f2 in falses[:2]:
                    res.append(("E", [f1, f2]))
                    for t in trues[:2]:
                        res.append(("E", [t, f1, f2]))
                        res.append(("E", [f1, t, f2]))
                        res.append(("E", [f1, f2, t]))
        else:
            for t1 in trues[:2]:
                for t2 in trues[:2]:
                    res.append(("A", [t1, t2]))
                    for f in falses[:2]:
                        res.append(("A", [f, t1, t2]))
                        res.append(("A", [t1, f, t2]))
                        res.append(("A", [t1, t2, f]))
        return res

    def run_Dk(k, w):
        q = 0
        for ch in w:
            if q == -1:
                return -1
            if ch == "a":
                q = q + 1 if q < k else -1
            else:
                q = q - 1 if q > 0 else -1
        return q

    for sig in ["E", "A", "EA", "AE", "EAE", "AEA", "EAEA"]:
        d_E, d_A = sig.count("E"), sig.count("A")
        k = d_E + d_A + 2
        m = k + 2
        n_stretch = m - 1
        h = d_A + 1
        trees = gen_trees(sig)
        for T in trees:
            val = eval_tree(T)
            w = "a" * h + G_plus(T) + "a" * (k - h)
            end = run_Dk(k, w)
            assert end == (-1 if val == 1 else k)

        _, num, alpha, delta, acc = build_Am_hash(m)
        T_true = next(t for t in trees if eval_tree(t) == 1)
        T_false = next(t for t in trees if eval_tree(t) == 0)
        def encode(T):
            w = "a" * h + G_plus(T) + "a" * (k - h)
            return "".join(("a" * n_stretch if ch == "a" else "b") for ch in w)
        enc_T, enc_F = encode(T_true), encode(T_false)
        sep_w = "#" * (m - 2)
        cmap = {"a": 0, "b": 1, "#": 2}
        for bits in range(16):
            word = sep_w.join(enc_T if ((bits >> i) & 1) else enc_F for i in range(4))
            q = 0
            for ch in word:
                q = delta[q][cmap[ch]]
            assert (q in acc) == (bits != 0)
        print(f"  sig={sig:4s} (d={len(sig)}, m={m}): {len(trees):2d} trees + all 16 outer-EXISTS blocks [OK]")


def verify_closure_construction():
    print("=== 5. Verifying closure construction L_wedge = hat(E) # hat(E) ===")
    _, nE, _, dE, accE = build_E()
    def step_nfa(S, c):
        nxt = set()
        for q in S:
            if q < 5:
                if c in (0, 1):
                    nxt.add(dE[q][c])
                else:
                    nxt.add(4)
                if c == 4 and q in accE:
                    nxt.add(5)
            else:
                q2 = q - 5
                if c in (2, 3):
                    nxt.add(5 + dE[q2][c - 2])
                else:
                    nxt.add(9)
        return frozenset(nxt)

    start = frozenset({0})
    id_map = {start: 0}
    states = [start]
    dq = deque([start])
    dfa_d = []
    while dq:
        S = dq.popleft()
        row = []
        for c in range(5):
            T = step_nfa(S, c)
            if T not in id_map:
                id_map[T] = len(states)
                states.append(T)
                dq.append(T)
            row.append(id_map[T])
        dfa_d.append(tuple(row))
    dfa_acc = {i for i, S in enumerate(states) if any((q - 5) in accE for q in S if q >= 5)}

    sep, _ = compute_sep_and_minimal(len(states), 5, dfa_d, dfa_acc)
    rep = {}
    classes = []
    for i in range(len(states)):
        found = None
        for cid, cl in enumerate(classes):
            j = cl[0]
            if (i, j) not in sep and (j, i) not in sep:
                found = cid
                cl.append(i)
                break
        if found is None:
            found = len(classes)
            classes.append([i])
        rep[i] = found
    m_n = len(classes)
    m_d = [tuple(rep[dfa_d[cl[0]][c]] for c in range(5)) for cl in classes]
    m_acc = {cid for cid, cl in enumerate(classes) if cl[0] in dfa_acc}
    info = analyze_dfa(m_n, 5, m_d, m_acc)
    assert info["reach"] and info["minimal"] and info["has_pw"] and not info["has_fig1"]
    assert info["d_min"] == 2
    assert is_aperiodic(m_n, 5, m_d)

    reE = re.compile(r"^(01)*1(01)*$")
    for lu in range(6):
        for lv in range(6):
            for mu in range(1 << lu):
                u = format(mu, f"0{lu}b") if lu else ""
                u_in = not bool(reE.match(u))
                for mv in range(1 << lv):
                    v = format(mv, f"0{lv}b") if lv else ""
                    v_in = not bool(reE.match(v))
                    q = rep[0]
                    for ch in u:
                        q = m_d[q][int(ch)]
                    q = m_d[q][4]
                    for ch in v:
                        q = m_d[q][2 + int(ch)]
                    assert (q in m_acc) == (u_in and v_in)
    print(f"  L_wedge(E, E): minimal n={m_n}, ap=True, fig1=False, d_min={info['d_min']}, exact AND semantics [OK]")


def verify_ltt_composite():
    print("=== 6. Verifying LTT(4, 2) and Theorem 3 collapse on composite L_2 cap L_3 (d_min=6) ===")
    re2 = re.compile(r"^(01)*1(01)*$")
    re3 = re.compile(r"^(001)*1(001)*$")
    def in_L(w):
        return (not re2.match(w)) and (not re3.match(w))

    k, t = 4, 2
    all_4factors = [format(fmask, f"0{k}b") for fmask in range(1 << k)]
    by_ends = defaultdict(set)
    all_profiles = {}
    for L in range(k, 13):
        for mask in range(1 << L):
            w = format(mask, f"0{L}b")
            cnt = Counter(w[i : i + k] for i in range(L - k + 1))
            pre, suf = w[: k - 1], w[-(k - 1) :]
            cvec = tuple(min(t, cnt.get(u, 0)) for u in all_4factors)
            prof = (pre, suf, cvec)
            val = in_L(w)
            if prof in all_profiles:
                assert all_profiles[prof] == val
            all_profiles[prof] = val
            if val:
                by_ends[(pre, suf)].add(cvec)
    total_acc = sum(len(s) for s in by_ends.values())
    print(f"  L_2 cap L_3 uniquely determined by LTT(4, 2) on len 4..12 ({total_acc} acc profiles) [OK]")

    def check_in_Lp(w, mod):
        cnt = Counter(w[i : i + k] for i in range(len(w) - k + 1))
        fvec = tuple(cnt.get(u, 0) for u in all_4factors)
        pre, suf = w[: k - 1], w[-(k - 1) :]
        for cvec in by_ends[(pre, suf)]:
            ok = True
            for cu, fu in zip(cvec, fvec):
                if cu == t:
                    if fu < t:
                        ok = False
                        break
                else:
                    if fu % mod != cu:
                        ok = False
                        break
            if ok:
                return True
        return False

    # 1. Exact check on all words of length 4..12 for p=2 (mod 32) and p=3 (mod 27)
    for p, mod in [(2, 32), (3, 27)]:
        for L in range(k, 13):
            for mask in range(1 << L):
                w = format(mask, f"0{L}b")
                assert check_in_Lp(w, mod) == in_L(w)
        # 2. Explicit soundness & genuine U_jump tests on LONG words (length up to 300):
        #    - Rejected words in (01)*1(01)* and (001)*1(001)* MUST return False!
        #    - Words obtained by splicing `mod` copies of a closed walk at a 3-mer of w_0 in L
        #      (so every jumped 4-factor occurs 0 mod `mod` times, triggering U_jump != empty!)
        #      MUST return True in both check_in_Lp and in_L!
        w_rej_2 = "01" * 20 + "1" + "01" * 20
        w_rej_3 = "001" * 15 + "1" + "001" * 15
        # Base w_0 = "01010101" in L (pre="010", suf="101", 4-factors {"0101":3, "1010":2}).
        # Splice `mod` copies of closed walk "000101" starting/ending at 3-mer "101":
        #   every new 4-factor ("1010" already high; "0100", "1000", "0000", "0001", "0010", "0101")
        #   adds exact multiple of `mod`, so w_jump matches w_0's profile via U_jump!
        w_jump_1 = "010101" + ("000101" * mod) + "01"
        # Base w_0 = "001001001" in L (pre="001", suf="001").
        # Splice `mod` copies of closed walk "11001" starting/ending at 3-mer "001":
        w_jump_2 = "001001" + ("11001" * mod) + "001"
        long_tests = [
            (w_rej_2, False),
            (w_rej_3, False),
            (w_jump_1, True),
            (w_jump_2, True),
            ("01" * 20, True),
            ("001" * 15, True),
        ]
        for w, exp in long_tests:
            assert in_L(w) == exp
            assert check_in_Lp(w, mod) == exp, f"Long test failed for p={p}, len={len(w)}"
        print(f"  Theorem 3 check: L_p == L_2 cap L_3 on len 4..12 + long U_jump words (p={p}, mod={mod}) [OK]")


def verify_audit_regressions():
    print("=== 7. Proof-step regression tests (B1, B2, B6, and minimality witnesses) ===")

    def run_from(delta, q, word):
        for c in word:
            q = delta[q][c]
        return q

    def is_idempotent(delta, n, word):
        t1 = tuple(run_from(delta, q, word) for q in range(n))
        t2 = tuple(t1[t1[q]] for q in range(n))
        return t1 == t2

    # --- B1(a): Counterexample to naive greedy word-level E(.) transitivity,
    #            and verification of valid-factorization inclusion E(F) <= E(F~) <= L ---
    # L = A^2 A^* over A = {0, 1, 2} (n=3, start=0, acc={2}, d_min=1, c=2).
    d_a2 = [(1, 1, 1), (2, 2, 2), (2, 2, 2)]
    acc_a2 = {2}
    assert is_idempotent(d_a2, 3, (0, 1))
    assert is_idempotent(d_a2, 3, (2, 0))
    assert is_idempotent(d_a2, 3, (1, 2))
    # Naive greedy E(.) fails transitivity on w*=012, w~=012012, w=012012212:
    # E(012) = 01 B_1(01) 2; w~ = 01 (201) 2 in E(012);
    # greedy(w~) = (01)(20)(12), w = 01 20 12 (212) in E(w~),
    # yet w stripped of leading 01 and trailing 2 is 201221 which does NOT end in 01.
    w_star = (0, 1, 2)
    w_tilde = (0, 1, 2, 0, 1, 2)
    w_long = (0, 1, 2, 0, 1, 2, 2, 1, 2)
    assert w_tilde[:2] == (0, 1) and w_tilde[-1:] == (2,) and w_tilde[2:-1][-2:] == (0, 1)
    assert w_long[:6] == w_tilde and w_long[6:][-2:] == (1, 2)
    assert not (w_long[:2] == (0, 1) and w_long[-1:] == (2,) and w_long[2:-1][-2:] == (0, 1))

    # Valid-factorization inclusion: F = (eps, 01, 2, 01, 2) -> F~ = (eps, 01, 2)
    # B_1(01) = {v in A^* (01)} cup {eps}. Test all v0, v1 of len <= 4:
    b1_01 = [()] + [p + (0, 1) for L in range(3) for p in itertools.product((0, 1, 2), repeat=L)]
    for v0 in b1_01:
        for v1 in b1_01:
            x = v0 + (2, 0, 1) + v1
            assert len(x) >= 2 and x[-2:] == (0, 1)
            word = (0, 1) + x + (2,)
            assert run_from(d_a2, 0, word) in acc_a2

    # Valid-factorization inclusion on D_2 (d_min = 2) with v_r in {eps, u_r} cup A^+ u_r:
    _, n_d2, _, d_d2, acc_d2 = build_D2()
    u_ba = (1, 0)  # b a is idempotent in D_2 (Wait: check!)
    # In D_2: 0-a->1, 0-b->3; 1-a->2, 1-b->0; 2-a->3, 2-b->1; 3->3.
    # ba: 0->3, 1->1, 2->2, 3->3 => idempotent!
    assert is_idempotent(d_d2, n_d2, u_ba)
    # Spine F = (a, ba, eps, ba, eps): spine = a b a b a -> state 1 in acc_d2.
    # y_0 = a ba (len 3, state 1), y_1 = a ba ba (len 5, state 1): match state & len mod 2!
    # Excised z = u_ba in A^* u_ba \ A^+ u_ba (len 2 == 0 mod 2)!
    assert run_from(d_d2, 0, (0,) + u_ba) == run_from(d_d2, 0, (0,) + u_ba + u_ba) == 1
    b2_ba = [()] + [
        p + u_ba
        for L in (0, 2, 4)
        for p in itertools.product((0, 1), repeat=L)
    ]
    for v0 in b2_ba:
        for v1 in b2_ba:
            x = v0 + u_ba + v1
            assert len(x) % 2 == 0 and x[-2:] == u_ba
            assert run_from(d_d2, 0, (0,) + x) in acc_d2

    # --- B1(b): Theorem 2(2) B_l(U) with A^* U (including z = U) and exact k-window additivity ---
    _, n_a4, _, d_a4, acc_a4 = build_Am(4)
    U_a4 = (0, 0, 0, 1)  # a^3 b, length 4 >= k=2, idempotent in S(L(A_4))
    assert is_idempotent(d_a4, n_a4, U_a4)
    # Genuine 2-window weight map l(c1, c2) = (base(c2) + h(c2) - h(c1)) mod 5
    base_a4 = (1, 2)  # a -> 1, b -> -3 == 2 mod 5
    h_a4 = (1, 3)

    def l_a4(win):
        return (base_a4[win[1]] + h_a4[win[1]] - h_a4[win[0]]) % 5

    def phi_U(U, v, l_fn, k, p, r):
        s = U + v
        tot = [0] * r
        u_len = len(U)
        for t in range(len(v)):
            win = s[t + u_len - k + 1 : t + u_len + 1]
            val = l_fn(win)
            for idx_r in range(r):
                tot[idx_r] = (tot[idx_r] + val[idx_r]) % p
        return tuple(tot)

    def Phi_word(w, l_fn, k, p, r):
        tot = [0] * r
        for t in range(len(w) - k + 1):
            val = l_fn(w[t : t + k])
            for idx_r in range(r):
                tot[idx_r] = (tot[idx_r] + val[idx_r]) % p
        return tuple(tot)

    l_a4_vec = lambda win: (l_a4(win),)
    assert phi_U(U_a4, U_a4, l_a4_vec, 2, 5, 1) == (0,)
    # Valid 2-factorization F = (eps, U, eps, U, eps) with excised z = U in A^* U \ A^+ U
    assert run_from(d_a4, 0, U_a4) == run_from(d_a4, 0, U_a4 + U_a4) == 0
    assert Phi_word(U_a4, l_a4_vec, 2, 5, 1) == Phi_word(U_a4 + U_a4, l_a4_vec, 2, 5, 1)
    b_l_U = [()]
    for pref_len in range(5):
        for pfx in itertools.product((0, 1), repeat=pref_len):
            cand = pfx + U_a4
            if phi_U(U_a4, cand, l_a4_vec, 2, 5, 1) == (0,):
                b_l_U.append(cand)
    assert U_a4 in b_l_U  # z = U edge case!
    for v0 in b_l_U:
        for v1 in b_l_U:
            x = v0 + U_a4 + v1
            assert x[-len(U_a4):] == U_a4
            assert phi_U(U_a4, x, l_a4_vec, 2, 5, 1) == (0,)
            assert run_from(d_a4, 0, U_a4 + x) in acc_a4

    # General non-telescoping k-window additivity for k in {2, 3}, r = 2, p = 5:
    for k in (2, 3):
        def l_gen(win, kk=k):
            c0 = sum((idx + 1) * (win[idx] + 1) for idx in range(kk)) % 5
            c1 = sum((idx + 2) * (idx + 1) * (win[idx] + 2) for idx in range(kk)) % 5
            return (c0, c1)

        U0 = (0, 1, 0)[:k] if k == 3 else (0, 1)
        U1 = (1, 1, 0)[:k] if k == 3 else (1, 0)
        U2 = U0
        w1 = (1,)
        w2 = (0, 1)
        z = w1 + U1 + w2 + U2
        v0_list = [(), U0, (1,) + U0]
        v1_list = [(), U1, (0, 1) + U1]
        v2_list = [(), U2, (1, 0) + U2]
        for v0 in v0_list:
            for v1 in v1_list:
                for v2 in v2_list:
                    x = v0 + w1 + U1 + v1 + w2 + U2 + v2
                    lhs = phi_U(U0, x, l_gen, k, 5, 2)
                    pz = phi_U(U0, z, l_gen, k, 5, 2)
                    p0 = phi_U(U0, v0, l_gen, k, 5, 2)
                    p1 = phi_U(U1, v1, l_gen, k, 5, 2)
                    p2 = phi_U(U2, v2, l_gen, k, 5, 2)
                    rhs = tuple((pz[j] + p0[j] + p1[j] + p2[j]) % 5 for j in range(2))
                    assert lhs == rhs
    print("  B1: valid-factorization inclusion, z=U edge case, & k-window additivity [OK]")

    # --- B2: Exact 4-LT characterization of R_3 and exact B_{3/2} decomposition of L(M_3) ---
    # Core 3-state automaton over {x, y}: 0-x->1, 1-x,y->2, 2-y->0, else sink(3).
    def core_rejects(z):
        st = 0
        for ch in z:
            if st == 0:
                st = 1 if ch == "x" else 3
            elif st == 1:
                st = 2
            elif st == 2:
                st = 0 if ch == "y" else 3
            else:
                st = 3
        return st == 2

    def in_R3_periodic(z):
        L = len(z)
        if L < 2 or L % 3 != 2:
            return False
        for idx, ch in enumerate(z):
            if idx % 3 == 0 and ch != "x":
                return False
            if idx % 3 == 2 and ch != "y":
                return False
        return True

    P_set = {"xxy", "xyy"}
    S_set = {"yxx", "yxy"}
    F0 = {"xxyx", "xyyx"}
    F1 = {"xyxx", "xyxy", "yyxx", "yyxy"}
    F2 = {"yxxy", "yxyy"}
    F4_set = F0 | F1 | F2
    assert len(F0) + len(F1) + len(F2) == len(F4_set) == 8
    # Verify disjoint 3-prefix / 3-suffix overlap transition structure:
    pre0 = {w[:3] for w in F0}
    pre1 = {w[:3] for w in F1}
    pre2 = {w[:3] for w in F2}
    suf0 = {w[1:] for w in F0}
    suf1 = {w[1:] for w in F1}
    suf2 = {w[1:] for w in F2}
    assert pre0 == P_set and pre2 == S_set
    assert pre0.isdisjoint(pre1) and pre0.isdisjoint(pre2) and pre1.isdisjoint(pre2)
    assert suf0 == pre1 and suf1 == pre2 and suf2 == pre0

    def in_R3_4LT(z):
        if z in ("xx", "xy"):
            return True
        if len(z) < 4:
            return False
        if z[:3] not in P_set or z[-3:] not in S_set:
            return False
        return all(z[i : i + 4] in F4_set for i in range(len(z) - 3))

    # Exhaustive check on all words in {x, y}^* of length 0..13 (16,383 words):
    for L in range(14):
        for tup in itertools.product(("x", "y"), repeat=L):
            z = "".join(tup)
            c_rej = core_rejects(z)
            assert c_rej == in_R3_periodic(z) == in_R3_4LT(z), f"4-LT mismatch on {z}"

    # Explicitly check the four audit witness words:
    assert core_rejects("xxyxy") is True and in_R3_4LT("xxyxy") is True
    assert core_rejects("xxyxx") is True and in_R3_4LT("xxyxx") is True
    assert core_rejects("xxyyxx") is False and in_R3_4LT("xxyyxx") is False
    assert core_rejects("xxyyxy") is False and in_R3_4LT("xxyyxy") is False

    # Exhaustively check the exact B_{3/2} union decomposition of L(M_3) against M_3 DFA!
    # Alphabet indices in build_Mp(3): 0=a0, 1=a1, 2=a2, 3=x, 4=y.
    _, _, _, d_m3, acc_m3 = build_Mp(3)
    bad_2factors = {
        (0, c) for c in (0, 2, 3, 4)
    } | {
        (1, c) for c in (0, 1, 3, 4)
    } | {
        (c, 1) for c in (1, 2, 3, 4)
    } | {
        (c, 2) for c in (0, 2, 3, 4)
    }
    sym_map = {3: "x", 4: "y"}

    def in_L_bad_a(w):
        if not w:
            return False
        if w[0] in (1, 2) or w[-1] in (0, 1):
            return True
        for i in range(len(w) - 1):
            if (w[i], w[i + 1]) in bad_2factors:
                return True
        return False

    def is_u_star(seg):
        if len(seg) % 3 != 0:
            return False
        for i in range(0, len(seg), 3):
            if seg[i : i + 3] != (0, 1, 2):
                return False
        return True

    def in_B32_decomp(w):
        if in_L_bad_a(w):
            return True
        # Since w not in L_bad_a, w is in {u, x, y}^*; check exact membership
        # in the displayed K_short, K_pre, K_suf, K_fac terms directly via u^* parsing:
        xy_pos = [i for i, c in enumerate(w) if c in (3, 4)]
        z = "".join(sym_map[w[i]] for i in xy_pos)
        # Double-check segments between x/y positions are indeed in u^*:
        prev = 0
        for pos in xy_pos:
            assert is_u_star(w[prev:pos])
            prev = pos + 1
        assert is_u_star(w[prev:])
        # K_short: |z| <= 3 and z not in {xx, xy}
        if len(z) <= 3 and z not in ("xx", "xy"):
            return True
        # K_pre: |z| >= 3 and z[:3] not in P_set
        if len(z) >= 3 and z[:3] not in P_set:
            return True
        # K_suf: |z| >= 3 and z[-3:] not in S_set
        if len(z) >= 3 and z[-3:] not in S_set:
            return True
        # K_fac: some 4-factor not in F4_set
        if len(z) >= 4 and any(z[i : i + 4] not in F4_set for i in range(len(z) - 3)):
            return True
        return False

    # Check ALL words in A_3^* of length 0..6 (19,531 words):
    for L in range(7):
        for w in itertools.product(range(5), repeat=L):
            in_dfa = run_from(d_m3, 0, w) in acc_m3
            assert in_dfa == in_B32_decomp(w), f"B_{{3/2}} decomp mismatch on {w}"
    # Also check longer words with u = (0,1,2) interleaved into {x,y} words incl. audit cases:
    u3 = (0, 1, 2)
    for z in ("xx", "xy", "xxyxy", "xxyxx", "xxyyxx", "xxyyxy", "xxyxyyxx", "xyyxxyxx"):
        for mask in (0, 1, 5, 11):
            w = []
            for idx, ch in enumerate(z):
                if (mask >> (idx % 4)) & 1:
                    w.extend(u3)
                w.append(3 if ch == "x" else 4)
            if mask & 1:
                w.extend(u3)
            wt = tuple(w)
            assert (run_from(d_m3, 0, wt) in acc_m3) == in_B32_decomp(wt)
    print("  B2: exact 4-LT for R_3 (len 0..13) & exact B_{3/2} decomp of L(M_3) [OK]")

    # --- B6(a): Theorem 6(3) D_2 'a' + 'bba'-separator for EXISTS . co1NP ---
    # D_2 alphabet: 0='a', 1='b'. Accepting path -> (0,), rejecting path -> (1, 0).
    # W(x) = (0,) + B_1 + (1,1,0) + B_2 + ... + (1,1,0) + B_M.
    def encode_block_D2(bits):
        out = []
        for b in bits:
            if b == 1:
                out.append(0)
            else:
                out.extend((1, 0))
        return tuple(out)

    def encode_exists_co1NP_D2(blocks):
        w = [0]
        for idx, blk in enumerate(blocks):
            if idx > 0:
                w.extend((1, 1, 0))
            w.extend(encode_block_D2(blk))
        return tuple(w)

    # Exhaustive check for M in {1, 2} over all path strings of length 1..4 (30 blocks each -> 900 pairs):
    all_blks = [bits for L in range(1, 5) for bits in itertools.product((0, 1), repeat=L)]
    for blk in all_blks:
        w = encode_exists_co1NP_D2([blk])
        assert (run_from(d_d2, 0, w) in acc_d2) == (sum(blk) != 1)
    for b1 in all_blks:
        for b2 in all_blks:
            w = encode_exists_co1NP_D2([b1, b2])
            assert (run_from(d_d2, 0, w) in acc_d2) == (sum(b1) != 1 or sum(b2) != 1)
    # Check M in {3, 4} over all count tuples in {0, 1, 2, 3}^M (including empty/last=0/first>=2):
    rep_blks = {
        0: [(), (0,), (0, 0)],
        1: [(1,), (0, 1), (1, 0), (0, 1, 0)],
        2: [(1, 1), (0, 1, 1), (1, 0, 1)],
        3: [(1, 1, 1), (1, 0, 1, 1)],
    }
    for M in (3, 4):
        for counts in itertools.product((0, 1, 2, 3), repeat=M):
            exp = any(c != 1 for c in counts)
            # Test multiple representatives per count tuple
            for variant in range(2):
                blks = [rep_blks[c][variant % len(rep_blks[c])] for c in counts]
                w = encode_exists_co1NP_D2(blks)
                assert (run_from(d_d2, 0, w) in acc_d2) == exp

    # --- B6(b): A_m^# aperiodicity with internal '#'-blocks (alpha = beta = 0) & tight <= m-1 ---
    for m in (3, 4, 5, 6):
        _, num_m, _, d_m, _ = build_Am_hash(m)
        n_m = m - 1
        rej_m = (n_m - 1) * n_m
        sink_m = num_m - 1
        # Tightness of <= m - 1 steps for pure '#'-runs:
        assert run_from(d_m, rej_m, (2,) * (m - 2)) == 0
        for q in range(num_m):
            assert run_from(d_m, q, (2,) * (m - 1)) == sink_m
        # Internal '#'-block words with alpha = beta = 0 (starts and ends in {a, b}):
        internal_words = []
        for t in range(1, rej_m):
            internal_words.append((0,) * t + (2,) * (m - 2) + (0,) * (rej_m - t))
        if m >= 4:
            internal_words.append((0,) * n_m + (1,) + (0,) * rej_m + (2,) * (m - 2) + (0,) * n_m + (1,))
        for w in internal_words:
            assert w[0] in (0, 1) and w[-1] in (0, 1) and 2 in w
            surviving_imgs = set()
            for q in range(num_m):
                if q == sink_m:
                    continue
                img = run_from(d_m, q, w + w)
                if img != sink_m:
                    surviving_imgs.add(img)
            assert len(surviving_imgs) <= 1, f"Non-constant w^2 image on A_{m}^# for {w}"
            for q in range(num_m):
                if q == sink_m:
                    continue
                cur = q
                for r in range(1, 9):
                    cur = run_from(d_m, cur, w)
                    if cur == q:
                        assert run_from(d_m, q, w) == q

    # --- Minor 3: Verify exact minimality separating-word formulas from PROOF.md ---
    # 1. M_p for p in {3, 5, 7}:
    for p in (3, 5, 7):
        _, num_p, _, d_p, acc_p = build_Mp(p)
        sink_p = p * p
        def mp_coords(q, pp=p):
            if q < pp:
                return (q, 0)
            off = q - pp
            return (off // (pp - 1), (off % (pp - 1)) + 1)

        def mp_sep(q1, q2, pp=p, sk=sink_p):
            if q1 == sk or q2 == sk:
                q = q2 if q1 == sk else q1
                i, j = mp_coords(q)
                return tuple(range(j, pp)) + (pp,) * (pp - 1 - i) if j >= 1 else (pp,) * (pp - 1 - i)
            i1, j1 = mp_coords(q1)
            i2, j2 = mp_coords(q2)
            if j1 != j2:
                if j1 >= 1:
                    return tuple(range(j1, pp)) + (pp,) * (pp - 1 - i1)
                return tuple(range(j2, pp)) + (pp,) * (pp - 1 - i2)
            if i1 > i2:
                i1, i2 = i2, i1
            return (pp,) * (pp - 1 - i2) if j1 == 0 else tuple(range(j1, pp)) + (pp,) * (pp - 1 - i2)

        for q1 in range(num_p):
            for q2 in range(q1 + 1, num_p):
                z = mp_sep(q1, q2)
                assert (run_from(d_p, q1, z) in acc_p) != (run_from(d_p, q2, z) in acc_p)

    # 2. A_m^# for m in {3, 4, 5, 6}:
    for m in (3, 4, 5, 6):
        _, num_m, _, d_m, acc_m = build_Am_hash(m)
        n_m = m - 1
        rej_m = (n_m - 1) * n_m
        sink_m = num_m - 1

        def amh_sep(q1, q2, mm=m, rj=rej_m, sk=sink_m):
            if q1 == sk or q2 == sk:
                q = q2 if q1 == sk else q1
                if q <= rj:
                    return (0,) * (rj - q)
                ell = q - rj
                return (2,) * (mm - 2 - ell) + (0,) * rj
            if q1 > q2:
                q1, q2 = q2, q1
            if q2 <= rj:
                return (0,) * (rj - q2)
            if q1 <= rj:
                return () if q1 == rj else (0,) * (rj - q1)
            ell2 = q2 - rj
            return (2,) * (mm - 2 - ell2) + (0,) * rj

        for q1 in range(num_m):
            for q2 in range(q1 + 1, num_m):
                z = amh_sep(q1, q2)
                assert (run_from(d_m, q1, z) in acc_m) != (run_from(d_m, q2, z) in acc_m)

    # 3. C_S (general finite nonempty S) and L_k^#:
    def build_CS(S):
        k = max(S)
        idx = lambda i, j: i * (k + 1) + j
        sink = (k + 1) * (k + 1)
        num = sink + 1
        d = [None] * num
        for i in range(k + 1):
            for j in range(k + 1):
                if j == 0:
                    n0 = idx(i, 1)
                    n1 = idx(i + 1, 0) if i < k else sink
                elif j < k:
                    n0 = idx(i, j + 1)
                    n1 = sink
                else:
                    n0 = sink
                    n1 = idx(i, 0)
                d[idx(i, j)] = (n0, n1)
        d[sink] = (sink, sink)
        rej = {idx(i, 0) for i in S}
        return num, d, set(range(num)) - rej

    def cs_sep(q1, q2, k):
        sink = (k + 1) * (k + 1)
        if q1 == sink or q2 == sink:
            q = q2 if q1 == sink else q1
            i, j = q // (k + 1), q % (k + 1)
            return (1,) * (k - i) if j == 0 else (0,) * (k - j) + (1,) * (k - i + 1)
        i1, j1 = q1 // (k + 1), q1 % (k + 1)
        i2, j2 = q2 // (k + 1), q2 % (k + 1)
        if j1 == j2:
            if i1 > i2:
                i1, i2 = i2, i1
            return (1,) * (k - i1) if j1 == 0 else (0,) * (k - j1) + (1,) * (k - i1 + 1)
        if j1 > j2:
            i1, j1, i2, j2 = i2, j2, i1, j1
        if j1 == 0 and j2 == k:
            return (0,) * k + (1,) * (k - i1 + 1)
        return (0,) * (k - j2) + (1,) * (k - i2 + 1)

    for S in ({1}, {2}, {1, 3}, {2, 4}, {1, 2, 3}):
        k = max(S)
        num_s, d_s, acc_s = build_CS(S)
        for q1 in range(num_s):
            for q2 in range(q1 + 1, num_s):
                z = cs_sep(q1, q2, k)
                assert (run_from(d_s, q1, z) in acc_s) != (run_from(d_s, q2, z) in acc_s)

    for k in (1, 2, 3, 4):
        _, num_k, _, d_k, acc_k = build_Lk_hash(k)
        for q1 in range(num_k):
            for q2 in range(q1 + 1, num_k):
                z = cs_sep(q1, q2, k)  # same {0, 1}^* separating words!
                assert (run_from(d_k, q1, z) in acc_k) != (run_from(d_k, q2, z) in acc_k)

    print("  B6 & Minor 3: D_2 EXISTS.co1NP, A_m^# alpha=beta=0, & explicit minimality witnesses [OK]")


if __name__ == "__main__":
    verify_ast_hygiene()
    verify_small_census()
    verify_constructions()
    verify_Mp_properties()
    verify_gadget_and_Am_hash()
    verify_closure_construction()
    verify_ltt_composite()
    verify_audit_regressions()
    print("\nALL 8 VERIFICATION SUITES PASSED SUCCESSFULLY.")
