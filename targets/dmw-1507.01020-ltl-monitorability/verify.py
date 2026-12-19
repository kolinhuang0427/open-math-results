"""Exact-arithmetic verifier for PROOF.md (PSPACE-completeness of LTL monitorability).

Tests every lemma, theorem, reduction, remark, and corollary in PROOF.md:
  1. Lemma 1 & Lemma 2: Backward determinism T_a and lasso characterization of V
     checked against independent direct LTL_Sigma[XU] evaluation on ultimately
     periodic words u * z^omega.
  2. Lemma 3, Theorem 1, Corollary 1: Backward pair-synchronization vs exact
     ground-truth trimmed prefix-NFA product subset construction across
     handcrafted edge cases (including BLS06 blowup, DMW15 mini/Trap 1,
     singleton alphabet, unused letters, delayed ugly prefixes), deterministic
     enumeration of 400+ small formulas, and a 50+ mixed GF/FG/XU suite.
     Verifies explicit reset words W and Corollary 1 bound |W| <= (r-1)*C(r,2).
  3. Propositional LTL[X, U] remark over Sigma = 2^AP (non-strict U and X).
  4. Lemma 4 & Theorem 2: Validity-to-monitorability reduction and explicit
     deterministic TM encoding Acc_x -> Phi_x.
  5. Corollary 2: Eventual liveness / factor universality 3-way check.

Strict exact arithmetic only: zero floats, zero true-division (ast.Div).
"""

from collections import deque


# ---------------------------------------------------------------------------
# LTL_Sigma[XU] AST and derived operators (matching DMW15 Sec. 5.2 verbatim)
# ---------------------------------------------------------------------------

def T():
    return ('T',)

def L(a):
    return ('L', a)

def N(x):
    return ('N', x)

def O(x, y):
    return ('O', x, y)

def XU(x, y):
    return ('XU', x, y)

def BOT():
    return N(T())

def AND(x, y):
    return N(O(N(x), N(y)))

def IMP(x, y):
    return O(N(x), y)

def X(x):
    return XU(BOT(), x)

def Xpow(k, x):
    res = x
    for _ in range(k):
        res = X(res)
    return res

def Fplus(x):
    return XU(T(), x)

def F(x):
    return O(x, Fplus(x))

def G(x):
    return AND(x, N(Fplus(N(x))))

def GF(x):
    return G(Fplus(x))

def FG(x):
    return F(G(x))

def U_from_XU(x, y):
    return O(y, AND(x, XU(x, y)))


def balanced_AND(items):
    if not items:
        return T()
    layer = list(items)
    while len(layer) > 1:
        nxt = []
        i = 0
        while i + 1 < len(layer):
            nxt.append(AND(layer[i], layer[i + 1]))
            i += 2
        if i < len(layer):
            nxt.append(layer[i])
        layer = nxt
    return layer[0]


def collect_subformulas(phi):
    seen = set()
    order = []
    stack = [(phi, False)]
    while stack:
        f, expanded = stack.pop()
        if expanded:
            if f not in seen:
                seen.add(f)
                order.append(f)
            continue
        if f in seen:
            continue
        stack.append((f, True))
        tag = f[0]
        if tag in ('N', 'X'):
            stack.append((f[1], False))
        elif tag in ('O', 'XU', 'U'):
            stack.append((f[2], False))
            stack.append((f[1], False))
    return order


# ---------------------------------------------------------------------------
# Independent direct evaluator of LTL_Sigma[XU] on ultimately periodic u * z^w
# ---------------------------------------------------------------------------

def eval_ltl_lasso(phi, u, z):
    """Evaluate all subformulas of phi at every distinct suffix position of
    alpha = u * z^omega (len(z) >= 1).
    Positions 0..len(u)-1 are stem positions; positions len(u)..len(u)+len(z)-1
    are loop positions (pos t >= len(u) equals len(u) + (t - len(u)) % len(z)).
    Returns (subs, vals) where vals[i][pos] in {0, 1} is truth of subs[i] at pos.
    """
    assert len(z) >= 1
    lu = len(u)
    lz = len(z)
    n_pos = lu + lz
    word = tuple(u) + tuple(z)
    subs = collect_subformulas(phi)
    idx = {f: i for i, f in enumerate(subs)}
    vals = [[0] * n_pos for _ in range(len(subs))]

    def next_pos(p):
        if p + 1 < n_pos:
            return p + 1
        return lu

    for i, f in enumerate(subs):
        tag = f[0]
        if tag == 'T':
            vals[i] = [1] * n_pos
        elif tag == 'L':
            a = f[1]
            vals[i] = [1 if word[p] == a else 0 for p in range(n_pos)]
        elif tag == 'N':
            j = idx[f[1]]
            vals[i] = [1 - vals[j][p] for p in range(n_pos)]
        elif tag == 'O':
            j, k = idx[f[1]], idx[f[2]]
            vals[i] = [1 if (vals[j][p] or vals[k][p]) else 0 for p in range(n_pos)]
        elif tag == 'XU':
            # (f1 XU f2)(p): exists strict future q > p with f2(q) and f1 on (p, q).
            j, k = idx[f[1]], idx[f[2]]
            row = [0] * n_pos
            for p in range(n_pos):
                # Walk up to n_pos + lz steps forward (covers full stem + 2 loop traversals)
                cur = next_pos(p)
                found = 0
                for _ in range(n_pos + lz):
                    if vals[k][cur]:
                        found = 1
                        break
                    if not vals[j][cur]:
                        break
                    cur = next_pos(cur)
                row[p] = found
            vals[i] = row
        else:
            raise ValueError(f"Unsupported tag in LTL_Sigma[XU] evaluator: {tag}")

    return subs, vals


def profile_from_lasso(phi, u, z):
    subs, vals = eval_ltl_lasso(phi, u, z)
    mask = 0
    for i in range(len(subs)):
        if vals[i][0]:
            mask |= (1 << i)
    return mask


# ---------------------------------------------------------------------------
# Backward-deterministic profile system (Lemmas 1-3 & Theorem 1)
# ---------------------------------------------------------------------------

def build_profile_system(phi, sigma):
    """Construct T_a, G_phi, exact set V via Kosaraju SCCs, and trimmed fwd_V."""
    subs = collect_subformulas(phi)
    idx = {f: i for i, f in enumerate(subs)}
    root_idx = idx[phi]

    ops = []
    xu_conds = []
    xu_indices = []
    for i, f in enumerate(subs):
        tag = f[0]
        if tag == 'T':
            ops.append(('T', i, None, None))
        elif tag == 'L':
            ops.append(('L', i, f[1], None))
        elif tag == 'N':
            ops.append(('N', i, idx[f[1]], None))
        elif tag == 'O':
            ops.append(('O', i, idx[f[1]], idx[f[2]]))
        elif tag == 'XU':
            ops.append(('XU', i, idx[f[1]], idx[f[2]]))
            xu_conds.append((i, idx[f[2]]))
            xu_indices.append(i)
        else:
            raise ValueError(f"Unexpected tag: {tag}")

    def eval_T(a, v):
        res = 0
        for tag, i, x, y in ops:
            if tag == 'T':
                bit = 1
            elif tag == 'L':
                bit = 1 if a == x else 0
            elif tag == 'N':
                bit = 0 if ((res >> x) & 1) else 1
            elif tag == 'O':
                bit = 1 if (((res >> x) & 1) or ((res >> y) & 1)) else 0
            elif tag == 'XU':
                bit = 1 if (((v >> y) & 1) or (((v >> x) & 1) and ((v >> i) & 1))) else 0
            if bit:
                res |= (1 << i)
        return res

    k = len(xu_indices)
    consistent = set()
    for a in sigma:
        for mask in range(1 << k):
            v = 0
            xu_pos = 0
            for tag, i, x, y in ops:
                if tag == 'T':
                    bit = 1
                elif tag == 'L':
                    bit = 1 if a == x else 0
                elif tag == 'N':
                    bit = 0 if ((v >> x) & 1) else 1
                elif tag == 'O':
                    bit = 1 if (((v >> x) & 1) or ((v >> y) & 1)) else 0
                elif tag == 'XU':
                    bit = (mask >> xu_pos) & 1
                    xu_pos += 1
                if bit:
                    v |= (1 << i)
            consistent.add(v)
    consistent = sorted(consistent)

    fwd = {u: {a: set() for a in sigma} for u in consistent}
    adj = {u: set() for u in consistent}
    rev_adj = {u: set() for u in consistent}
    for v_next in consistent:
        for a in sigma:
            u = eval_T(a, v_next)
            assert u in fwd
            fwd[u][a].add(v_next)
            adj[u].add(v_next)
            rev_adj[v_next].add(u)

    # Kosaraju SCCs
    visited = set()
    finish = []
    for start in consistent:
        if start in visited:
            continue
        stack = [(start, iter(adj[start]))]
        visited.add(start)
        while stack:
            u, it = stack[-1]
            try:
                w = next(it)
                if w not in visited:
                    visited.add(w)
                    stack.append((w, iter(adj[w])))
            except StopIteration:
                stack.pop()
                finish.append(u)

    visited.clear()
    acc_sccs = []
    acc_states = set()
    for start in reversed(finish):
        if start in visited:
            continue
        comp = []
        q = deque([start])
        visited.add(start)
        while q:
            u = q.popleft()
            comp.append(u)
            for w in rev_adj[u]:
                if w not in visited:
                    visited.add(w)
                    q.append(w)
        comp_set = set(comp)
        has_edge = any((w in comp_set) for u in comp for w in adj[u])
        if not has_edge:
            continue
        if all(any((((v >> i) & 1) == 0 or ((v >> j) & 1) == 1) for v in comp) for i, j in xu_conds):
            acc_sccs.append(comp)
            acc_states.update(comp)

    V_set = set(acc_states)
    q = deque(acc_states)
    while q:
        u = q.popleft()
        for p in rev_adj[u]:
            if p not in V_set:
                V_set.add(p)
                q.append(p)

    V = sorted(V_set)
    assert len(V) >= 1
    T_map = {}
    for v in V:
        for a in sigma:
            tv = eval_T(a, v)
            assert tv in V_set
            T_map[(a, v)] = tv
    fwd_V = {u: {a: fwd[u][a] & V_set for a in sigma} for u in V}
    return subs, root_idx, V, T_map, fwd_V, xu_conds, consistent, fwd, acc_sccs


def extract_lasso_word(v, sigma, fwd, acc_sccs, xu_conds):
    """Extract an explicit ultimately periodic witness word (u, z) for v in V
    directly from the forward graph G_phi (testing Lemma 2(3) constructively!).
    """
    # Map each vertex in an accepting SCC to its SCC index
    in_acc = {}
    for idx_scc, comp in enumerate(acc_sccs):
        for w in comp:
            in_acc[w] = idx_scc

    # BFS from v to any accepting SCC vertex u*
    parent = {v: None}
    q = deque([v])
    u_star = None
    while q:
        cur = q.popleft()
        if cur in in_acc:
            u_star = cur
            break
        for a in sigma:
            for nxt in sorted(fwd[cur][a]):
                if nxt not in parent:
                    parent[nxt] = (cur, a)
                    q.append(nxt)
    assert u_star is not None

    stem = []
    cur = u_star
    while parent[cur] is not None:
        prev, a = parent[cur]
        stem.append(a)
        cur = prev
    stem.reverse()

    comp_set = set(acc_sccs[in_acc[u_star]])

    def shortest_nonempty_or_zero_path(src, pred, must_move):
        if (not must_move) and pred(src):
            return (), src
        par = {}
        dq = deque()
        for a in sigma:
            for nxt in sorted(fwd[src][a]):
                if nxt in comp_set and nxt not in par:
                    par[nxt] = (src, a)
                    dq.append(nxt)
        while dq:
            cur_v = dq.popleft()
            if pred(cur_v):
                path = []
                x = cur_v
                while x in par:
                    p, ch = par[x]
                    path.append(ch)
                    if p == src:
                        break
                    x = p
                path.reverse()
                return tuple(path), cur_v
            for a in sigma:
                for nxt in sorted(fwd[cur_v][a]):
                    if nxt in comp_set and nxt not in par:
                        par[nxt] = (cur_v, a)
                        dq.append(nxt)
        raise AssertionError("No path found inside accepting SCC")

    loop = []
    cur = u_star
    moved = False
    for i, j in xu_conds:
        seg, cur = shortest_nonempty_or_zero_path(
            cur, lambda w, ii=i, jj=j: (((w >> ii) & 1) == 0 or ((w >> jj) & 1) == 1), False
        )
        if seg:
            moved = True
            loop.extend(seg)
    seg_back, cur = shortest_nonempty_or_zero_path(cur, lambda w: w == u_star, not moved)
    loop.extend(seg_back)
    assert cur == u_star and len(loop) >= 1
    return tuple(stem), tuple(loop)


def ground_truth_monitorable(V, root_idx, fwd_V, sigma):
    """Exact ground-truth monitorability via subset construction on the product
    of trimmed prefix NFAs A_trim (for phi) and B_trim (for ~phi).
    """
    F_set = frozenset(v for v in V if (v >> root_idx) & 1)
    barF_set = frozenset(v for v in V if not ((v >> root_idx) & 1))
    if not F_set or not barF_set:
        return True, 1, None

    start = (F_set, barF_set)
    visited = {start}
    q = deque([start])
    graph = {}
    rev_graph = {start: set()}
    decided = set()

    while q:
        S1, S2 = q.popleft()
        graph[(S1, S2)] = {}
        if not S1 or not S2:
            decided.add((S1, S2))
            continue
        for a in sigma:
            N1 = frozenset(w for u in S1 for w in fwd_V[u][a])
            N2 = frozenset(w for u in S2 for w in fwd_V[u][a])
            nxt = (N1, N2)
            graph[(S1, S2)][a] = nxt
            if nxt not in rev_graph:
                rev_graph[nxt] = set()
            rev_graph[nxt].add((S1, S2))
            if nxt not in visited:
                visited.add(nxt)
                q.append(nxt)

    can_decide = set(decided)
    bq = deque(decided)
    while bq:
        st = bq.popleft()
        for prev in rev_graph.get(st, ()):
            if prev not in can_decide:
                can_decide.add(prev)
                bq.append(prev)

    ugly_states = visited - can_decide
    return (len(ugly_states) == 0), len(visited), (start, graph, ugly_states)


def backward_pair_sync_monitorable(V, root_idx, T_map, sigma, s_count):
    """Exact backward-deterministic pair-synchronization decision procedure
    (Lemma 3 & Theorem 1) + explicit reset word W verification (Corollary 1).
    Uses exact Moore partition refinement to compute ~ = V/~, verifies congruence,
    and runs pair-synchronization on the quotient DFA (V/~, Sigma, T~).
    """
    V_list = list(V)
    # 1. Exact Moore partition refinement for equivalence ~ on V:
    # Start with signature 1 if v in F else 0, refine until fixed point.
    cls_of = {v: (1 if ((v >> root_idx) & 1) else 0) for v in V_list}
    while True:
        sigs = {}
        next_cls = {}
        next_id = 0
        for v in V_list:
            sig = (cls_of[v], tuple(cls_of[T_map[(a, v)]] for a in sigma))
            cid = sigs.get(sig)
            if cid is None:
                cid = next_id
                sigs[sig] = cid
                next_id += 1
            next_cls[v] = cid
        if next_cls == cls_of:
            break
        cls_of = next_cls

    r = len(set(cls_of.values()))
    reps = {}
    for v in V_list:
        c = cls_of[v]
        if c not in reps:
            reps[c] = v

    # Verify Lemma 3 congruence property explicitly on all V x Sigma
    qT = {}
    for c, rep in reps.items():
        for a in sigma:
            qT[(a, c)] = cls_of[T_map[(a, rep)]]
    for v in V_list:
        c = cls_of[v]
        for a in sigma:
            assert cls_of[T_map[(a, v)]] == qT[(a, c)]

    # 2. Exact pair-synchronizability on the quotient DFA (0..r-1, sigma, qT)
    qpre = {(a, c): [] for a in sigma for c in range(r)}
    for c in range(r):
        for a in sigma:
            qpre[(a, qT[(a, c)])].append(c)

    sync_parent = {}
    sq = deque()
    for c in range(r):
        sync_parent[(c, c)] = None
        sq.append((c, c))

    while sq:
        u1, u2 = sq.popleft()
        for a in sigma:
            for p1 in qpre[(a, u1)]:
                for p2 in qpre[(a, u2)]:
                    if (p1, p2) not in sync_parent:
                        sync_parent[(p1, p2)] = (a, (u1, u2))
                        sq.append((p1, p2))

    if len(sync_parent) != r * r:
        for c1 in range(r):
            for c2 in range(r):
                if (c1, c2) not in sync_parent:
                    # Double check forward reachability from (c1, c2) never hits diagonal
                    reach = {(c1, c2)}
                    rq = deque([(c1, c2)])
                    while rq:
                        x1, x2 = rq.popleft()
                        assert x1 != x2
                        for a in sigma:
                            np = (qT[(a, x1)], qT[(a, x2)])
                            if np not in reach:
                                reach.add(np)
                                rq.append(np)
                    return False, r, (reps[c1], reps[c2])

    def sync_word(c1, c2):
        letters = []
        cur = (c1, c2)
        while sync_parent[cur] is not None:
            a, nxt = sync_parent[cur]
            letters.append(a)
            cur = nxt
        return tuple(reversed(letters))

    # 3. Construct W via Theorem 1 ((4) => (3)) over quotient classes 0..r-1
    W = ()
    cur_q = list(range(r))
    for ci in range(1, r):
        u0 = cur_q[0]
        ui = cur_q[ci]
        if u0 == ui:
            continue
        z = sync_word(u0, ui)
        assert len(z) <= (r * (r - 1)) // 2
        W = z + W
        for c in range(r):
            x = cur_q[c]
            for a in reversed(z):
                x = qT[(a, x)]
            cur_q[c] = x

    # Verify Corollary 1 exact bounds
    cor1_bound = (r - 1) * ((r * (r - 1)) // 2)
    assert len(W) <= cor1_bound
    assert len(W) < (1 << (3 * s_count))

    # Verify W collapses ALL of V into a single equivalence class
    ref_cls = None
    for v in V_list:
        x = v
        for a in reversed(W):
            x = T_map[(a, x)]
        if ref_cls is None:
            ref_cls = cls_of[x]
        else:
            assert cls_of[x] == ref_cls

    return True, r, W


def check_formula(name, phi, sigma):
    subs, root_idx, V, T_map, fwd_V, _, _, _, _ = build_profile_system(phi, sigma)
    gt, m_states, gt_data = ground_truth_monitorable(V, root_idx, fwd_V, sigma)
    bw, r, witness = backward_pair_sync_monitorable(V, root_idx, T_map, sigma, len(subs))
    assert gt == bw, f"MISMATCH on {name}: gt={gt}, bw={bw}"
    if bw and gt_data is not None:
        _, graph, _ = gt_data
        for st in graph:
            cur = st
            for a in witness:
                if not cur[0] or not cur[1]:
                    break
                cur = graph[cur][a]
            assert (not cur[0]) or (not cur[1]), f"Reset word failed on {name}"
    return len(V), r, m_states, gt, (len(witness) if bw else None)


# ---------------------------------------------------------------------------
# Test 1: Direct verification of Lemma 1 and Lemma 2 via lasso witnesses
# ---------------------------------------------------------------------------

def test_lemmas_1_and_2():
    sig2 = ('a', 'b')
    sig3 = ('a', 'b', 'c')
    a, b, c = L('a'), L('b'), L('c')
    formulas = [
        ("GF a", GF(a), sig2),
        ("FG a", FG(a), sig2),
        ("G(a -> X b)", G(IMP(a, X(b))), sig2),
        ("a XU (b XU a)", XU(a, XU(b, a)), sig2),
        ("((a XU b) or c) and GF c", AND(O(XU(a, b), c), GF(c)), sig3),
        ("a U b (expanded)", U_from_XU(a, b), sig2),
    ]
    total_profiles = 0
    for name, phi, sig in formulas:
        subs, root_idx, V, T_map, _, xu_conds, consistent, fwd, acc_sccs = build_profile_system(phi, sig)
        for v in V:
            u, z = extract_lasso_word(v, sig, fwd, acc_sccs, xu_conds)
            # Independent direct evaluation on u * z^omega MUST equal v!
            direct_v = profile_from_lasso(phi, u, z)
            assert direct_v == v, f"Lemma 2 mismatch on {name}: expected {v}, got {direct_v}"
            # Lemma 1: for every letter ch in sig, Prof(ch * u * z^omega) == T_ch(v)!
            for ch in sig:
                direct_step = profile_from_lasso(phi, (ch,) + u, z)
                assert direct_step == T_map[(ch, v)], f"Lemma 1 mismatch on {name}, letter {ch}"
            total_profiles += 1
    print(f"[Test 1: Lemmas 1 & 2] Verified {total_profiles} profiles with explicit lasso witnesses & T_a transitions.")


# ---------------------------------------------------------------------------
# Test 2: Theorem 1 & Corollary 1 across handcrafted + enumerated suites
# ---------------------------------------------------------------------------

def test_theorem_1_and_corollary_1():
    sig1 = ('a',)
    sig2 = ('a', 'b')
    sig3 = ('a', 'b', 'c')
    a, b, c = L('a'), L('b'), L('c')

    handcrafted = [
        ("T", T(), sig2, True),
        ("bot", BOT(), sig2, True),
        ("singleton Sigma={a}, GF a", GF(a), sig1, True),
        ("unused c, GF a", GF(a), sig3, False),
        ("unused c, G(a or b)", G(O(a, b)), sig3, True),
        ("GF a", GF(a), sig2, False),
        ("FG a", FG(a), sig2, False),
        ("G(a -> F b)", G(IMP(a, F(b))), sig2, False),
        ("F(a) and GF b", AND(F(a), GF(b)), sig2, False),
        ("a and GF b", AND(a, GF(b)), sig2, False),
        ("delayed ugly prefix ab", O(AND(a, X(AND(b, X(GF(a))))), N(AND(a, X(b)))), sig2, False),
        ("(a and GF b) or (b and G b)", O(AND(a, GF(b)), AND(b, G(b))), sig2, False),
        ("F(b and X G b) or GF a", O(F(AND(b, X(G(b)))), GF(a)), sig2, True),
        ("G(a -> X b) and GF a", AND(G(IMP(a, X(b))), GF(a)), sig2, True),
        ("DMW15 Ex1.3 over {a,b,c}", O(AND(G(O(a, b)), GF(a)), U_from_XU(O(a, b), c)), sig3, True),
        ("Nested XU trap 1", XU(XU(a, b), N(XU(b, a))), sig2, False),
        ("Nested XU trap 2", G(O(XU(a, b), X(c))), sig3, True),
        ("Safety+GF lift (non-mon)", AND(O(a, G(b)), GF(c)), sig3, False),
        ("Co-safety F(a and X a)", F(AND(a, X(a))), sig2, True),
        ("Liveness non-mon GF(a and X b)", GF(AND(a, X(b))), sig2, False),
        ("Subtle reset", O(U_from_XU(a, AND(b, GF(a))), F(AND(b, X(b)))), sig2, True),
    ]
    for name, phi, sig, expected in handcrafted:
        v_sz, r_sz, m_sz, mon, wlen = check_formula(name, phi, sig)
        assert mon == expected, f"Expected mon={expected} on {name}, got {mon}"

    # BLS06 2-bit subset-blowup: |M_fwd| >> |V/~|
    sig_bls = ('0', '1', '#', '$')
    b0, sh, dl = L('0'), L('#'), L('$')
    first_dl_b1 = U_from_XU(N(dl), AND(dl, X(b0)))
    first_dl_b2 = U_from_XU(N(dl), AND(dl, X(X(b0))))
    match_b1 = O(AND(X(b0), first_dl_b1), AND(N(X(b0)), N(first_dl_b1)))
    match_b2 = O(AND(X(X(b0)), first_dl_b2), AND(N(X(X(b0))), N(first_dl_b2)))
    phi_bls = U_from_XU(N(dl), AND(sh, AND(match_b1, match_b2)))
    v_sz, r_sz, m_sz, mon, wlen = check_formula("BLS06 2-bit", phi_bls, sig_bls)
    assert mon is True and m_sz > r_sz

    # DMW15 mini phi_live (non-mon) and Trap 1 (mon)
    sig_dmw = ('a', 'b', '#', 'k1', 'k2')
    da, db, dsh, k1, k2 = L('a'), L('b'), L('#'), L('k1'), L('k2')
    has_prefix = AND(O(da, db), AND(X(O(da, db)), X(X(dsh))))
    mistake_at_inf = O(AND(N(da), GF(k1)), AND(X(N(da)), GF(k2)))
    phi_dmw = O(N(has_prefix), mistake_at_inf)
    _, _, _, mon_dmw, _ = check_formula("DMW15 mini phi_live", phi_dmw, sig_dmw)
    assert mon_dmw is False

    inf1 = AND(GF(k1), N(GF(k2)))
    inf2 = AND(N(GF(k1)), GF(k2))
    mistake_unsat = O(AND(N(da), inf1), AND(N(db), inf2))
    trap1 = F(AND(dsh, X(AND(O(da, db), N(mistake_unsat)))))
    _, _, _, mon_trap1, _ = check_formula("DMW15 Trap 1", trap1, sig_dmw)
    assert mon_trap1 is True

    # Deterministic enumeration of 400+ small formulas over {a, b}
    atoms = [T(), a, b]
    by_size = {0: atoms}
    all_f = list(atoms)
    seen = set(atoms)

    def add_f(f, sz):
        if f not in seen:
            seen.add(f)
            by_size.setdefault(sz, []).append(f)
            all_f.append(f)

    for x in by_size[0]:
        add_f(N(x), 1)
    for i, x in enumerate(by_size[0]):
        for j, y in enumerate(by_size[0]):
            if i <= j:
                add_f(O(x, y), 1)
            add_f(XU(x, y), 1)
    for x in by_size[1]:
        add_f(N(x), 2)
    for x in by_size[0]:
        for y in by_size[1]:
            add_f(O(x, y), 2)
            add_f(XU(x, y), 2)
            add_f(XU(y, x), 2)
    xu_l1 = [f for f in by_size[1] if f[0] == 'XU' or (f[0] == 'N' and f[1][0] == 'L')]
    for x in xu_l1[:10]:
        for y in xu_l1[:10]:
            add_f(XU(x, y), 2)
            add_f(O(x, y), 2)

    enum_cnt = 0
    for phi in all_f:
        if sum(1 for f in collect_subformulas(phi) if f[0] == 'XU') > 4:
            continue
        check_formula("enum", phi, sig2)
        enum_cnt += 1

    # Deterministic mixed GF/FG/safety/co-safety suite (many non-monitorable & monitorable!)
    base_blocks = [
        GF(a), FG(a), G(a), F(a), X(a), AND(a, X(b)), G(O(a, X(b))), F(AND(a, X(a))),
    ]
    mixed_mon = 0
    mixed_nonmon = 0
    for i in range(len(base_blocks)):
        for j in range(i, len(base_blocks)):
            for op in (O, AND):
                phi = op(base_blocks[i], base_blocks[j])
                if sum(1 for f in collect_subformulas(phi) if f[0] == 'XU') > 5:
                    continue
                _, _, _, mon, _ = check_formula("mixed", phi, sig2)
                if mon:
                    mixed_mon += 1
                else:
                    mixed_nonmon += 1
    assert mixed_mon > 0 and mixed_nonmon > 0
    print(
        f"[Test 2: Theorem 1 & Cor 1] Handcrafted={len(handcrafted)+3} (BLS06 |M_fwd|={m_sz} vs |V/~|={r_sz}), "
        f"Enum={enum_cnt}, Mixed={mixed_mon + mixed_nonmon} (mon={mixed_mon}, nonmon={mixed_nonmon}) — 100% MATCH."
    )


# ---------------------------------------------------------------------------
# Test 3: Standard Propositional LTL[X, U] over Sigma = 2^AP (Remark in Sec 4)
# ---------------------------------------------------------------------------

def check_prop_ltl(name, phi, ap_list):
    """Exact verification of the propositional LTL[X, U] remark over Sigma = 2^AP.
    AST tags: ('T',), ('P', prop_idx), ('N', x), ('O', x, y), ('X', x), ('U', x, y).
    """
    m = len(ap_list)
    sigma = tuple(range(1 << m))  # each letter is a bitmask of AP
    subs = collect_subformulas(phi)
    idx = {f: i for i, f in enumerate(subs)}
    root_idx = idx[phi]

    ops = []
    u_conds = []
    temp_indices = []
    for i, f in enumerate(subs):
        tag = f[0]
        if tag == 'T':
            ops.append(('T', i, None, None))
        elif tag == 'P':
            ops.append(('P', i, f[1], None))
        elif tag == 'N':
            ops.append(('N', i, idx[f[1]], None))
        elif tag == 'O':
            ops.append(('O', i, idx[f[1]], idx[f[2]]))
        elif tag == 'X':
            ops.append(('X', i, idx[f[1]], None))
            temp_indices.append(i)
        elif tag == 'U':
            ops.append(('U', i, idx[f[1]], idx[f[2]]))
            u_conds.append((i, idx[f[2]]))
            temp_indices.append(i)

    def eval_T(a_mask, v):
        res = 0
        for tag, i, x, y in ops:
            if tag == 'T':
                bit = 1
            elif tag == 'P':
                bit = (a_mask >> x) & 1
            elif tag == 'N':
                bit = 0 if ((res >> x) & 1) else 1
            elif tag == 'O':
                bit = 1 if (((res >> x) & 1) or ((res >> y) & 1)) else 0
            elif tag == 'X':
                bit = (v >> x) & 1
            elif tag == 'U':
                # Non-strict U: u_k or (u_j and v_i)
                bit = 1 if (((res >> y) & 1) or (((res >> x) & 1) and ((v >> i) & 1))) else 0
            if bit:
                res |= (1 << i)
        return res

    # Consistent states determined by (a_mask, X-bits, U-bits) satisfying U_i -> (u_k or u_j)
    k = len(temp_indices)
    consistent = set()
    for a_mask in sigma:
        for mask in range(1 << k):
            v = 0
            tpos = 0
            valid_state = True
            for tag, i, x, y in ops:
                if tag == 'T':
                    bit = 1
                elif tag == 'P':
                    bit = (a_mask >> x) & 1
                elif tag == 'N':
                    bit = 0 if ((v >> x) & 1) else 1
                elif tag == 'O':
                    bit = 1 if (((v >> x) & 1) or ((v >> y) & 1)) else 0
                elif tag == 'X':
                    bit = (mask >> tpos) & 1
                    tpos += 1
                elif tag == 'U':
                    bit = (mask >> tpos) & 1
                    tpos += 1
                    # Local U consistency check: u_k=1 => u_i=1; u_k=0 and u_j=0 => u_i=0
                    uk = (v >> y) & 1
                    uj = (v >> x) & 1
                    if uk == 1 and bit == 0:
                        valid_state = False
                        break
                    if uk == 0 and uj == 0 and bit == 1:
                        valid_state = False
                        break
                if bit:
                    v |= (1 << i)
            if valid_state:
                consistent.add(v)
    consistent = sorted(consistent)

    fwd = {u: {a: set() for a in sigma} for u in consistent}
    adj = {u: set() for u in consistent}
    rev_adj = {u: set() for u in consistent}
    for v_next in consistent:
        for a in sigma:
            u = eval_T(a, v_next)
            assert u in fwd
            fwd[u][a].add(v_next)
            adj[u].add(v_next)
            rev_adj[v_next].add(u)

    visited = set()
    finish = []
    for start in consistent:
        if start in visited:
            continue
        stack = [(start, iter(adj[start]))]
        visited.add(start)
        while stack:
            u, it = stack[-1]
            try:
                w = next(it)
                if w not in visited:
                    visited.add(w)
                    stack.append((w, iter(adj[w])))
            except StopIteration:
                stack.pop()
                finish.append(u)
    visited.clear()
    acc_states = set()
    for start in reversed(finish):
        if start in visited:
            continue
        comp = []
        q = deque([start])
        visited.add(start)
        while q:
            u = q.popleft()
            comp.append(u)
            for w in rev_adj[u]:
                if w not in visited:
                    visited.add(w)
                    q.append(w)
        comp_set = set(comp)
        if not any((w in comp_set) for u in comp for w in adj[u]):
            continue
        if all(any((((v >> i) & 1) == 0 or ((v >> j) & 1) == 1) for v in comp) for i, j in u_conds):
            acc_states.update(comp)

    V_set = set(acc_states)
    q = deque(acc_states)
    while q:
        u = q.popleft()
        for p in rev_adj[u]:
            if p not in V_set:
                V_set.add(p)
                q.append(p)
    V = sorted(V_set)
    T_map = {(a, v): eval_T(a, v) for v in V for a in sigma}
    fwd_V = {u: {a: fwd[u][a] & V_set for a in sigma} for u in V}

    gt, _, _ = ground_truth_monitorable(V, root_idx, fwd_V, sigma)
    bw, _, _ = backward_pair_sync_monitorable(V, root_idx, T_map, sigma, len(subs))
    assert gt == bw, f"Propositional LTL[X,U] mismatch on {name}: gt={gt}, bw={bw}"
    return gt


def test_propositional_ltl_remark():
    p, q = ('P', 0), ('P', 1)
    def pF(x): return ('U', ('T',), x)
    def pG(x): return ('N', pF(('N', x)))
    def pGF(x): return pG(pF(x))
    def pFG(x): return pF(pG(x))
    def pAND(x, y): return ('N', ('O', ('N', x), ('N', y)))

    cases = [
        ("p U q", ('U', p, q), True),
        ("GF p", pGF(p), False),
        ("FG p", pFG(p), False),
        ("p and GF q", pAND(p, pGF(q)), False),
        ("(p U q) and GF p", pAND(('U', p, q), pGF(p)), False),
        ("G(p -> X q) and GF p", pAND(pG(('O', ('N', p), ('X', q))), pGF(p)), True),
        ("F(p and X p) or GF q", ('O', pF(pAND(p, ('X', p))), pGF(q)), True),
        ("X(p U q) and G(p or q)", pAND(('X', ('U', p, q)), pG(('O', p, q))), True),
        ("Prop hardness valid (p or ~p)", ('N', pF(pAND(q, ('X', pAND(pG(('N', q)), ('N', ('O', p, ('N', p)))))))), True),
        ("Prop hardness non-valid (F p)", ('N', pF(pAND(q, ('X', pAND(pG(('N', q)), ('N', pF(p))))))), False),
    ]
    for name, phi, expected in cases:
        res = check_prop_ltl(name, phi, ('p', 'q'))
        assert res == expected, f"Propositional case {name}: expected {expected}, got {res}"
    print(f"[Test 3: Propositional LTL[X,U] Remark] All {len(cases)} formulas matched 100%.")


# ---------------------------------------------------------------------------
# Test 4: Section 5 PSPACE-Hardness (Lemma 4 & Explicit TM Theorem 2)
# ---------------------------------------------------------------------------

def pspace_reduction(psi, sharp):
    no_sharp = AND(N(L(sharp)), N(Fplus(L(sharp))))
    bad_wit = AND(L(sharp), X(AND(no_sharp, N(psi))))
    return N(Fplus(bad_wit))


def test_pspace_hardness():
    # Part A: Lemma 4 on 15 valid / non-valid formulas over Gamma={a, b}
    gamma = ('a', 'b')
    sigma = ('a', 'b', '#')
    a, b = L('a'), L('b')
    cases = [
        ("T", T(), True),
        ("a or b", O(a, b), True),
        ("G(a or b)", G(O(a, b)), True),
        ("F(a) or G(b)", O(F(a), G(b)), True),
        ("GF(a) or FG(b)", O(GF(a), FG(b)), True),
        ("X(a) or X(b)", O(X(a), X(b)), True),
        ("not(a and b)", N(AND(a, b)), True),
        ("a", a, False),
        ("bot", BOT(), False),
        ("F(a)", F(a), False),
        ("GF(a)", GF(a), False),
        ("FG(a)", FG(a), False),
        ("G(a -> X b)", G(IMP(a, X(b))), False),
        ("a U b", U_from_XU(a, b), False),
        ("a XU b", XU(a, b), False),
    ]
    for name, psi, expected_valid in cases:
        _, r_psi, V_psi, _, _, _, _, _, _ = build_profile_system(psi, gamma)
        valid = all(((v >> r_psi) & 1) == 1 for v in V_psi)
        assert valid == expected_valid
        phi = pspace_reduction(psi, '#')
        _, _, _, mon, _ = check_formula(f"Lemma4({name})", phi, sigma)
        assert mon == valid

    # Part B: Explicit Theorem 2 deterministic TM encoding Acc_x and Phi_x
    # Tiny deterministic TM M deciding {x in {0,1}+ : x[0] == '1'} in space p(n) = n + 1
    # States: q0 (start), q_acc (absorbing stationary accept), q_rej (absorbing stationary reject)
    # Tape alphabet: B, '0', '1'. On cell 1: if '1' -> write '0', move right (+1) to q_acc;
    # if '0' or B -> stay (0) in q_rej.
    Q = ('q0', 'qacc', 'qrej')
    Lam = ('B', '0', '1')
    delta = {
        ('q0', '1'): ('qacc', '0', 1),
        ('q0', '0'): ('qrej', '0', 0),
        ('q0', 'B'): ('qrej', 'B', 0),
        ('qacc', 'B'): ('qacc', 'B', 0),
        ('qacc', '0'): ('qacc', '0', 0),
        ('qacc', '1'): ('qacc', '1', 0),
        ('qrej', 'B'): ('qrej', 'B', 0),
        ('qrej', '0'): ('qrej', '0', 0),
        ('qrej', '1'): ('qrej', '1', 0),
    }
    A = list(Lam) + [(q, c) for q in Q for c in Lam]
    Gamma_tm = A + ['$']
    A_set = set(A)

    def is_head(sym):
        return isinstance(sym, tuple)

    def tau(u, v, w):
        heads = sum(1 for sym in (u, v, w) if is_head(sym))
        if heads > 1:
            return 'B'
        if is_head(u):
            q, c = u
            q2, _, d = delta[(q, c)]
            if d == 1:
                return (q2, v)
        if is_head(w):
            q, c = w
            q2, _, d = delta[(q, c)]
            if d == -1:
                return (q2, v)
        if is_head(v):
            q, c = v
            q2, c2, d = delta[(q, c)]
            return (q2, c2) if d == 0 else c2
        return v

    def build_Acc_x(x_bits):
        n = len(x_bits)
        m = n + 3  # p(n)=n+1, m = p(n)+2 = n+3
        C0 = ['B'] * m
        C0[1] = ('q0', x_bits[0])
        for i in range(1, n):
            C0[1 + i] = x_bits[i]

        # psi_init: $ and X(a0 and X(a1 and ... X(a_{m-1} and X $)...))
        psi_init = L('$')
        for sym in reversed(C0):
            psi_init = AND(L(sym), X(psi_init))
        psi_init = AND(L('$'), X(psi_init))

        # psi_per: G($ -> X(~$ and X(~$ ... X $)))
        per_body = L('$')
        for _ in range(m):
            per_body = AND(N(L('$')), X(per_body))
        psi_per = G(IMP(L('$'), X(per_body)))

        # psi_trans: G(big_and over (u,v,w) in Gamma x A x Gamma)
        trans_items = []
        for u in Gamma_tm:
            for v in A:
                for w in Gamma_tm:
                    lhs = AND(L(u), X(AND(L(v), X(L(w)))))
                    rhs = Xpow(m + 2, L(tau(u, v, w)))
                    trans_items.append(IMP(lhs, rhs))
        psi_trans = G(balanced_AND(trans_items))

        # psi_acc: F(or_{c in Lam} (qacc, c))
        acc_disj = BOT()
        for c in Lam:
            acc_disj = O(acc_disj, L(('qacc', c)))
        psi_acc = F(acc_disj)

        return AND(AND(psi_init, psi_per), AND(psi_trans, psi_acc)), m, C0

    # Accepting input x = ('1',) -> m = 4
    acc_1, m1, C0_1 = build_Acc_x(('1',))
    C1_1 = ['B', '0', ('qacc', 'B'), 'B']
    # True accepting run: ($ C0_1) ($ C1_1)^omega
    stem_1 = ('$',) + tuple(C0_1)
    loop_1 = ('$',) + tuple(C1_1)
    subs_1, vals_1 = eval_ltl_lasso(acc_1, stem_1, loop_1)
    assert vals_1[-1][0] == 1, "True accepting run must satisfy Acc_1!"

    # Mutated runs must ALL fail Acc_1:
    # 1) Wrong initial cell
    bad_init_stem = ('$', 'B', ('q0', '0'), 'B', 'B')
    assert eval_ltl_lasso(acc_1, bad_init_stem, loop_1)[1][-1][0] == 0
    # 2) Wrong '$' period
    assert eval_ltl_lasso(acc_1, stem_1, ('$', 'B', ('qacc', 'B'), 'B'))[1][-1][0] == 0
    # 3) Wrong transition (cell 1 stays '1' instead of '0')
    bad_trans_loop = ('$', 'B', '1', ('qacc', 'B'), 'B')
    assert eval_ltl_lasso(acc_1, stem_1, bad_trans_loop)[1][-1][0] == 0
    # 4) Missing acceptance (loop in qrej instead)
    bad_acc_loop = ('$', 'B', ('qrej', '0'), 'B', 'B')
    assert eval_ltl_lasso(acc_1, stem_1, bad_acc_loop)[1][-1][0] == 0

    # Check Phi_1 = Phi(not Acc_1) on u * #^omega (SAT) vs u * ## * alpha_0 (UNSAT)
    phi_1 = N(Fplus(AND(L('#'), X(AND(AND(N(L('#')), N(Fplus(L('#')))), acc_1)))))
    for prefix in [(), ('#',), ('$', '0', '#')]:
        assert eval_ltl_lasso(phi_1, prefix, ('#',))[1][-1][0] == 1
        assert eval_ltl_lasso(phi_1, prefix + ('#', '#') + stem_1, loop_1)[1][-1][0] == 0

    # Rejecting input x = ('0',) -> m = 4; true run loops in C1_0 = [B, (qrej, 0), B, B]
    acc_0, m0, C0_0 = build_Acc_x(('0',))
    stem_0 = ('$',) + tuple(C0_0)
    loop_0 = ('$', 'B', ('qrej', '0'), 'B', 'B')
    assert eval_ltl_lasso(acc_0, stem_0, loop_0)[1][-1][0] == 0
    # Fake accepting run claiming qacc on rejecting input violates transitions:
    fake_loop_0 = ('$', 'B', ('qacc', '0'), 'B', 'B')
    assert eval_ltl_lasso(acc_0, stem_0, fake_loop_0)[1][-1][0] == 0
    print(f"[Test 4: PSPACE-Hardness] Lemma 4 (15/15 cases) & Theorem 2 explicit TM encoding verified 100%.")


# ---------------------------------------------------------------------------
# Test 5: Section 6 Corollary 2 (Eventual Liveness / Factor Universality)
# ---------------------------------------------------------------------------

def lift_to_product_alphabet(psi, gamma):
    """Rewrite psi over gamma into tilde_psi over gamma x {0, 1}."""
    tag = psi[0]
    if tag == 'T':
        return T()
    if tag == 'L':
        a = psi[1]
        return O(L((a, 0)), L((a, 1)))
    if tag == 'N':
        return N(lift_to_product_alphabet(psi[1], gamma))
    if tag in ('O', 'XU'):
        return (tag, lift_to_product_alphabet(psi[1], gamma), lift_to_product_alphabet(psi[2], gamma))
    raise ValueError(tag)


def forward_eventually_live(V, root_idx, fwd_V, sigma):
    """Direct forward check of eventual liveness on A_trim:
    exists reachable non-empty macrostate S of A_trim that CANNOT reach empty set.
    """
    F_set = frozenset(v for v in V if (v >> root_idx) & 1)
    if not F_set:
        return False
    visited = {F_set}
    q = deque([F_set])
    rev = {F_set: set()}
    can_kill = set()
    while q:
        S = q.popleft()
        if not S:
            can_kill.add(S)
            continue
        for a in sigma:
            nxt = frozenset(w for u in S for w in fwd_V[u][a])
            rev.setdefault(nxt, set()).add(S)
            if nxt not in visited:
                visited.add(nxt)
                q.append(nxt)
    bq = deque(can_kill)
    while bq:
        st = bq.popleft()
        for prev in rev.get(st, ()):
            if prev not in can_kill:
                can_kill.add(prev)
                bq.append(prev)
    return len(can_kill) < len(visited)


def backward_eventually_live(V, root_idx, T_map, sigma):
    """Direct backward dead-sink check:
    Z = {v in V : forall x, T_x(v) not in F}.
    Eventually live iff exists v in V that cannot reach Z under T_a.
    """
    F_set = set(v for v in V if (v >> root_idx) & 1)
    pre = {(a, u): [] for a in sigma for u in V}
    for v in V:
        for a in sigma:
            pre[(a, T_map[(a, v)])].append(v)
    # States that CAN reach F under T_a:
    can_hit_F = set(F_set)
    q = deque(F_set)
    while q:
        u = q.popleft()
        for a in sigma:
            for p in pre[(a, u)]:
                if p not in can_hit_F:
                    can_hit_F.add(p)
                    q.append(p)
    Z = set(V) - can_hit_F
    # States that CAN reach Z under T_a:
    can_hit_Z = set(Z)
    zq = deque(Z)
    while zq:
        u = zq.popleft()
        for a in sigma:
            for p in pre[(a, u)]:
                if p not in can_hit_Z:
                    can_hit_Z.add(p)
                    zq.append(p)
    return len(can_hit_Z) < len(V)


def test_corollary_2_eventual_liveness():
    gamma = ('a', 'b')
    sigma_prod = tuple((g, bit) for g in gamma for bit in (0, 1))
    one = O(L(('a', 1)), L(('b', 1)))
    gf_one = G(Fplus(one))
    a, b = L('a'), L('b')

    cases = [
        ("T (live => ev live)", T(), True),
        ("bot (not ev live)", BOT(), False),
        ("a (not live, YES ev live: x=a)", a, True),
        ("G a (safety, not ev live: b forbidden)", G(a), False),
        ("F a (live => ev live)", F(a), True),
        ("GF a (live => ev live)", GF(a), True),
        ("a and GF b (not live, YES ev live: x=a)", AND(a, GF(b)), True),
        ("a and G b (not ev live: a after pos0 forbidden)", AND(a, X(G(b))), False),
        ("F(a and X a) (live => ev live)", F(AND(a, X(a))), True),
        ("G(a -> X b) (not ev live: aa forbidden)", G(IMP(a, X(b))), False),
        ("a and X(b and X(F a)) (ev live: x=ab)", AND(a, X(AND(b, X(F(a))))), True),
        ("O(G(a), X(a and X(b))) (ev live: x=ba)", O(G(a), X(AND(a, X(b)))), True),
        ("G(a or X a) (not ev live: bb forbidden)", G(O(a, X(a))), False),
        ("FG(a) (live => ev live)", FG(a), True),
        ("a XU b (not live? wait: b -> T, a->XU; check!)", XU(a, b), True),
        ("G(not(a and X b)) (not ev live: ab forbidden)", G(N(AND(a, X(b)))), False),
    ]
    for name, psi, expected in cases:
        _, r_psi, V_psi, T_psi, fwd_psi, _, _, _, _ = build_profile_system(psi, gamma)
        ev_fwd = forward_eventually_live(V_psi, r_psi, fwd_psi, gamma)
        ev_bwd = backward_eventually_live(V_psi, r_psi, T_psi, gamma)
        assert ev_fwd == expected, f"Eventual liveness forward mismatch on {name}: {ev_fwd} != {expected}"
        assert ev_bwd == expected, f"Eventual liveness backward mismatch on {name}: {ev_bwd} != {expected}"

        # Reduction Phi = tilde_psi and G(T XU one) over gamma x {0, 1}
        phi_lift = AND(lift_to_product_alphabet(psi, gamma), gf_one)
        _, _, _, mon_lift, _ = check_formula(f"Cor2({name})", phi_lift, sigma_prod)
        assert mon_lift == (not expected), f"Cor2 reduction mismatch on {name}: mon={mon_lift}, ev={expected}"
    print(f"[Test 5: Corollary 2 Eventual Liveness] All {len(cases)} formulas matched 3-way (forward, backward, co-mon reduction)!")


if __name__ == "__main__":
    test_lemmas_1_and_2()
    test_theorem_1_and_corollary_1()
    test_propositional_ltl_remark()
    test_pspace_hardness()
    test_corollary_2_eventual_liveness()
    print("PASS")
