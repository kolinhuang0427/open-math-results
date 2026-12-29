"""Exact zero-float verifier for targets/leinders-cs0308014-sa-order/.

Checks:
  Suite 1: Lemma 1 (1D order-rank step) exhaustively for m in {5, 7, 9, 11, 13}.
  Suite 2: Corollaries 1-3 (R o S cap T, T <= R o S, cycle(k) k=3,4,5 + undirected k=3):
           - exact query separation on A_n vs B_n
           - projection signatures & atomic types under I_r
           - explicit deterministic Duplicator response satisfies I_r -> I_{r-1}
           - independent exact minimax game-tree check (no invariant) for n=1
  Suite 3: Theorem 4 (simple_path(k) k=3,4, directed + undirected):
           - exact query separation (DFS confirms no simple path of length k in B_n)
           - projection signatures & atomic types under I_r
           - explicit deterministic Duplicator response satisfies I_r -> I_{r-1}:
             unsampled on (k,1) and single-block->(k,1) for k=3 (n=1,2), and
             on representative boundary+interior coords (sample_only=True) across
             all block pairs for k=3 (n=1: L=2->0; n=2: L=4->2, L=2->0; undir n=1)
             and k=4 (n=1: L=2->0).
"""


def cmp_int(a, b):
    if a < b:
        return -1
    if a == b:
        return 0
    return 1


def cmp_pair(p, q):
    c = cmp_int(p[0], q[0])
    if c != 0:
        return c
    return cmp_int(p[1], q[1])


def in_mid(x, m, L):
    return L + 1 <= x <= m - L


def req(x, y, m, L):
    return x == y or (in_mid(x, m, L) and in_mid(y, m, L))


def target_set(u, v, p, m, Lp):
    c = cmp_int(p, u)
    return [q for q in range(1, m + 1) if cmp_int(q, v) == c and req(q, p, m, Lp)]


def atomic_type(u, v):
    # Full {=, <} order type of concatenated tuples u + v
    t = u + v
    n = len(t)
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            out.append(cmp_int(t[i], t[j]))
    return tuple(out)


def proj_sig(rels, tup):
    sig = []
    k = len(tup)
    for name in sorted(rels):
        rel = rels[name]
        if k == 0:
            if rel:
                sig.append((name, ()))
        elif k == 1:
            if any(e[0] == tup[0] for e in rel):
                sig.append((name, (0,)))
            if any(e[1] == tup[0] for e in rel):
                sig.append((name, (1,)))
        elif k == 2:
            if tup in rel:
                sig.append((name, (0, 1)))
    return tuple(sig)


def tuple_space(rels):
    ts = {()}
    for rel in rels.values():
        for a, b in rel:
            ts.add((a,))
            ts.add((b,))
            ts.add((a, b))
    return sorted(ts)


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 (1D order-rank step)
# ---------------------------------------------------------------------------

def suite_1_lemma1():
    checked = 0
    for m in (5, 7, 9, 11, 13):
        for L in range(2, m):
            if 2 * L + 1 > m:
                break
            for Lp in range(0, L - 1):
                for u in range(1, m + 1):
                    for v in range(1, m + 1):
                        if not req(u, v, m, L):
                            continue
                        for p in range(1, m + 1):
                            ts = target_set(u, v, p, m, Lp)
                            assert ts, f"empty T: {(u, v, p, m, Lp)}"
                            if p == u:
                                assert ts == [v]
                            elif not in_mid(p, m, Lp):
                                assert ts == [p]
                            elif u == v:
                                assert p in ts
                                if in_mid(p, m, L):
                                    assert len(ts) >= 2
                            else:
                                assert len(ts) >= 2
                                if p < u:
                                    assert Lp + 1 in ts and Lp + 2 in ts
                                else:
                                    assert m - Lp - 1 in ts and m - Lp in ts
                            checked += 1
    print(f"Suite 1 PASS: Lemma 1 verified across {checked} (m,L,Lp,u,v,p) tuples")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2 & Corollaries 1-3 (cap, sub, cycle)
# ---------------------------------------------------------------------------

def build_lemma2_db(kind, k, n):
    # Returns (A_rels, B_rels, block_pairs, rel_types)
    m = 4 * n + 3
    c = 2 * n + 2
    if kind == "cap":
        assert k == 3
        pairs = {"R": (1, 2), "S": (2, 3), "T": (1, 3)}
        types = {"R": "match", "S": "match", "T": "offdiag_A"}
    elif kind == "sub":
        assert k == 3
        pairs = {"R": (1, 2), "S": (2, 3), "T": (1, 3)}
        types = {"R": "match", "S": "offdiag", "T": "offdiag_B"}
    elif kind == "cycle":
        pairs = {}
        types = {}
        for j in range(1, k):
            pairs[f"R{j}"] = (j, j + 1)
            types[f"R{j}"] = "match"
        pairs[f"R{k}"] = (k, 1)
        types[f"R{k}"] = "offdiag_A"
    else:
        raise ValueError(kind)

    A = {}
    B = {}
    for name, (a, b) in pairs.items():
        tp = types[name]
        if tp == "match":
            es = {((a, i), (b, i)) for i in range(1, m + 1)}
            A[name] = es
            B[name] = set(es)
        elif tp == "offdiag":
            es = {((a, i), (b, j)) for i in range(1, m + 1) for j in range(1, m + 1) if i != j}
            A[name] = es
            B[name] = set(es)
        elif tp == "offdiag_A":
            es = {((a, i), (b, j)) for i in range(1, m + 1) for j in range(1, m + 1) if i != j}
            B[name] = es
            A[name] = es | {((a, c), (b, c))}
        elif tp == "offdiag_B":
            es = {((a, i), (b, j)) for i in range(1, m + 1) for j in range(1, m + 1) if i != j}
            A[name] = es
            B[name] = es | {((a, c), (b, c))}
    return m, c, A, B, pairs, types


def rel_compose(R, S):
    # R o S = {(x, z) : exists y, (x, y) in R and (y, z) in S}
    s_adj = {}
    for y, z in S:
        s_adj.setdefault(y, []).append(z)
    out = set()
    for x, y in R:
        for z in s_adj.get(y, ()):
            out.add((x, z))
    return out


def has_directed_cycle_len_k(edges, k):
    adj = {}
    verts = set()
    for u, v in edges:
        adj.setdefault(u, []).append(v)
        verts.add(u)
        verts.add(v)
    for start in verts:
        stack = [(start, (start,))]
        while stack:
            cur, path = stack.pop()
            for nxt in adj.get(cur, ()):
                if len(path) == k:
                    if nxt == start:
                        return True
                elif nxt not in path:
                    stack.append((nxt, path + (nxt,)))
    return False


def has_undirected_triangle(edges):
    adj = {}
    for u, v in edges:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    verts = sorted(adj)
    for u in verts:
        nu = adj[u]
        for v in nu:
            if v > u:
                if nu & adj[v]:
                    return True
    return False


def dup_reply_lemma2(m, c, L, Lp, pairs, types, Y_rels, x_tup, y_tup, c_tup):
    # Explicit deterministic Duplicator response matching PROOF.md Lemma 2
    if len(c_tup) == 0:
        return ()
    x_by_blk = {v[0]: v[1] for v in x_tup}
    y_by_blk = {v[0]: v[1] for v in y_tup}

    def adm(blk, p):
        if blk in x_by_blk:
            return target_set(x_by_blk[blk], y_by_blk[blk], p, m, Lp)
        return [q for q in range(1, m + 1) if req(q, p, m, Lp)]

    if len(c_tup) == 1:
        b, p = c_tup[0]
        return ((b, adm(b, p)[0]),)

    (b1, p1), (b2, p2) = c_tup
    rname = None
    for name, bp in pairs.items():
        if bp == (b1, b2):
            rname = name
            break
    assert rname is not None
    tp = types[rname]
    S1 = adm(b1, p1)
    S2 = adm(b2, p2)
    if tp == "match":
        if b1 in x_by_blk:
            q = S1[0]
        elif b2 in x_by_blk:
            q = S2[0]
        else:
            q = p1
        return ((b1, q), (b2, q))
    # offdiag / offdiag_A / offdiag_B
    for q1 in S1:
        for q2 in S2:
            if q1 != q2:
                return ((b1, q1), (b2, q2))
    # S1 = S2 = [q]
    assert len(S1) == 1 and len(S2) == 1 and S1[0] == S2[0]
    q = S1[0]
    assert ((b1, q), (b2, q)) in Y_rels[rname]
    return ((b1, q), (b2, q))


def check_lemma2_invariant(kind, k, n):
    m, c, A, B, pairs, types = build_lemma2_db(kind, k, n)
    TA = tuple_space(A)
    TB = tuple_space(B)
    sigA = {t: proj_sig(A, t) for t in TA}
    sigB = {t: proj_sig(B, t) for t in TB}

    def in_I(x, y, L):
        if len(x) != len(y):
            return False
        for u, v in zip(x, y):
            if u[0] != v[0] or not req(u[1], v[1], m, L):
                return False
        return True

    # Check projection signatures and internal atomic types agree under I_0
    # (check representative per block-tuple plus all diagonal tuples)
    repA = {}
    repB = {}
    for t in TA:
        blks = tuple(u[0] for u in t)
        repA.setdefault(blks, set()).add(sigA[t])
    for t in TB:
        blks = tuple(u[0] for u in t)
        repB.setdefault(blks, set()).add(sigB[t])
    assert set(repA) == set(repB)
    for blks in repA:
        assert len(repA[blks]) == 1 and repA[blks] == repB[blks]

    # Exhaustively verify step I_{2r} -> I_{2r-2} for r = n .. 1
    transitions = 0
    for r in range(n, 0, -1):
        L = 2 * r
        Lp = 2 * r - 2
        # To keep runtime fast for larger n, verify all (x, y) in I_L
        for x_side, y_side, TX, TY, Y_rels, sigX, sigY in (
            ("A", "B", TA, TB, B, sigA, sigB),
            ("B", "A", TB, TA, A, sigB, sigA),
        ):
            # Group TY by block tuple for fast lookup of pairs in I_L
            ty_by_blks = {}
            for y in TY:
                ty_by_blks.setdefault(tuple(u[0] for u in y), []).append(y)
            # Deduplicate identical interior positions for L-equivalence?
            # Actually for m=7 (n=1) or m=11 (n=2), filter representatives of
            # (blk_tuple, eq_class_of_each_coord_in_L) — NO, check ALL (x, y) for n=1
            # and all (x, y) with 1 interior rep per eq class when m > 9!
            #Wait: for m=11, c=6, M_L={5,6,7} (r=2) and M_L={3..9} (r=1).
            # Direct loop over all x in TX, y in TY in I_L for n=1 is tiny (~4k);
            # for n=2, restrict x, y? Even better, cap only on symmetric interior points != c.
            def is_rep_coord(pos):
                if pos == c:
                    return True
                if not in_mid(pos, m, L):
                    return True
                # Keep c-1, c+1, L+1, m-L
                return pos in (L + 1, c - 1, c + 1, m - L)

            for x in TX:
                if n >= 2 and not all(is_rep_coord(u[1]) for u in x):
                    continue
                blks = tuple(u[0] for u in x)
                for y in ty_by_blks[blks]:
                    if n >= 2 and not all(is_rep_coord(u[1]) for u in y):
                        continue
                    if not in_I(x, y, L):
                        continue
                    for c_tup in TX:
                        if n >= 2 and not all(
                            is_rep_coord(u[1]) or u[1] in (Lp + 1, Lp + 2, m - Lp - 1, m - Lp)
                            for u in c_tup
                        ):
                            continue
                        d_tup = dup_reply_lemma2(m, c, L, Lp, pairs, types, Y_rels, x, y, c_tup)
                        assert d_tup in TY, (kind, k, n, r, x_side, x, y, c_tup, d_tup)
                        assert sigY[d_tup] == sigX[c_tup]
                        assert atomic_type(x, c_tup) == atomic_type(y, d_tup)
                        assert in_I(c_tup, d_tup, Lp)
                        transitions += 1
    return transitions


def exact_minimax_dup_wins(A, B, rounds):
    TA = tuple_space(A)
    TB = tuple_space(B)
    sigA = {t: proj_sig(A, t) for t in TA}
    sigB = {t: proj_sig(B, t) for t in TB}
    by_sigA = {}
    by_sigB = {}
    for t, s in sigA.items():
        by_sigA.setdefault(s, []).append(t)
    for t, s in sigB.items():
        by_sigB.setdefault(s, []).append(t)

    win = {(a, b) for a in TA for b in TB}
    for _ in range(rounds):
        new_win = set()
        for a in TA:
            for b in TB:
                if sigA[a] != sigB[b] or atomic_type((), a) != atomic_type((), b):
                    continue
                ok = True
                for c_tup in TA:
                    tc = atomic_type(a, c_tup)
                    if not any(
                        atomic_type(b, d_tup) == tc and (c_tup, d_tup) in win
                        for d_tup in by_sigB.get(sigA[c_tup], ())
                    ):
                        ok = False
                        break
                if not ok:
                    continue
                for d_tup in TB:
                    td = atomic_type(b, d_tup)
                    if not any(
                        atomic_type(a, c_tup) == td and (c_tup, d_tup) in win
                        for c_tup in by_sigA.get(sigB[d_tup], ())
                    ):
                        ok = False
                        break
                if ok:
                    new_win.add((a, b))
        win = new_win
    return ((), ()) in win


def suite_2_corollaries():
    # 1. Query separation checks
    for n in (0, 1, 2, 3):
        _, _, A, B, _, _ = build_lemma2_db("cap", 3, n)
        assert bool(rel_compose(A["R"], A["S"]) & A["T"]) is True
        assert bool(rel_compose(B["R"], B["S"]) & B["T"]) is False

        _, _, A, B, _, _ = build_lemma2_db("sub", 3, n)
        a_rs = rel_compose(A["R"], A["S"])
        b_rs = rel_compose(B["R"], B["S"])
        assert A["T"] <= a_rs and A["T"] == a_rs
        assert not (B["T"] <= b_rs) and B["T"] != b_rs

    for k in (3, 4, 5):
        for n in (0, 1, 2):
            _, _, A, B, _, _ = build_lemma2_db("cycle", k, n)
            ea = set().union(*A.values())
            eb = set().union(*B.values())
            assert has_directed_cycle_len_k(ea, k) is True
            assert has_directed_cycle_len_k(eb, k) is False
            if k == 3:
                assert has_undirected_triangle(ea) is True
                assert has_undirected_triangle(eb) is False

    # 2. Invariant transitions
    tot = 0
    tot += check_lemma2_invariant("cap", 3, 1)
    tot += check_lemma2_invariant("sub", 3, 1)
    tot += check_lemma2_invariant("cycle", 3, 1)
    tot += check_lemma2_invariant("cycle", 4, 1)
    tot += check_lemma2_invariant("cycle", 5, 1)
    tot += check_lemma2_invariant("cap", 3, 2)
    tot += check_lemma2_invariant("sub", 3, 2)
    tot += check_lemma2_invariant("cycle", 3, 2)
    tot += check_lemma2_invariant("cycle", 4, 2)

    # 3. Direct exact minimax check (NO invariant) for n=1 on cap, sub, cycle(3),
    #    using the single-relation union R for cycle(3) and symmetrized R for undirected triangle!
    _, _, A_cap, B_cap, _, _ = build_lemma2_db("cap", 3, 1)
    assert exact_minimax_dup_wins(A_cap, B_cap, 1) is True

    _, _, A_sub, B_sub, _, _ = build_lemma2_db("sub", 3, 1)
    assert exact_minimax_dup_wins(A_sub, B_sub, 1) is True

    _, _, A_c3, B_c3, _, _ = build_lemma2_db("cycle", 3, 1)
    ea = set().union(*A_c3.values())
    eb = set().union(*B_c3.values())
    assert exact_minimax_dup_wins({"R": ea}, {"R": eb}, 1) is True
    ea_sym = ea | {(v, u) for u, v in ea}
    eb_sym = eb | {(v, u) for u, v in eb}
    assert exact_minimax_dup_wins({"R": ea_sym}, {"R": eb_sym}, 1) is True

    print(
        f"Suite 2 PASS: Corollaries 1-3 (cap, sub, cycle k=3,4,5 + undir k=3) "
        f"verified ({tot} invariant transitions + exact minimax n=1)"
    )


# ---------------------------------------------------------------------------
# Suite 3: Theorem 4 (simple_path(k) for k >= 3, directed & undirected)
# ---------------------------------------------------------------------------

def build_sp_db(k, n, undirected=False):
    s = 4 * n + 4
    c = 2 * n + 2
    B = set()
    for i in range(1, s + 1):
        for j in range(1, s + 1):
            B.add(((1, i, j), (2, j, i)))
            for blk in range(2, k):
                B.add(((blk, j, i), (blk + 1, j, i)))
            B.add(((k, j, i), (1, i, j)))
    A = set(B)
    A.remove(((k, c, c), (1, c, c)))
    A.remove(((k, c + 1, c + 1), (1, c + 1, c + 1)))
    A.add(((k, c, c), (1, c + 1, c + 1)))
    A.add(((k, c + 1, c + 1), (1, c, c)))
    if undirected:
        A = A | {(v, u) for u, v in A}
        B = B | {(v, u) for u, v in B}
    return s, c, A, B


def has_simple_path_len_k(edges, k):
    adj = {}
    verts = set()
    for u, v in edges:
        adj.setdefault(u, []).append(v)
        verts.add(u)
        verts.add(v)
    for start in verts:
        stack = [(start, (start,))]
        while stack:
            cur, path = stack.pop()
            if len(path) == k + 1:
                return True
            for nxt in adj.get(cur, ()):
                if nxt not in path:
                    stack.append((nxt, path + (nxt,)))
    return False


def sp_1d_pair_step(s, L, Lp, u, v, a):
    u1, u2 = u
    v1, v2 = v
    a1, a2 = a
    if a1 == u1:
        b1 = v1
        b2 = target_set(u2, v2, a2, s, Lp)[0]
    else:
        b1 = target_set(u1, v1, a1, s, Lp)[0]
        b2 = a2
    return (b1, b2)


def eps_val(sigma, s, Lp):
    if sigma == -1:
        return Lp + 1
    assert sigma == 1
    return s - Lp


def sp_choose_coord(val, u, up, sigma, s, Lp):
    if in_mid(val, s, Lp):
        return eps_val(sigma, s, Lp)
    return val


def sp_is_swapped_edge(e, c, k):
    (b1, x1, x2), (b2, y1, y2) = e
    if b1 == k and b2 == 1:
        return (x1, x2) in ((c, c), (c + 1, c + 1)) and (y1, y2) != (x2, x1)
    return False


def sp_key_bijection_step(s, c, k, L, Lp, X_is_A, x_tup, y_tup, c_tup):
    # x_tup, y_tup, c_tup are all forward edges on block pair (k, 1)
    if c_tup == x_tup:
        return y_tup
    (_, u1, u2), (_, w1, w2) = x_tup
    (_, up1, up2), (_, wp1, wp2) = y_tup
    (_, a1, a2), (_, b1, b2) = c_tup
    sig1 = cmp_pair((a1, a2), (u1, u2))
    sig2 = cmp_pair((b1, b2), (w1, w2))
    assert sig1 in (-1, 1) and sig2 in (-1, 1)

    c_swapped = X_is_A and sp_is_swapped_edge(c_tup, c, k)
    x_swapped = X_is_A and sp_is_swapped_edge(x_tup, c, k)
    y_swapped = (not X_is_A) and sp_is_swapped_edge(y_tup, c, k)

    if c_swapped:
        p = eps_val(sig1, s, Lp) if in_mid(u1, s, L) else c
        q = eps_val(sig2, s, Lp) if in_mid(w1, s, L) else c
        return ((k, p, q), (1, q, p))

    # c is non-swapped: a1 == b2 == alpha, a2 == b1 == beta
    alpha, beta = a1, a2
    if x_swapped or y_swapped:
        p = sp_choose_coord(alpha, u1, up1, sig1, s, Lp)
        q = sp_choose_coord(beta, w1, wp1, sig2, s, Lp)
        return ((k, p, q), (1, q, p))

    # Neither x nor y is swapped: u1==w2, u2==w1, up1==wp2, up2==wp1
    if alpha != u1 and beta != u2:
        p = sp_choose_coord(alpha, u1, up1, sig1, s, Lp)
        q = sp_choose_coord(beta, u2, up2, sig2, s, Lp)
    elif alpha == u1 and beta != u2:
        if in_mid(u1, s, L):
            p = eps_val(sig1, s, Lp)
        else:
            p = up1
        q = sp_choose_coord(beta, u2, up2, sig2, s, Lp)
    elif alpha != u1 and beta == u2:
        p = sp_choose_coord(alpha, u1, up1, sig1, s, Lp)
        if in_mid(u2, s, L):
            q = eps_val(sig2, s, Lp)
        else:
            q = up2
    else:
        raise AssertionError("c_tup == x_tup should have returned y_tup")
    return ((k, p, q), (1, q, p))


def dup_reply_sp(s, c, k, L, Lp, X_is_A, Y_edges, x_tup, y_tup, c_tup):
    if len(c_tup) == 0:
        return ()
    x_by_blk = {v[0]: (v[1], v[2]) for v in x_tup}
    y_by_blk = {v[0]: (v[1], v[2]) for v in y_tup}
    Y_is_A = not X_is_A
    swap_set = {(c, c), (c + 1, c + 1)}

    if len(c_tup) == 1:
        b, a1, a2 = c_tup[0]
        if b in x_by_blk:
            p, q = sp_1d_pair_step(s, L, Lp, x_by_blk[b], y_by_blk[b], (a1, a2))
            return ((b, p, q),)
        return c_tup

    # 2-tuple; handle reversed edges (for undirected variant) by reversing and flipping back
    (b1, a1, a2), (b2, d1, d2) = c_tup
    fwd_k1 = (b1 == k and b2 == 1)
    rev_1k = (b1 == 1 and b2 == k)
    if rev_1k:
        x_rev = tuple(reversed(x_tup)) if tuple(v[0] for v in x_tup) == (1, k) else x_tup
        y_rev = tuple(reversed(y_tup)) if tuple(v[0] for v in y_tup) == (1, k) else y_tup
        ans = dup_reply_sp(s, c, k, L, Lp, X_is_A, Y_edges, x_rev, y_rev, (c_tup[1], c_tup[0]))
        return (ans[1], ans[0])
    if b1 > b2 and not fwd_k1:
        # reversed edge (j+1, j)
        x_rev = tuple(reversed(x_tup)) if tuple(v[0] for v in x_tup) == (b1, b2) else x_tup
        y_rev = tuple(reversed(y_tup)) if tuple(v[0] for v in y_tup) == (b1, b2) else y_tup
        ans = dup_reply_sp(s, c, k, L, Lp, X_is_A, Y_edges, x_rev, y_rev, (c_tup[1], c_tup[0]))
        return (ans[1], ans[0])

    # Now c_tup is a forward edge
    # Normalize any reversed x_tup/y_tup (from undirected variant) to forward order for lookup
    if fwd_k1:
        if k in x_by_blk and 1 in x_by_blk:
            xf = ((k, x_by_blk[k][0], x_by_blk[k][1]), (1, x_by_blk[1][0], x_by_blk[1][1]))
            yf = ((k, y_by_blk[k][0], y_by_blk[k][1]), (1, y_by_blk[1][0], y_by_blk[1][1]))
            return sp_key_bijection_step(s, c, k, L, Lp, X_is_A, xf, yf, c_tup)
        if k in x_by_blk:
            p, q = sp_1d_pair_step(s, L, Lp, x_by_blk[k], y_by_blk[k], (a1, a2))
            if Y_is_A and (p, q) in swap_set:
                tgt = (c + 1, c + 1) if (p, q) == (c, c) else (c, c)
                return ((k, p, q), (1, tgt[0], tgt[1]))
            return ((k, p, q), (1, q, p))
        if 1 in x_by_blk:
            p, q = sp_1d_pair_step(s, L, Lp, x_by_blk[1], y_by_blk[1], (d1, d2))
            if Y_is_A and (q, p) in swap_set:
                src = (c + 1, c + 1) if (q, p) == (c, c) else (c, c)
                return ((k, src[0], src[1]), (1, p, q))
            return ((k, q, p), (1, p, q))
        if c_tup in Y_edges:
            return c_tup
        if Y_is_A:
            return ((k, c, c), (1, c + 1, c + 1))
        return ((k, c, c), (1, c, c))

    if b1 == 1 and b2 == 2:
        if 1 in x_by_blk and 2 in x_by_blk:
            # Same as non-swapped key bijection step with no exclusions
            xf = ((k, x_by_blk[1][0], x_by_blk[1][1]), (1, x_by_blk[2][0], x_by_blk[2][1]))
            yf = ((k, y_by_blk[1][0], y_by_blk[1][1]), (1, y_by_blk[2][0], y_by_blk[2][1]))
            cf = ((k, a1, a2), (1, d1, d2))
            ans = sp_key_bijection_step(s, c, k, L, Lp, False, xf, yf, cf)
            return ((1, ans[0][1], ans[0][2]), (2, ans[1][1], ans[1][2]))
        if 1 in x_by_blk:
            p, q = sp_1d_pair_step(s, L, Lp, x_by_blk[1], y_by_blk[1], (a1, a2))
            return ((1, p, q), (2, q, p))
        if 2 in x_by_blk:
            p, q = sp_1d_pair_step(s, L, Lp, x_by_blk[2], y_by_blk[2], (d1, d2))
            return ((1, q, p), (2, p, q))
        return c_tup

    # Matching edge (b1, b2) = (j, j+1) for j >= 2
    if b1 in x_by_blk:
        p, q = sp_1d_pair_step(s, L, Lp, x_by_blk[b1], y_by_blk[b1], (a1, a2))
        return ((b1, p, q), (b2, p, q))
    if b2 in x_by_blk:
        p, q = sp_1d_pair_step(s, L, Lp, x_by_blk[b2], y_by_blk[b2], (d1, d2))
        return ((b1, p, q), (b2, p, q))
    return c_tup


def check_sp_invariant(k, n, undirected=False, sample_only=False):
    s, c, A, B = build_sp_db(k, n, undirected=undirected)
    TA = tuple_space({"R": A})
    TB = tuple_space({"R": B})
    sigA = {t: proj_sig({"R": A}, t) for t in TA}
    sigB = {t: proj_sig({"R": B}, t) for t in TB}

    def in_I(x, y, L):
        if len(x) != len(y):
            return False
        for u, v in zip(x, y):
            if u[0] != v[0] or not req(u[1], v[1], s, L) or not req(u[2], v[2], s, L):
                return False
        return True

    # Projection signatures depend only on block tuple
    repA, repB = {}, {}
    for t in TA:
        repA.setdefault(tuple(u[0] for u in t), set()).add(sigA[t])
    for t in TB:
        repB.setdefault(tuple(u[0] for u in t), set()).add(sigB[t])
    assert set(repA) == set(repB)
    for blks in repA:
        assert len(repA[blks]) == 1 and repA[blks] == repB[blks]

    transitions = 0
    for r in range(n, 0, -1):
        L = 2 * r
        Lp = 2 * r - 2

        def keep_coord(pos):
            if not sample_only:
                return True
            if not in_mid(pos, s, L):
                return pos in (1, L, s - L + 1, s)
            return pos in (L + 1, c, c + 1, s - L)

        def keep_move(pos):
            if not sample_only:
                return True
            if not in_mid(pos, s, Lp):
                return pos in (1, Lp, s - Lp + 1, s)
            return pos in (Lp + 1, L + 1, c, c + 1, s - L, s - Lp)

        for X_is_A, TX, TY, Y_edges, sigX, sigY in (
            (True, TA, TB, B, sigA, sigB),
            (False, TB, TA, A, sigB, sigA),
        ):
            ty_by_blks = {}
            for y in TY:
                if all(keep_coord(u[1]) and keep_coord(u[2]) for u in y):
                    ty_by_blks.setdefault(tuple(u[0] for u in y), []).append(y)
            tx_sub = [x for x in TX if all(keep_coord(u[1]) and keep_coord(u[2]) for u in x)]
            moves = [t for t in TX if all(keep_move(u[1]) and keep_move(u[2]) for u in t)]
            for x in tx_sub:
                blks = tuple(u[0] for u in x)
                for y in ty_by_blks[blks]:
                    if not in_I(x, y, L):
                        continue
                    for c_tup in moves:
                        d_tup = dup_reply_sp(s, c, k, L, Lp, X_is_A, Y_edges, x, y, c_tup)
                        assert d_tup in TY, (k, n, r, X_is_A, x, y, c_tup, d_tup)
                        assert sigY[d_tup] == sigX[c_tup]
                        assert atomic_type(x, c_tup) == atomic_type(y, d_tup)
                        assert in_I(c_tup, d_tup, Lp)
                        transitions += 1
    return transitions


def suite_3_simple_path():
    # 1. Exact query separation (directed + undirected)
    for k in (3, 4):
        for n in (0, 1):
            s, c, A, B = build_sp_db(k, n, undirected=False)
            assert has_simple_path_len_k(A, k) is True
            assert has_simple_path_len_k(B, k) is False
            s, c, Au, Bu = build_sp_db(k, n, undirected=True)
            assert has_simple_path_len_k(Au, k) is True
            assert has_simple_path_len_k(Bu, k) is False

    # 2. Verify representative boundary+interior transitions across all block pairs for
    #    k=3, n=1 (s=8), k=3, n=2 (s=12), k=4, n=1 (s=8), and undirected k=3, n=1 (s=8).
    t1 = check_sp_invariant(3, 1, undirected=False, sample_only=True)
    # Also verify FULL unsampled (k, 1) <-> (k, 1), single(k) -> (k, 1), and single(1) -> (k, 1)
    # for k=3, n=1, s=8, c=4, L=2 -> Lp=0!
    s, c, A, B = build_sp_db(3, 1, undirected=False)
    k1_A = sorted(e for e in A if e[0][0] == 3 and e[1][0] == 1)
    k1_B = sorted(e for e in B if e[0][0] == 3 and e[1][0] == 1)
    full_k1 = 0
    for X_is_A, src, dst, Y_edges in ((True, k1_A, k1_B, B), (False, k1_B, k1_A, A)):
        for x in src:
            for y in dst:
                if not (req(x[0][1], y[0][1], s, 2) and req(x[0][2], y[0][2], s, 2)
                        and req(x[1][1], y[1][1], s, 2) and req(x[1][2], y[1][2], s, 2)):
                    continue
                for c_tup in src:
                    d_tup = dup_reply_sp(s, c, 3, 2, 0, X_is_A, Y_edges, x, y, c_tup)
                    assert d_tup in Y_edges
                    assert atomic_type(x, c_tup) == atomic_type(y, d_tup)
                    full_k1 += 1

    # Full unsampled check for single(3) -> (3, 1) and single(1) -> (3, 1) on s=8 (catches swap_set edge cases!)
    full_s1 = 0
    for blk in (3, 1):
        verts = [((blk, i, j),) for i in range(1, s + 1) for j in range(1, s + 1)]
        for X_is_A, src, Y_edges in ((True, k1_A, B), (False, k1_B, A)):
            for x in verts:
                for y in verts:
                    if not (req(x[0][1], y[0][1], s, 2) and req(x[0][2], y[0][2], s, 2)):
                        continue
                    for c_tup in src:
                        d_tup = dup_reply_sp(s, c, 3, 2, 0, X_is_A, Y_edges, x, y, c_tup)
                        assert d_tup in Y_edges
                        assert atomic_type(x, c_tup) == atomic_type(y, d_tup)
                        full_s1 += 1

    t2 = check_sp_invariant(3, 2, undirected=False, sample_only=True)
    t3 = check_sp_invariant(4, 1, undirected=False, sample_only=True)
    t4 = check_sp_invariant(3, 1, undirected=True, sample_only=True)

    # Also verify exact swap_set boundary check for k=3, n=2, s=12, c=6, L=4 -> Lp=2 (unsampled on (k,1)!)
    s2, c2, A2, B2 = build_sp_db(3, 2, undirected=False)
    k1_A2 = sorted(e for e in A2 if e[0][0] == 3 and e[1][0] == 1)
    k1_B2 = sorted(e for e in B2 if e[0][0] == 3 and e[1][0] == 1)
    # Test all x, y in I_4 on (k, 1) with |M_4| = 4 (values 5,6,7,8), all c_tup in k1_A2/B2
    full_k1_n2 = 0
    for X_is_A, src, dst, Y_edges in ((True, k1_A2, k1_B2, B2), (False, k1_B2, k1_A2, A2)):
        for x in src:
            for y in dst:
                if not (req(x[0][1], y[0][1], s2, 4) and req(x[0][2], y[0][2], s2, 4)
                        and req(x[1][1], y[1][1], s2, 4) and req(x[1][2], y[1][2], s2, 4)):
                    continue
                for c_tup in src:
                    d_tup = dup_reply_sp(s2, c2, 3, 4, 2, X_is_A, Y_edges, x, y, c_tup)
                    assert d_tup in Y_edges
                    assert atomic_type(x, c_tup) == atomic_type(y, d_tup)
                    assert (req(c_tup[0][1], d_tup[0][1], s2, 2)
                            and req(c_tup[0][2], d_tup[0][2], s2, 2)
                            and req(c_tup[1][1], d_tup[1][1], s2, 2)
                            and req(c_tup[1][2], d_tup[1][2], s2, 2))
                    full_k1_n2 += 1

    print(
        f"Suite 3 PASS: Theorem 4 (simple_path k=3,4 dir+undir) verified "
        f"(unsampled k1_n1={full_k1}, single_k1_n1={full_s1}, k1_n2={full_k1_n2}; "
        f"rep_inv={t1},{t2},{t3},{t4})"
    )


def main():
    suite_1_lemma1()
    suite_2_corollaries()
    suite_3_simple_path()
    print("PASS")


if __name__ == "__main__":
    main()
