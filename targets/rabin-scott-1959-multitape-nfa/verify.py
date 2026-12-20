"""Exact zero-float verifier for rabin-scott-1959-multitape-nfa/PROOF.md."""
import ast
import itertools
import random
from fractions import Fraction


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_types = ("fl" + "oat", "comp" + "lex")
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            bad.append(("num_const", node.lineno, node.value))
        elif isinstance(node, ast.Name) and node.id in bad_types:
            bad.append(("num_call", node.lineno, node.id))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append(("div", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                bad.append(("neg_pow", node.lineno))
    assert not bad, f"AST audit failed: {bad}"


def fdiv(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def check_exponents(gamma_num, gamma_den, label):
    gamma = Fraction(gamma_num, gamma_den)
    assert Fraction(0) < gamma <= Fraction(1)
    if label == "WXXZ24":
        assert Fraction(2371552, 1000000) < 3 - gamma
    elif label == "Strassen":
        assert 7**100 < 2**281
    for k in (1, 2, 3, 4, 5, 10):
        eta = fdiv(gamma, Fraction(k + 1) + 2 * gamma)
        rho = (1 + gamma) * eta
        eps = gamma * eta
        # Lemma 3.2 (1)-(4)
        assert Fraction(0) < eta < rho < Fraction(1)
        assert rho + (k - 1) * eta < rho + k * eta < gamma <= Fraction(1)
        t_back_1 = rho + k * eta - gamma
        t_back_2 = eta + 1 - gamma - k
        t_heavy = rho + (k - 1) * eta - 1
        t_rec_1 = (k - 1) * eta - 1
        t_rec_2 = k * (eta - 1)
        t_bdry = -eta
        t_phA = -gamma * eta
        t_phB = eta - rho
        t_prep = -gamma
        assert t_back_1 == t_phA == t_phB == -eps
        assert t_back_2 <= -eps
        assert t_heavy < -eps
        assert t_rec_1 < -eps
        assert t_rec_2 < -eps
        assert t_bdry <= -eps
        assert t_prep <= -eps
        if k == 2 and label == "WXXZ24":
            assert eps > Fraction(9276, 100000)
            assert Fraction(4) - eps < Fraction(39073, 10000)
        if k == 2 and label == "Strassen":
            assert eps > Fraction(1068, 100000)
            assert Fraction(4) - eps < Fraction(39894, 10000)
        if k == 3 and label == "WXXZ24":
            assert eps > Fraction(7511, 100000)
            assert Fraction(5) - eps < Fraction(49249, 10000)
        if k == 3 and label == "Strassen":
            assert eps > Fraction(824, 100000)
            assert Fraction(5) - eps < Fraction(49918, 10000)
    print(f"  Suite 1 ({label}): OK for k in (1,2,3,4,5,10)")


def bool_mm(A, B):
    n = len(A)
    m = len(A[0])
    p = len(B[0])
    C = [[0] * p for _ in range(n)]
    for u in range(n):
        row = A[u]
        for w in range(m):
            if not row[w]:
                continue
            brow = B[w]
            for j in range(p):
                if brow[j]:
                    C[u][j] = 1
    return C


def bool_closure(A):
    n = len(A)
    E = [[1 if i == j or A[i][j] else 0 for j in range(n)] for i in range(n)]
    step = 1
    while step < n:
        E = bool_mm(E, E)
        step *= 2
    return E


def alpha_of(p, m, xs):
    return tuple(xs[h][p[h] - 1] if m[h] else 0 for h in range(len(p)))


def naive_grid_dp(n, masks, trans, E_eps, s, F, xs):
    k = len(xs)
    lens = [len(x) for x in xs]
    # trans[alpha] is n x n already E_eps * A_alpha
    cells = list(itertools.product(*[range(L + 1) for L in lens]))
    cells.sort(key=sum)
    X = {p: set() for p in cells}
    zero = tuple([0] * k)
    X[zero] = {s}
    for p in cells:
        if p == zero:
            continue
        cur = set()
        for m in masks:
            q = tuple(p[h] - m[h] for h in range(k))
            if any(q[h] < 0 for h in range(k)):
                continue
            A = trans.get(alpha_of(p, m, xs))
            if A is None:
                continue
            for u in X[q]:
                for v in range(n):
                    if A[u][v]:
                        cur.add(v)
        X[p] = cur
    end = tuple(lens)
    X_end = {v for u in X[end] for v in range(n) if E_eps[u][v]}
    return bool(X_end & F), X


def verify_run(n, raw_trans, s, F, xs, run):
    """Verify explicit run [(p, state), ...] with raw transitions (incl. eps)."""
    k = len(xs)
    if not run:
        return False
    if run[0] != (tuple([0] * k), s):
        return False
    if run[-1][0] != tuple(len(x) for x in xs) or run[-1][1] not in F:
        return False
    for (p1, u), (p2, v) in zip(run, run[1:]):
        m = tuple(p2[h] - p1[h] for h in range(k))
        if any(mh not in (0, 1) for mh in m):
            return False
        alp = alpha_of(p2, m, xs)
        A = raw_trans.get(alp)
        if A is None or not A[u][v]:
            return False
    return True


def bfs_eps_path(n, eps_mat, u, v):
    if u == v:
        return [u]
    if eps_mat is None:
        return None
    vis = {u}
    q = [u]
    par = {}
    hd = 0
    while hd < len(q):
        cur = q[hd]
        hd += 1
        for nxt in range(n):
            if eps_mat[cur][nxt] and nxt not in vis:
                vis.add(nxt)
                par[nxt] = cur
                if nxt == v:
                    path = [v]
                    while path[-1] != u:
                        path.append(par[path[-1]])
                    path.reverse()
                    return path
                q.append(nxt)
    return None


def bfs_in_block(n, masks, trans, xs, bc_set, entry_cell, entry_state, target_cell, target_state):
    """BFS inside induced subgraph on bc_set union {entry_cell}."""
    k = len(xs)
    allowed = bc_set | {entry_cell}
    start = (entry_cell, entry_state)
    goal = (target_cell, target_state)
    if start == goal:
        return [start]
    vis = {start}
    q = [start]
    par = {}
    hd = 0
    while hd < len(q):
        p, u = q[hd]
        hd += 1
        for m in masks:
            np = tuple(p[h] + m[h] for h in range(k))
            if np not in allowed:
                continue
            A = trans.get(alpha_of(np, m, xs))
            if A is None:
                continue
            for v in range(n):
                if A[u][v] and (np, v) not in vis:
                    vis.add((np, v))
                    par[(np, v)] = (p, u)
                    if (np, v) == goal:
                        path = [goal]
                        while path[-1] != start:
                            path.append(par[path[-1]])
                        path.reverse()
                        return path
                    q.append((np, v))
    raise AssertionError(f"block BFS failed: {start} -> {goal}")


def algo_k_tape(n, masks, trans, E_eps, s, F, xs, t, c, R_map, raw_eps=None, K_cap=None):
    """Exact replica of Steps 0-4 of PROOF.md (k-dim grid-DAG algorithm + run recovery)."""
    k = len(xs)
    lens = [len(x) for x in xs]
    zero = tuple([0] * k)
    all_cells = list(itertools.product(*[range(L + 1) for L in lens]))
    all_cells.sort(key=sum)
    X = {p: set() for p in all_cells}
    parent = {}   # (p, v) -> ("direct", q, u) | ("sample", q, idx)
    entry = {}    # (q, idx) -> (q', w)
    stats = {"sample_hits": 0, "block_bfs_calls": 0, "fallback_cells": 0}

    # Step 0: coordinate-zero boundary faces
    X[zero] = {s}
    for p in all_cells:
        if p == zero or min(p) > 0:
            continue
        cur = set()
        for m in masks:
            q = tuple(p[h] - m[h] for h in range(k))
            if any(q[h] < 0 for h in range(k)):
                continue
            A = trans.get(alpha_of(p, m, xs))
            if A is None:
                continue
            for u in X[q]:
                for v in range(n):
                    if A[u][v]:
                        if v not in cur:
                            cur.add(v)
                            parent[(p, v)] = ("direct", q, u)
        X[p] = cur

    # Step 1: hypercube block decomposition of prod {1..L_h}
    axis_ranges = []
    for L in lens:
        rngs = []
        b = 0
        while b < L:
            e = min(L, b + t)
            rngs.append((b, e))
            b = e
        axis_ranges.append(rngs)
    blocks = list(itertools.product(*axis_ranges))
    blocks.sort(key=lambda B: sum(b for b, _ in B))

    cell_to_block = {}
    block_cells = {}
    block_bdry = {}
    for B in blocks:
        bc = list(itertools.product(*[range(b + 1, e + 1) for b, e in B]))
        bc_set = set(bc)
        block_cells[B] = bc
        for p in bc:
            cell_to_block[p] = B
        bdry = set()
        for p in bc:
            for m in masks:
                q = tuple(p[h] - m[h] for h in range(k))
                if q not in bc_set and all(q[h] >= 0 for h in range(k)):
                    assert any(q[h] == B[h][0] for h in range(k))
                    bdry.add(q)
        block_bdry[B] = bdry

    # Step 2: synchronized anti-diagonal backward sweep across ALL blocks
    vec = {}   # (B, q, idx, q') -> bitlist len n
    S = {}     # (B, q, idx, q'') -> bitlist len n for q'' in bdry
    for B in blocks:
        for q in block_cells[B]:
            for idx, u in enumerate(R_map[q]):
                v0 = [1 if w == u else 0 for w in range(n)]
                vec[(B, q, idx, q)] = v0

    max_lvl = k * t
    for lvl in range(max_lvl, k - 1, -1):
        # Gather active tuples at relative level lvl
        by_alpha = {}
        for key, bv in list(vec.items()):
            B, q, idx, qp = key
            d = sum(qp[h] - B[h][0] for h in range(k))
            if d != lvl:
                continue
            for m in masks:
                qpp = tuple(qp[h] - m[h] for h in range(k))
                if any(qpp[h] < B[h][0] for h in range(k)):
                    continue
                alp = alpha_of(qp, m, xs)
                A = trans.get(alp)
                if A is None:
                    continue
                by_alpha.setdefault(alp, []).append((B, q, idx, qpp, bv))
            del vec[key]
        # Batched Boolean MM per alpha
        for alp, items in by_alpha.items():
            A = trans[alp]
            cols = len(items)
            M = [[items[ci][4][w] for ci in range(cols)] for w in range(n)]
            res = bool_mm(A, M)
            for ci, (B, q, idx, qpp, _) in enumerate(items):
                col = [res[w][ci] for w in range(n)]
                if any(col):
                    if qpp in block_bdry[B]:
                        prev = S.get((B, q, idx, qpp))
                        if prev is None:
                            S[(B, q, idx, qpp)] = col
                        else:
                            for w in range(n):
                                if col[w]:
                                    prev[w] = 1
                    else:
                        assert cell_to_block[qpp] == B
                        prev = vec.get((B, q, idx, qpp))
                        if prev is None:
                            vec[(B, q, idx, qpp)] = col
                        else:
                            for w in range(n):
                                if col[w]:
                                    prev[w] = 1

    # Step 3: process blocks in topological order
    groups = [list(range(j, min(n, j + c))) for j in range(0, n, c)]
    g = len(groups)
    for B in blocks:
        bc = block_cells[B]
        bc_set = set(bc)
        H = {p: set() for p in bc}
        # 3.1a: push directly from boundary cells
        for qp in block_bdry[B]:
            for m in masks:
                p = tuple(qp[h] + m[h] for h in range(k))
                if p not in bc_set:
                    continue
                A = trans.get(alpha_of(p, m, xs))
                if A is None:
                    continue
                for u in X[qp]:
                    for v in range(n):
                        if A[u][v] and v not in H[p]:
                            H[p].add(v)
                            parent[(p, v)] = ("direct", qp, u)
        # 3.1b: push from reachable samples in R_q (recording entry witness)
        for q in bc:
            for idx, u in enumerate(R_map[q]):
                entry_wit = None
                for qp in block_bdry[B]:
                    sv = S.get((B, q, idx, qp))
                    if sv is not None:
                        for w in X[qp]:
                            if sv[w]:
                                entry_wit = (qp, w)
                                break
                        if entry_wit is not None:
                            break
                if entry_wit is None:
                    continue
                entry[(q, idx)] = entry_wit
                for m in masks:
                    p = tuple(q[h] + m[h] for h in range(k))
                    if p not in bc_set:
                        continue
                    A = trans.get(alpha_of(p, m, xs))
                    if A is None:
                        continue
                    for v in range(n):
                        if A[u][v] and v not in H[p]:
                            H[p].add(v)
                            parent[(p, v)] = ("sample", q, idx)

        # 3.2: Phase A batched group-flag Boolean MMs
        L_flags = {}  # (p, m, u) -> list of group indices
        for m in masks:
            by_a = {}
            for p in bc:
                q = tuple(p[h] - m[h] for h in range(k))
                if q in bc_set:
                    alp = alpha_of(p, m, xs)
                    if alp in trans:
                        by_a.setdefault(alp, []).append(p)
            for alp, plist in by_a.items():
                A = trans[alp]
                for j in range(g):
                    Cj = groups[j]
                    # A[:, Cj] * D (|Cj| x len(plist))
                    A_sub = [[A[u][v] for v in Cj] for u in range(n)]
                    D_sub = [[0 if v in H[p] else 1 for p in plist] for v in Cj]
                    prod = bool_mm(A_sub, D_sub)
                    for pi, p in enumerate(plist):
                        for u in range(n):
                            if prod[u][pi]:
                                L_flags.setdefault((p, m, u), []).append(j)

        # 3.3: Phase B sequential topological completion (with abort fallback)
        bc_sorted = sorted(bc, key=sum)
        for p in bc_sorted:
            cur = set(H[p])
            scans = 0
            aborted = False
            for m in masks:
                if aborted:
                    break
                q = tuple(p[h] - m[h] for h in range(k))
                if q not in bc_set:
                    continue
                A = trans.get(alpha_of(p, m, xs))
                if A is None:
                    continue
                for u in X[q]:
                    if aborted:
                        break
                    for j in L_flags.get((p, m, u), ()):
                        scans += 1
                        if K_cap is not None and scans > len(masks) * n * K_cap:
                            aborted = True
                            break
                        for v in groups[j]:
                            if A[u][v] and v not in cur:
                                cur.add(v)
                                parent[(p, v)] = ("direct", q, u)
            if aborted:
                stats["fallback_cells"] += 1
                for m in masks:
                    q = tuple(p[h] - m[h] for h in range(k))
                    if q not in bc_set:
                        continue
                    A = trans.get(alpha_of(p, m, xs))
                    if A is None:
                        continue
                    for u in X[q]:
                        for v in range(n):
                            if A[u][v] and v not in cur:
                                cur.add(v)
                                parent[(p, v)] = ("direct", q, u)
            X[p] = cur

    end = tuple(lens)
    end_src = None
    for u in X[end]:
        for v in range(n):
            if E_eps[u][v] and v in F:
                end_src = (u, v)
                break
        if end_src is not None:
            break
    if end_src is None:
        return False, X, None, stats

    # Step 4: reconstruct full run via parent pointers + entry[q, idx] block BFS + eps expansion
    u_last, f_end = end_src
    # Build reversed compressed path of (cell, state) nodes
    rev_nodes = [(end, u_last)]
    cur_p, cur_v = end, u_last
    while (cur_p, cur_v) != (zero, s):
        rec = parent[(cur_p, cur_v)]
        if rec[0] == "direct":
            _, q, u = rec
            rev_nodes.append((q, u))
            cur_p, cur_v = q, u
        else:
            _, q, idx = rec
            stats["sample_hits"] += 1
            u_samp = R_map[q][idx]
            qp, w = entry[(q, idx)]
            stats["block_bfs_calls"] += 1
            seg = bfs_in_block(n, masks, trans, xs, set(block_cells[cell_to_block[q]]), qp, w, q, u_samp)
            for node in reversed(seg):
                rev_nodes.append(node)
            cur_p, cur_v = qp, w
    rev_nodes.reverse()
    # Expand E_eps prefix before each non-eps transition and final E_eps suffix
    full_run = []
    for i in range(len(rev_nodes) - 1):
        (p1, u1), (p2, v2) = rev_nodes[i], rev_nodes[i + 1]
        m = tuple(p2[h] - p1[h] for h in range(k))
        alp = alpha_of(p2, m, xs)
        # Find intermediate w with E_eps[u1][w] = 1 and raw A_alp[w][v2] = 1 (from trans if no raw passed)
        if raw_eps is None:
            if not full_run:
                full_run.append((p1, u1))
            full_run.append((p2, v2))
        else:
            raw_A = raw_eps[1][alp]
            mid = None
            for w in range(n):
                if E_eps[u1][w] and raw_A[w][v2]:
                    mid = w
                    break
            assert mid is not None
            ep = bfs_eps_path(n, raw_eps[0], u1, mid)
            assert ep is not None
            for st in ep:
                if not full_run or full_run[-1] != (p1, st):
                    full_run.append((p1, st))
            full_run.append((p2, v2))
    if not full_run:
        full_run.append((zero, s))
    if raw_eps is None:
        assert u_last == f_end
    else:
        ep_end = bfs_eps_path(n, raw_eps[0], u_last, f_end)
        assert ep_end is not None
        for st in ep_end:
            if full_run[-1] != (end, st):
                full_run.append((end, st))
    return True, X, full_run, stats


def make_random_instance(rng, k, n, sigma, lens, allow_eps, all_masks):
    masks = [m for m in itertools.product((0, 1), repeat=k) if any(m)]
    if not all_masks:
        masks = [tuple(1 if i == h else 0 for i in range(k)) for h in range(k)]
    raw_trans = {}
    for m in masks:
        sym_choices = [range(1, sigma + 1) if m[h] else (0,) for h in range(k)]
        for alp in itertools.product(*sym_choices):
            mat = [[1 if rng.randint(1, 10) <= 3 else 0 for _ in range(n)] for _ in range(n)]
            raw_trans[alp] = mat
    eps_key = tuple([0] * k)
    if allow_eps:
        raw_trans[eps_key] = [[1 if rng.randint(1, 10) <= 2 else 0 for _ in range(n)] for _ in range(n)]
        E_eps = bool_closure(raw_trans[eps_key])
    else:
        E_eps = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    trans = {alp: bool_mm(E_eps, mat) for alp, mat in raw_trans.items() if any(alp)}
    xs = [[rng.randint(1, sigma) for _ in range(L)] for L in lens]
    s = rng.randint(0, n - 1)
    F = {rng.randint(0, n - 1)}
    return masks, raw_trans, trans, E_eps, s, F, xs


def brute_bfs_eps(n, raw_trans, s, F, xs):
    """Independent BFS on full (grid, state) graph INCLUDING raw eps edges."""
    k = len(xs)
    lens = [len(x) for x in xs]
    start = (tuple([0] * k), s)
    end_p = tuple(lens)
    vis = {start}
    q = [start]
    par = {}
    hd = 0
    while hd < len(q):
        p, u = q[hd]
        hd += 1
        if p == end_p and u in F:
            run = [(p, u)]
            while (p, u) in par:
                p, u = par[(p, u)]
                run.append((p, u))
            run.reverse()
            return True, run
        for alp, A in raw_trans.items():
            np = tuple(p[h] + (1 if alp[h] else 0) for h in range(k))
            if any(np[h] > lens[h] for h in range(k)):
                continue
            if any(alp[h] and alp[h] != xs[h][p[h]] for h in range(k)):
                continue
            for v in range(n):
                if A[u][v] and (np, v) not in vis:
                    vis.add((np, v))
                    par[(np, v)] = (p, u)
                    q.append((np, v))
    return False, []


def build_eps_midpoints(n, eps_mat):
    """Build B_j and verified midpoint-witness matrices W_j for j=0..ceil(log2 n)."""
    B0 = [[1 if i == j or (eps_mat is not None and eps_mat[i][j]) else 0 for j in range(n)] for i in range(n)]
    Bs = [B0]
    Ws = [None]
    step = 1
    while step < n:
        prev = Bs[-1]
        cur = [[0] * n for _ in range(n)]
        W = [[None] * n for _ in range(n)]
        for u in range(n):
            for v in range(n):
                for w in range(n):
                    if prev[u][w] and prev[w][v]:
                        cur[u][v] = 1
                        W[u][v] = w
                        break
        Bs.append(cur)
        Ws.append(W)
        step *= 2
    return Bs, Ws


def expand_eps_midpoint(n, eps_mat, Bs, Ws, u, v, drop_witness=False):
    """Exact Step 4 k=1 expansion via B_j/W_j with missing-witness BFS fallback + cycle shortcut."""
    def rec(a, b):
        if a == b:
            return [a]
        j_hit = None
        for j, Bj in enumerate(Bs):
            if Bj[a][b]:
                j_hit = j
                break
        assert j_hit is not None
        if j_hit == 0:
            return [a, b]
        w = None if drop_witness else Ws[j_hit][a][b]
        if w is None or not (Bs[j_hit - 1][a][w] and Bs[j_hit - 1][w][b]):
            p = bfs_eps_path(n, eps_mat, a, b)
            assert p is not None
            return p
        left = rec(a, w)
        right = rec(w, b)
        return left + right[1:]

    raw = rec(u, v)
    last = {}
    out = []
    for st in raw:
        if st in last:
            idx = last[st]
            for dead in out[idx + 1:]:
                del last[dead]
            out = out[:idx + 1]
        else:
            last[st] = len(out)
            out.append(st)
    assert out[0] == u and out[-1] == v and len(out) <= n
    return out


def main():
    ast_audit(__file__)
    print("AST audit: PASS (zero float, zero complex, zero Div, zero negative Pow)")

    check_exponents(6284, 10000, "WXXZ24")
    check_exponents(19, 100, "Strassen")

    rng = random.Random(19591966)
    # Suite 2: 20 random k=2 instances (async, simultaneous, with & without eps)
    yes_cnt = 0
    samp_hits_2 = 0
    fb_hits_2 = 0
    for trial in range(20):
        n = rng.randint(3, 5)
        sigma = rng.randint(2, 3)
        lens = [rng.randint(2, 4), rng.randint(2, 4)]
        allow_eps = (trial % 2 == 1)
        all_masks = (trial % 3 != 0)
        masks, raw_t, trans, E_eps, s, F, xs = make_random_instance(rng, 2, n, sigma, lens, allow_eps, all_masks)
        raw_eps = (raw_t.get((0, 0)), raw_t)
        bfs_ok, bfs_run = brute_bfs_eps(n, raw_t, s, F, xs)
        dp_ok, X_dp = naive_grid_dp(n, masks, trans, E_eps, s, F, xs)
        assert bfs_ok == dp_ok, (trial, bfs_ok, dp_ok)
        if bfs_ok:
            yes_cnt += 1
            assert verify_run(n, raw_t, s, F, xs, bfs_run)
        t = rng.randint(1, 2)
        c = rng.randint(1, 2)
        # Full R_map: must match exact reachability on EVERY cell and return verified run!
        R_full = {p: list(range(n)) for p in itertools.product(range(lens[0] + 1), range(lens[1] + 1))}
        alg_ok, X_alg, alg_run, st_full = algo_k_tape(n, masks, trans, E_eps, s, F, xs, t, c, R_full, raw_eps=raw_eps, K_cap=n)
        assert alg_ok == dp_ok and X_alg == X_dp, (trial, alg_ok, dp_ok)
        assert st_full["fallback_cells"] == 0, st_full
        if alg_ok:
            assert verify_run(n, raw_t, s, F, xs, alg_run), (trial, alg_run)
            samp_hits_2 += st_full["sample_hits"]
        # Forced Phase B fallback (R_empty + K_cap=0): must still be exact with valid run recovery!
        R_empty = {p: [] for p in itertools.product(range(lens[0] + 1), range(lens[1] + 1))}
        fb_ok, X_fb, fb_run, st_fb = algo_k_tape(n, masks, trans, E_eps, s, F, xs, t, c, R_empty, raw_eps=raw_eps, K_cap=0)
        assert fb_ok == dp_ok and X_fb == X_dp
        fb_hits_2 += st_fb["fallback_cells"]
        if fb_ok:
            assert verify_run(n, raw_t, s, F, xs, fb_run)
        # Random subset R_map: one-sided error (zero false positives, X_sub <= X_dp everywhere)!
        R_sub = {p: [rng.randint(0, n - 1) for _ in range(rng.randint(0, 2))]
                 for p in itertools.product(range(lens[0] + 1), range(lens[1] + 1))}
        sub_ok, X_sub, sub_run, st_sub = algo_k_tape(n, masks, trans, E_eps, s, F, xs, t, c, R_sub, raw_eps=raw_eps, K_cap=0)
        assert all(X_sub[p] <= X_dp[p] for p in X_dp)
        if sub_ok:
            assert dp_ok and verify_run(n, raw_t, s, F, xs, sub_run)
            samp_hits_2 += st_sub["sample_hits"]
    assert samp_hits_2 > 0 and fb_hits_2 > 0, (samp_hits_2, fb_hits_2)
    print(f"  Suite 2 (20/20 k=2 FST/1NFA(2) incl. eps & simultaneous, {yes_cnt} YES, sample_hits={samp_hits_2}, fb={fb_hits_2}): PASS")

    # Suite 3: 10 random k=3 instances (async & simultaneous, with & without eps)
    yes3 = 0
    samp_hits_3 = 0
    for trial in range(10):
        n = rng.randint(2, 4)
        sigma = 2
        lens = [rng.randint(2, 3), rng.randint(2, 3), rng.randint(2, 3)]
        allow_eps = (trial % 2 == 1)
        all_masks = (trial >= 5)
        masks, raw_t, trans, E_eps, s, F, xs = make_random_instance(rng, 3, n, sigma, lens, allow_eps, all_masks)
        raw_eps = (raw_t.get((0, 0, 0)), raw_t)
        bfs_ok, bfs_run = brute_bfs_eps(n, raw_t, s, F, xs)
        dp_ok, X_dp = naive_grid_dp(n, masks, trans, E_eps, s, F, xs)
        assert bfs_ok == dp_ok
        if bfs_ok:
            yes3 += 1
            assert verify_run(n, raw_t, s, F, xs, bfs_run)
        R_full = {p: list(range(n)) for p in itertools.product(*[range(L + 1) for L in lens])}
        alg_ok, X_alg, alg_run, st3 = algo_k_tape(n, masks, trans, E_eps, s, F, xs, 2, 2, R_full, raw_eps=raw_eps, K_cap=n)
        assert alg_ok == dp_ok and X_alg == X_dp
        assert st3["fallback_cells"] == 0, st3
        if alg_ok:
            assert verify_run(n, raw_t, s, F, xs, alg_run)
            samp_hits_3 += st3["sample_hits"]
        R_sub = {p: [rng.randint(0, n - 1)] for p in itertools.product(*[range(L + 1) for L in lens])}
        sub_ok, X_sub, sub_run, st3s = algo_k_tape(n, masks, trans, E_eps, s, F, xs, 2, 2, R_sub, raw_eps=raw_eps, K_cap=0)
        assert all(X_sub[p] <= X_dp[p] for p in X_dp)
        if sub_ok:
            assert dp_ok and verify_run(n, raw_t, s, F, xs, sub_run)
            samp_hits_3 += st3s["sample_hits"]
    assert samp_hits_3 > 0
    print(f"  Suite 3 (10/10 k=3 3-tape/1NFA(3) incl. eps & simultaneous, {yes3} YES, sample_hits={samp_hits_3}): PASS")

    # Suite 4: Exact deterministic edge cases (FST {a^i,b^i}, eps-bridge, trailing-eps,
    # direct-entry boundary traversal, k=1 w/ & w/o eps + midpoint witness + BFS fallback, tail check)
    # 2-tape FST accepting {(a^i, b^i)} on x=aa, y=bb (YES) and x=aa, y=bbb (NO)
    masks2 = [(1, 1)]
    raw_fst = {(1, 2): [[1]]}
    E1 = [[1]]
    ok1, _, run1, _ = algo_k_tape(1, masks2, raw_fst, E1, 0, {0}, [[1, 1], [2, 2]], 1, 1,
                                  {p: [0] for p in itertools.product(range(3), range(3))}, raw_eps=(None, raw_fst))
    ok2, _, _, _ = algo_k_tape(1, masks2, raw_fst, E1, 0, {0}, [[1, 1], [2, 2, 2]], 2, 1,
                               {p: [0] for p in itertools.product(range(3), range(4))}, raw_eps=(None, raw_fst))
    assert ok1 is True and verify_run(1, raw_fst, 0, {0}, [[1, 1], [2, 2]], run1) and ok2 is False
    # 2-tape FST with eps-only bridge: q0 --(a,eps)--> q1 --(eps,eps)--> q2 --(eps,b)--> q3
    raw_ep = {
        (1, 0): [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
        (0, 0): [[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
        (0, 2): [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0]],
    }
    Ec = bool_closure(raw_ep[(0, 0)])
    tr_ep = {alp: bool_mm(Ec, mat) for alp, mat in raw_ep.items() if any(alp)}
    ok_ep, run_ep = brute_bfs_eps(4, raw_ep, 0, {3}, [[1], [2]])
    ok_ep2, _, run_ep2, _ = algo_k_tape(4, [(1, 0), (0, 1)], tr_ep, Ec, 0, {3}, [[1], [2]], 1, 2,
                                        {p: [0, 1, 2, 3] for p in itertools.product(range(2), range(2))},
                                        raw_eps=(raw_ep[(0, 0)], raw_ep))
    assert ok_ep is True and ok_ep2 is True and verify_run(4, raw_ep, 0, {3}, [[1], [2]], run_ep)
    assert verify_run(4, raw_ep, 0, {3}, [[1], [2]], run_ep2)
    # Trailing (eps, eps) from q2 to q3 at final cell
    raw_ep_end = {
        (1, 1): [[0, 1, 0], [0, 0, 0], [0, 0, 0]],
        (0, 0): [[0, 0, 0], [0, 0, 1], [0, 0, 0]],
    }
    Ec3 = bool_closure(raw_ep_end[(0, 0)])
    tr_ep3 = {alp: bool_mm(Ec3, mat) for alp, mat in raw_ep_end.items() if any(alp)}
    ok_e3, _, run_e3, _ = algo_k_tape(3, [(1, 1)], tr_ep3, Ec3, 0, {2}, [[1], [1]], 1, 2,
                                      {p: [0, 1, 2] for p in itertools.product(range(2), range(2))},
                                      raw_eps=(raw_ep_end[(0, 0)], raw_ep_end))
    assert ok_e3 is True and verify_run(3, raw_ep_end, 0, {2}, [[1], [1]], run_e3)
    # Defect 1 regression test: k=2, t=2, B={1,2}^2, path traverses d^-B: (0,0)->(0,1)->(0,2)->(1,2)->(2,2)
    # Only (0,2)->(1,2) is a direct entry into B! Verify exact recovery via entry witness & block BFS.
    raw_bdry = {
        (0, 1): [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
        (1, 0): [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 1]],
    }
    E4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    R_bdry = {p: [3] if p == (1, 2) else [] for p in itertools.product(range(3), range(3))}
    ok_b, X_b, run_b, st_b = algo_k_tape(4, [(1, 0), (0, 1)], raw_bdry, E4, 0, {3}, [[1, 1], [1, 1]], 2, 2,
                                         R_bdry, raw_eps=(None, raw_bdry), K_cap=0)
    assert ok_b is True and st_b["sample_hits"] >= 1 and verify_run(4, raw_bdry, 0, {3}, [[1, 1], [1, 1]], run_b)
    # k=1 regression tests: eps-free, eps-chain + cycle, midpoint expansion + missing-witness BFS fallback
    raw_k1_free = {(1,): [[0, 1, 0], [0, 0, 1], [0, 0, 0]], (2,): [[0, 0, 0], [0, 0, 0], [0, 0, 1]]}
    E3 = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    ok_k1f, _, run_k1f, _ = algo_k_tape(3, [(1,)], raw_k1_free, E3, 0, {2}, [[1, 1, 2]], 2, 2,
                                        {p: [0, 1, 2] for p in itertools.product(range(4))},
                                        raw_eps=(None, raw_k1_free), K_cap=3)
    assert ok_k1f is True and verify_run(3, raw_k1_free, 0, {2}, [[1, 1, 2]], run_k1f)
    # k=1 with 5-state eps-chain + back-edge cycle: 0->1->2->3->4 (and 3->1), then 4 -a-> 4
    eps5 = [[0] * 5 for _ in range(5)]
    eps5[0][1] = eps5[1][2] = eps5[2][3] = eps5[3][4] = eps5[3][1] = 1
    Ec5 = bool_closure(eps5)
    raw_k1_ep = {(0,): eps5, (1,): [[1 if i == 4 and j == 4 else 0 for j in range(5)] for i in range(5)]}
    tr_k1_ep = {(1,): bool_mm(Ec5, raw_k1_ep[(1,)])}
    Bs5, Ws5 = build_eps_midpoints(5, eps5)
    assert Bs5[-1] == Ec5
    p_mid = expand_eps_midpoint(5, eps5, Bs5, Ws5, 0, 4, drop_witness=False)
    p_fb = expand_eps_midpoint(5, eps5, Bs5, Ws5, 0, 4, drop_witness=True)
    for ep in (p_mid, p_fb):
        assert ep == [0, 1, 2, 3, 4] and all(eps5[a][b] for a, b in zip(ep, ep[1:]))
    ok_k1e, X_k1e, _, _ = algo_k_tape(5, [(1,)], tr_k1_ep, Ec5, 0, {4}, [[1, 1, 1]], 2, 2,
                                      {p: [0, 1, 2, 3, 4] for p in itertools.product(range(4))},
                                      raw_eps=(eps5, raw_k1_ep), K_cap=5)
    assert ok_k1e is True and 4 in X_k1e[(3,)]
    cur_st = 4
    k1_rev = [((3,), cur_st)]
    for pos in range(3, 0, -1):
        pred = next(u for u in X_k1e[(pos - 1,)] if tr_k1_ep[(1,)][u][cur_st])
        k1_rev.append(((pos - 1,), pred))
        cur_st = pred
    assert cur_st == 0
    k1_rev.reverse()
    k1_raw = []
    for (p1, u1), (p2, v2) in zip(k1_rev, k1_rev[1:]):
        mid = next(w for w in range(5) if Ec5[u1][w] and raw_k1_ep[(1,)][w][v2])
        ep = expand_eps_midpoint(5, eps5, Bs5, Ws5, u1, mid, drop_witness=False)
        for st in ep:
            if not k1_raw or k1_raw[-1] != (p1, st):
                k1_raw.append((p1, st))
        k1_raw.append((p2, v2))
    assert verify_run(5, raw_k1_ep, 0, {4}, [[1, 1, 1]], k1_raw)
    # Exact conservative integer hitting-set union-bound check:
    # k=2, c0=2, n=1000, Lambda=10^6, r=200 => n*Lambda=10^9, e^{20.73} > 10^9 => K <= 622 => 1-K/n >= 378/1000
    assert 271828**2073 > 10**(5 * 2073 + 900)
    assert 378**200 * 10**27 < 1000**200
    print("  Suite 4 (edge cases: FST {a^i,b^i}, eps-bridge, trailing-eps, d^-B regression, k=1 midpoint+fallback, tail check): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
