"""Finite exact-integer sanity check for D-Threshold-VD in P (JGAA 18(4):603-631, 2014).

Pure integer arithmetic only (no float, complex, Div, FloorDiv, Pow, or RShift).
Tests the exact polynomial-time algorithm from PROOF.md against
exhaustive brute force on:
  1. 1,200 deterministic random D-Threshold-VD instances (including non-threshold G[X],
     sparse/medium/dense cross edges, split-partition moves in X and Y, and sizes
     up to |X|<=6, |Y|<=8), verifying exact optimum AND reconstructed witness Z!
  2. Targeted boundary instances: empty X, empty Y, cliques, independent sets,
     stars, threshold graphs with twin blocks, forced split-swaps (a_X, b_X, a_Y, b_Y),
     and the tricky tie-reordering / alternating-run cases.
  3. Exact-state-count bound check: len(after_I[p]), len(after_K[p]) <= 7*n + 3.
  4. Threshold Vertex Deletion iterative compression sanity check on 80 random graphs.

This is a finite sanity check only, not a proof of the universal theorem.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult, ast.BitAnd, ast.BitOr, ast.BitXor, ast.LShift)
    allowed_augops = (ast.Add, ast.Sub)
    allowed_unops = (ast.Not, ast.USub, ast.Invert)
    banned_names = {
        "eval", "exec", "compile", "float", "complex", "pow", "divmod",
        "round", "abs", "__import__", "input", "globals", "locals", "vars",
    }
    banned_attrs = {"__subclasses__", "__globals__", "__builtins__", "__code__"}
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_augops):
                raise AssertionError("Disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_unops):
                raise AssertionError("Disallowed UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                fconsts = fconsts + 1
            elif tname == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                bad_names = bad_names + 1
            if node.id == "open":
                open_calls = open_calls + 1
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_attrs:
                bad_attrs = bad_attrs + 1
    if not imports.issubset(allowed_imports):
        raise AssertionError("Disallowed imports: " + str(sorted(imports)))
    if fconsts != 0 or cconsts != 0 or open_calls != 1 or bad_names != 0 or bad_attrs != 0:
        raise AssertionError("AST audit failure")
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0"
        + " nodes=" + str(nodes)
    )


def lcg_next(state):
    # Pure-int 32-bit LCG (mask to 31 bits using BitAnd)
    s = (state * 1103515245 + 12345) & 2147483647
    return s


def lcg_range(state, n):
    # Rejection sampling with zero modulo/division!
    if n <= 1:
        return (state, 0)
    mask = 1
    while mask < n:
        mask = (mask << 1)
    mask = mask - 1
    while True:
        r = 0
        bit = 1
        while bit < mask + 1:
            state = lcg_next(state)
            if state & 65536:
                r = r | bit
            bit = bit << 1
        if r < n:
            return (state, r)


def lcg_bit(state, thresh256):
    state = lcg_next(state)
    b = 0
    bit = 1
    while bit < 256:
        state = lcg_next(state)
        if state & 65536:
            b = b | bit
        bit = bit << 1
    return (state, b < thresh256)


def is_threshold_induced(verts, adj):
    rem = set(verts)
    while rem:
        k = len(rem) - 1
        found = None
        for v in rem:
            d = len(adj[v] & rem)
            if d == 0 or d == k:
                found = v
                break
        if found is None:
            return False
        rem.remove(found)
    return True


def is_forb_free_2k2_c4_p4(verts, adj):
    """Independent 4-vertex brute check for {2K_2, C_4, P_4}-freeness."""
    vs = list(verts)
    m = len(vs)
    i = 0
    while i < m:
        j = i + 1
        while j < m:
            k = j + 1
            while k < m:
                l = k + 1
                while l < m:
                    q = (vs[i], vs[j], vs[k], vs[l])
                    degs = []
                    ec = 0
                    for a in range(4):
                        d = 0
                        for b in range(4):
                            if a != b and q[b] in adj[q[a]]:
                                d = d + 1
                        degs.append(d)
                        ec = ec + d
                    degs.sort()
                    # ec is 2*|E|: 2K2 has ec=4, degs=[1,1,1,1]; P4 has ec=6, degs=[1,1,2,2]; C4 has ec=8, degs=[2,2,2,2]
                    if (ec == 4 and degs == [1, 1, 1, 1]) or (ec == 6 and degs == [1, 1, 2, 2]) or (ec == 8 and degs == [2, 2, 2, 2]):
                        return False
                    l = l + 1
                k = k + 1
            j = j + 1
        i = i + 1
    return True


def canonical_split(verts, adj):
    rem = set(verts)
    K = []
    I = []
    while rem:
        k = len(rem) - 1
        found = None
        for v in rem:
            d = len(adj[v] & rem)
            if d == 0:
                I.append(v)
                found = v
                break
            elif d == k:
                K.append(v)
                found = v
                break
        if found is None:
            return None
        rem.remove(found)
    return (K, I)


def is_chain(I_list, K_set, adj):
    i = 0
    while i < len(I_list):
        ni = adj[I_list[i]] & K_set
        j = i + 1
        while j < len(I_list):
            nj = adj[I_list[j]] & K_set
            if not (ni <= nj or nj <= ni):
                return False
            j = j + 1
        i = i + 1
    return True


def build_blocks(I_list, K_list, adj):
    Kset = set(K_list)
    Iset = set(I_list)
    I_groups = {}
    for u in I_list:
        key = frozenset(adj[u] & Kset)
        I_groups.setdefault(key, []).append(u)
    K_groups = {}
    for v in K_list:
        key = frozenset(adj[v] & Iset)
        K_groups.setdefault(key, []).append(v)
    Ig = sorted(I_groups.items(), key=lambda x: -len(x[0]))
    Kg = sorted(K_groups.items(), key=lambda x: len(x[0]))
    blocks = []
    i = 0
    j = 0
    k_placed = 0
    while i < len(Ig) or j < len(Kg):
        if i < len(Ig) and (len(K_list) - len(Ig[i][0]) == k_placed):
            blocks.append(("I", Ig[i][1]))
            i = i + 1
        elif j < len(Kg):
            blocks.append(("K", Kg[j][1]))
            k_placed = k_placed + len(Kg[j][1])
            j = j + 1
        else:
            raise AssertionError("Not a chain graph")
    return blocks


def opp(tp):
    return "K" if tp == "I" else "I"


def solve_chain_vd(IX, KX, I0, K0, adj, n_total, max_state_seen):
    if not is_chain(IX, set(KX), adj):
        return (-1, [])
    BX = build_blocks(IX, KX, adj)
    T = len(BX)
    nslots = 2 * T + 1
    slot_type = ["G"] * nslots
    slot_verts = [set() for _ in range(nslots)]
    K_before = [set() for _ in range(nslots)]
    K_after = [set() for _ in range(nslots)]
    I_before = [set() for _ in range(nslots)]
    I_after = [set() for _ in range(nslots)]
    t = 0
    while t < T:
        tp, vs = BX[t]
        s = 2 * t + 1
        slot_type[s] = tp
        slot_verts[s] = set(vs)
        t = t + 1
    s = 0
    while s < nslots:
        t = 0
        while t < T:
            tp, vs = BX[t]
            pos = 2 * t + 1
            if tp == "K":
                if pos < s:
                    K_before[s].update(vs)
                elif pos > s:
                    K_after[s].update(vs)
            else:
                if pos < s:
                    I_before[s].update(vs)
                elif pos > s:
                    I_after[s].update(vs)
            t = t + 1
        s = s + 1

    K0set = set(K0)
    I0set = set(I0)
    I_ord = sorted(I0, key=lambda u: -len(adj[u] & K0set))
    a = len(I_ord)
    K_alpha = {k: len(adj[k] & I0set) for k in K0}
    cuts = sorted({0, a} | set(K_alpha.values()))
    M = len(cuts) - 1

    ranges = {}
    for u in I0:
        nb = adj[u]
        cs = [idx for idx in range(nslots) if (not (nb & K_before[idx])) and (K_after[idx] <= nb)]
        ranges[u] = (cs[0], cs[-1]) if cs else None
    for k in K0:
        nb = adj[k]
        cs = [idx for idx in range(nslots) if (I_before[idx] <= nb) and (not (nb & I_after[idx]))]
        ranges[k] = (cs[0], cs[-1]) if cs else None

    def best_slice(tp, vs, s1, sub1, s2):
        ot = opp(tp)
        free_vs = []
        in_slot = {}
        for v in vs:
            rv = ranges[v]
            if rv is None:
                continue
            lo = rv[0] if rv[0] > s1 else s1
            hi = rv[1] if rv[1] < s2 else s2
            if lo > hi:
                continue
            if lo == hi and slot_type[lo] == ot:
                nb = frozenset(adj[v] & slot_verts[lo])
                d = in_slot.setdefault(lo, {})
                d.setdefault(nb, []).append(v)
            else:
                free_vs.append(v)

        def chain_ok(x, y):
            if x is None or y is None:
                return True
            return (x >= y) if tp == "I" else (x <= y)

        def run_chain(pts, start_s):
            dc = {start_s: (0, [])}
            ordered = sorted(pts.items(), key=(lambda x: -len(x[0])) if tp == "I" else (lambda x: len(x[0])))
            for nb, vlist in ordered:
                best_w = -1
                best_picked = None
                for sub, (val, picked) in dc.items():
                    if chain_ok(sub, nb) and val > best_w:
                        best_w = val
                        best_picked = picked
                if best_w >= 0:
                    nw = best_w + len(vlist)
                    cur = dc.get(nb)
                    if cur is None or nw > cur[0]:
                        dc[nb] = (nw, best_picked + vlist)
            return dc

        if s1 == s2:
            if slot_type[s1] != ot:
                return {sub1: (len(free_vs), free_vs)}
            dc = run_chain(in_slot.get(s1, {}), sub1)
            return {es: (len(free_vs) + val, free_vs + picked) for es, (val, picked) in dc.items()}
        else:
            tot = len(free_vs)
            tot_vs = list(free_vs)
            for slot_id, pts in in_slot.items():
                if slot_id == s1:
                    bw = -1
                    bp = []
                    for val, picked in run_chain(pts, sub1).values():
                        if val > bw:
                            bw = val
                            bp = picked
                    tot = tot + bw
                    tot_vs = tot_vs + bp
                elif slot_id < s2:
                    bw = -1
                    bp = []
                    for val, picked in run_chain(pts, None).values():
                        if val > bw:
                            bw = val
                            bp = picked
                    tot = tot + bw
                    tot_vs = tot_vs + bp
            if slot_type[s2] != ot:
                return {None: (tot, tot_vs)}
            dc2 = run_chain(in_slot.get(s2, {}), None)
            return {es: (tot + val, tot_vs + picked) for es, (val, picked) in dc2.items()}

    after_I = {0: {(0, None): (0, [])}}
    after_K = {}
    p = 0
    while p <= M:
        if p >= 1:
            ai = {}
            q = 0
            while q < p:
                vs_I = I_ord[cuts[q]:cuts[p]]
                for (s1, sub1), (val1, pk1) in after_K[q].items():
                    s2 = s1
                    while s2 < nslots:
                        res = best_slice("I", vs_I, s1, sub1, s2)
                        for sub2, (add, pk2) in res.items():
                            nv = val1 + add
                            key = (s2, sub2)
                            cur = ai.get(key)
                            if cur is None or nv > cur[0]:
                                ai[key] = (nv, pk1 + pk2)
                        s2 = s2 + 1
                q = q + 1
            if len(ai) > 7 * n_total + 3:
                raise AssertionError("State bound exceeded in after_I")
            if len(ai) > max_state_seen[0]:
                max_state_seen[0] = len(ai)
            after_I[p] = ai
        ak = {}
        q = 0
        while q <= p:
            vs_K = [k for k in K0 if cuts[q] <= K_alpha[k] <= cuts[p]]
            for (s1, sub1), (val1, pk1) in after_I[q].items():
                s2 = s1
                while s2 < nslots:
                    res = best_slice("K", vs_K, s1, sub1, s2)
                    for sub2, (add, pk2) in res.items():
                        nv = val1 + add
                        key = (s2, sub2)
                        cur = ak.get(key)
                        if cur is None or nv > cur[0]:
                            ak[key] = (nv, pk1 + pk2)
                    s2 = s2 + 1
            q = q + 1
        if len(ak) > 7 * n_total + 3:
            raise AssertionError("State bound exceeded in after_K")
        if len(ak) > max_state_seen[0]:
            max_state_seen[0] = len(ak)
        after_K[p] = ak
        p = p + 1

    best_val = 0
    best_pk = []
    for dct in (after_I[M], after_K[M]):
        for val, pk in dct.values():
            if val > best_val:
                best_val = val
                best_pk = pk
    return (best_val, best_pk)


def valid_split_extensions(K0, I0, adj):
    seen = set()
    for a in [None] + list(K0):
        for b in [None] + list(I0):
            K = [v for v in K0 if v != a] + ([b] if b is not None else [])
            I = [u for u in I0 if u != b] + ([a] if a is not None else [])
            Ks = frozenset(K)
            Is = frozenset(I)
            key = (Ks, Is)
            if key in seen:
                continue
            seen.add(key)
            if any(not ((Ks - {v}) <= adj[v]) for v in K):
                continue
            if any((Is & adj[u]) for u in I):
                continue
            yield (K, I)


def max_dtvd_poly(X, Y, adj, max_state_seen):
    spX = canonical_split(X, adj)
    if spX is None:
        return (-1, [])
    spY = canonical_split(Y, adj)
    if spY is None:
        raise AssertionError("Y must be threshold")
    n_total = len(X) + len(Y)
    KX0, IX0 = spX
    KY0, IY0 = spY
    best_val = -1
    best_Z = []
    for KX, IX in valid_split_extensions(KX0, IX0, adj):
        KXs = set(KX)
        IXs = set(IX)
        if not is_chain(IX, KXs, adj):
            continue
        for a in [None] + list(KY0):
            for b in [None] + list(IY0):
                if a is not None and (adj[a] & IXs):
                    continue
                if b is not None and not (KXs <= adj[b]):
                    continue
                IX_aug = IX + ([a] if a is not None else [])
                KX_aug = KX + ([b] if b is not None else [])
                if not is_chain(IX_aug, set(KX_aug), adj):
                    continue
                IXa_s = set(IX_aug)
                KXa_s = set(KX_aug)
                I0 = [u for u in IY0 if u != b and not (adj[u] & IXa_s)]
                K0 = [v for v in KY0 if v != a and (KXa_s <= adj[v])]
                forced = []
                if a is not None:
                    forced.append(a)
                if b is not None:
                    forced.append(b)
                sv, pk = solve_chain_vd(IX_aug, KX_aug, I0, K0, adj, n_total, max_state_seen)
                cand = len(forced) + sv
                if cand > best_val:
                    best_val = cand
                    best_Z = forced + pk
    return (best_val, best_Z)


def max_dtvd_brute(X, Y, adj):
    if not is_threshold_induced(X, adj):
        return -1
    Xs = set(X)
    m = len(Y)
    best = 0
    full = 1 << m
    mask = 0
    while mask < full:
        cnt = 0
        sub = set(Xs)
        i = 0
        while i < m:
            if mask & (1 << i):
                sub.add(Y[i])
                cnt = cnt + 1
            i = i + 1
        if cnt > best and is_threshold_induced(sub, adj):
            best = cnt
        mask = mask + 1
    return best


def decide_dtvd_poly(X, Y, adj, max_state_seen):
    if not X:
        return False
    best_val, best_Z = max_dtvd_poly(X, Y, adj, max_state_seen)
    if best_val < 0:
        return False
    # Verify witness directly against {2K_2, C_4, P_4}-freeness and disjointness
    Zset = set(best_Z)
    if len(Zset) != best_val or not (Zset <= set(Y)):
        raise AssertionError("Invalid witness Z")
    if not is_forb_free_2k2_c4_p4(set(X) | Zset, adj):
        raise AssertionError("Witness G[X U Z] contains forbidden 2K2/C4/P4")
    return len(Y) - best_val < len(X)


def tvd_iter_comp(n, adj, k, max_state_seen):
    """O(2^k poly(n)) iterative compression for Threshold Vertex Deletion."""
    S = set()
    i = 0
    while i < n:
        X = sorted(S | {i})
        Y = [v for v in range(i + 1) if v not in X]
        if len(X) <= k:
            S = set(X)
        else:
            # Guess X0 subset of X to retain, run D-Threshold-VD on (G_i - X0, X \ X0)
            m = len(X)
            found = None
            mask = 0
            full = 1 << m
            while mask < full and found is None:
                X0 = set()
                Xrem = []
                j = 0
                while j < m:
                    if mask & (1 << j):
                        X0.add(X[j])
                    else:
                        Xrem.append(X[j])
                    j = j + 1
                if len(X0) <= k:
                    if not Xrem:
                        if is_threshold_induced(Y, adj):
                            found = set(X0)
                    else:
                        # In G_i - X0, we keep X0 deleted and remove X_keep = Xrem from Y's complement!
                        # Wait: in D-Threshold-VD, the protected set is Xrem, and we delete X' subset of Y
                        # such that |X'| < |Xrem| (i.e., |X0| + |X'| <= k).
                        val, pk = max_dtvd_poly(Xrem, Y, adj, max_state_seen)
                        if val >= 0 and len(Y) - val < len(Xrem):
                            Xprime = set(Y) - set(pk)
                            found = X0 | Xprime
                mask = mask + 1
            if found is None or len(found) > k:
                return False
            S = found
        i = i + 1
    return True


def tvd_brute(n, adj, k):
    all_v = set(range(n))
    full = 1 << n
    mask = 0
    while mask < full:
        cnt = 0
        rem = set()
        i = 0
        while i < n:
            if mask & (1 << i):
                cnt = cnt + 1
            else:
                rem.add(i)
            i = i + 1
        if cnt <= k and is_threshold_induced(rem, adj):
            return True
        mask = mask + 1
    return False


def gen_threshold_edges(state, verts, adj):
    order = list(verts)
    i = len(order) - 1
    while i > 0:
        state, j = lcg_range(state, i + 1)
        order[i], order[j] = order[j], order[i]
        i = i - 1
    placed = []
    for v in order:
        state, dom = lcg_bit(state, 128)
        if dom:
            for u in placed:
                adj[v].add(u)
                adj[u].add(v)
        placed.append(v)
    return state


def main():
    audit_line = ast_self_audit(sys.argv[0])
    print(audit_line)

    state = 20261227
    max_state_seen = [0]

    # 1. Targeted boundary cases
    edge_cases = []
    # Empty X
    edge_cases.append(([], [0, 1], {0: {1}, 1: {0}}))
    # Empty Y, threshold X
    edge_cases.append(([0, 1], [], {0: {1}, 1: {0}}))
    # Empty Y, non-threshold X (P4)
    edge_cases.append(([0, 1, 2, 3], [], {0: {1}, 1: {0, 2}, 2: {1, 3}, 3: {2}}))
    # Clique X and empty Y
    adj_c = {i: set(j for j in range(5) if j != i) for i in range(5)}
    edge_cases.append(([0, 1, 2], [3, 4], adj_c))
    # Independent X and Y with cross matching (2K2)
    adj_m = {0: {2}, 1: {3}, 2: {0}, 3: {1}}
    edge_cases.append(([0, 1], [2, 3], adj_m))
    # Star plus isolated vertices
    adj_s = {0: {1, 2, 3}, 1: {0}, 2: {0}, 3: {0}, 4: set(), 5: set()}
    edge_cases.append(([0, 1], [2, 3, 4, 5], adj_s))
    # Reordering tie-case where deleting K0 vertices lets I0 reorder
    adj_t9 = {
        0: {2, 9, 10}, 1: {2, 3, 4},
        2: {0, 1, 3, 4, 7}, 3: {1, 2, 4, 6}, 4: {1, 2, 3, 5, 7},
        5: {4}, 6: {3}, 7: {2, 4, 9}, 8: {9, 10},
        9: {0, 7, 8, 10}, 10: {0, 8, 9},
    }
    edge_cases.append(([0, 1, 2, 3, 4], [5, 6, 7, 8, 9, 10], adj_t9))
    # Reordering tie-case where deleting I0 vertices lets K0 reorder
    adj_t29 = {
        0: {4, 5, 6, 7}, 1: {4, 5, 6, 7, 15}, 2: {4, 5, 6, 7, 14, 15}, 3: {4, 5, 6, 7, 14, 15},
        4: {0, 1, 2, 3, 5, 6, 7, 8, 10, 11}, 5: {0, 1, 2, 3, 4, 6, 7, 12},
        6: {0, 1, 2, 3, 4, 5, 7, 9, 10, 12}, 7: {0, 1, 2, 3, 4, 5, 6, 8, 9, 11, 12},
        8: {4, 7}, 9: {6, 7}, 10: {4, 6, 13}, 11: {4, 7, 13, 14}, 12: {5, 6, 7, 13, 14, 15},
        13: {10, 11, 12, 14, 15}, 14: {2, 3, 11, 12, 13, 15}, 15: {1, 2, 3, 12, 13, 14},
    }
    edge_cases.append(([0, 1, 2, 3, 4, 5, 6, 7], [8, 9, 10, 11, 12, 13, 14, 15], adj_t29))

    for idx, (X, Y, adj) in enumerate(edge_cases):
        # Make adj symmetric
        for u in list(adj.keys()):
            for v in list(adj[u]):
                adj.setdefault(v, set()).add(u)
        got, gz = max_dtvd_poly(X, Y, adj, max_state_seen)
        exp = max_dtvd_brute(X, Y, adj)
        if got != exp:
            raise AssertionError("Edge case failed at idx=" + str(idx))
        if got >= 0:
            if not is_forb_free_2k2_c4_p4(set(X) | set(gz), adj):
                raise AssertionError("Edge witness invalid at idx=" + str(idx))
            # Confirm lemma 1 peeling agrees with forbidden-subgraph check
            if not is_threshold_induced(set(X) | set(gz), adj):
                raise AssertionError("Peeling mismatch at idx=" + str(idx))
        _ = decide_dtvd_poly(X, Y, adj, max_state_seen)

    # 2. 1,200 random D-Threshold-VD instances
    yes_cnt = 0
    no_cnt = 0
    nonthresh_x = 0
    lem1_checks = 0
    trial = 0
    while trial < 1200:
        state, nX = lcg_range(state, 7)  # 0..6
        state, nY = lcg_range(state, 9)  # 0..8
        X = list(range(nX))
        Y = list(range(nX, nX + nY))
        adj = {v: set() for v in range(nX + nY)}
        state = gen_threshold_edges(state, Y, adj)
        state, x_is_th = lcg_bit(state, 180)
        if x_is_th:
            state = gen_threshold_edges(state, X, adj)
        else:
            i = 0
            while i < nX:
                j = i + 1
                while j < nX:
                    state, e = lcg_bit(state, 128)
                    if e:
                        adj[X[i]].add(X[j])
                        adj[X[j]].add(X[i])
                    j = j + 1
                i = i + 1
        state, p_idx = lcg_range(state, 3)
        prob = 51 if p_idx == 0 else (128 if p_idx == 1 else 205)
        for x in X:
            for y in Y:
                state, e = lcg_bit(state, prob)
                if e:
                    adj[x].add(y)
                    adj[y].add(x)

        got, gz = max_dtvd_poly(X, Y, adj, max_state_seen)
        exp = max_dtvd_brute(X, Y, adj)
        if got != exp:
            raise AssertionError("Random mismatch at trial=" + str(trial))
        if exp < 0:
            nonthresh_x = nonthresh_x + 1
            no_cnt = no_cnt + 1
        else:
            if not is_forb_free_2k2_c4_p4(set(X) | set(gz), adj):
                raise AssertionError("Witness failed 4-vertex check at trial=" + str(trial))
            lem1_checks = lem1_checks + 1
            if nY - exp < nX:
                yes_cnt = yes_cnt + 1
            else:
                no_cnt = no_cnt + 1
        dec_got = decide_dtvd_poly(X, Y, adj, max_state_seen)
        dec_exp = (exp >= 0 and nY - exp < nX) if X else False
        if dec_got != dec_exp:
            raise AssertionError("Decision mismatch at trial=" + str(trial))
        trial = trial + 1

    # 3. TVD iterative compression check on 80 random graphs (n=4..8, k=0..3)
    tvd_yes = 0
    tvd_no = 0
    t = 0
    while t < 80:
        state, n = lcg_range(state, 5)
        n = n + 4
        state, k = lcg_range(state, 4)
        adj = {v: set() for v in range(n)}
        i = 0
        while i < n:
            j = i + 1
            while j < n:
                state, e = lcg_bit(state, 128)
                if e:
                    adj[i].add(j)
                    adj[j].add(i)
                j = j + 1
            i = i + 1
        got = tvd_iter_comp(n, adj, k, max_state_seen)
        exp = tvd_brute(n, adj, k)
        if got != exp:
            raise AssertionError("TVD mismatch at t=" + str(t))
        if exp:
            tvd_yes = tvd_yes + 1
        else:
            tvd_no = tvd_no + 1
        t = t + 1

    print(
        "JGAA339_PUSH_OK"
        + " edge_cases=" + str(len(edge_cases))
        + " random=1200"
        + " yes=" + str(yes_cnt)
        + " no=" + str(no_cnt)
        + " nonthresh_x=" + str(nonthresh_x)
        + " wit_2k2c4p4_ok=" + str(lem1_checks)
        + " max_states=" + str(max_state_seen[0])
        + " tvd_ic=80(yes=" + str(tvd_yes) + ",no=" + str(tvd_no) + ")"
        + " ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
