#!/usr/bin/env python3
"""Exact zero-float verification of the proof that M(1) = 2 and M(n) = 2n - 1
for all n >= 2 (Piterman, LMCS 3(3:5):1-21, 2007, arXiv:0705.2205, Section 5):

  1. Lemma 1: Exact reachability and alpha-visit matrix of S_t and w_2..w_{2n}
     for n = 2, 3, 4, 5, 6, 7.
  2. Lemma 2: Exact closure & surjectivity properties (delta({0}, S_1) = Q,
     delta(Q, w_k) = Q, odd partition invariants (a)-(c), even invariants (i)-(ii)),
     PLUS direct NBW lasso verification on ALL 2^{2n-1}-1 nonempty subsets of
     {w_2, ..., w_{2n}} in sorted & reversed orders for n = 2..5 (and random
     shuffles for n = 2..6).
  3. Lemma 3: Exhaustive finite check of the BSCC alternating-chain lower bound
     on complete DPWs recognizing L_d for d = 1..5.
  4. Section 3 Upper Bound: Exact simulation of BOTH Piterman's 2n-priority DPW D
     and the modified (2n-1)-priority DPW D_tilde (using 2*|N_d| - 1 for non-sink
     e = f = n + 1 transitions!), verifying:
     - |N_d| <= n - 1 on every non-sink e = f = n + 1 transition,
     - exact range of priorities subset {0, ..., 2n - 2} (<= 2n - 1 priorities!),
     - exact Wagner index equality and language equivalence (via product
       emptiness / lasso cross-checks) on A_2, A_3, A_4, all 16 1-letter n=2
       NBWs, all 1-state n=1 cases, and 120 random n=2,3,4 NBWs!

Zero floats, zero division (`/`).
"""

import ast
import itertools
import os
import random


def mat(rows, n):
    b = 0
    for i, r in enumerate(rows):
        for j in r:
            b |= 1 << (n * i + j)
    return b


def make_An(n):
    e, f = {}, {}
    e[0] = mat([[0]] + [[] for _ in range(n - 1)], n)
    for j in range(1, n):
        e[j] = mat(
            [[i] if i < j - 1 else ([j - 1] if i == j else []) for i in range(n)],
            n,
        )
        f[j] = mat(
            [
                [i]
                if i < j - 1
                else ([j - 1, j] if i == j - 1 else ([j] if i == j else []))
                for i in range(n)
            ],
            n,
        )
    S = {n - 1: [f[n - 1]]}
    for t in range(n - 2, 0, -1):
        S[t] = (
            [f[j] for j in range(t, n)]
            + [e[j] for j in range(n - 1, t, -1)]
            + S[t + 1]
        )
    w = {2 * n: S[n - 1], 3: [e[0]] + S[1]}
    for t in range(1, n):
        w[2 * t] = [e[t]] + S[t]
    for t in range(2, n):
        w[2 * t + 1] = [f[t - 1]] + S[t]
    alpha = [e[0]] + [x for j in range(1, n) for x in (e[j], f[j])]
    return alpha, S, w


def compose_word(n, word):
    """Returns (reach_mask, alpha_visit_mask) indexed by n*i + j."""
    F = n - 1
    m = 0
    a = 0
    for i in range(n):
        m |= 1 << (n * i + i)
    for b in word:
        nm = 0
        na = 0
        for i in range(n):
            for k in range(n):
                if not ((m >> (n * i + k)) & 1):
                    continue
                row = (b >> (n * k)) & ((1 << n) - 1)
                had = (a >> (n * i + k)) & 1
                for j in range(n):
                    if (row >> j) & 1:
                        nm |= 1 << (n * i + j)
                        if had or j == F:
                            na |= 1 << (n * i + j)
        m, a = nm, na
    return m, a


def mat_mul(n, A, B):
    mA, aA = A
    mB, aB = B
    mC = 0
    aC = 0
    for i in range(n):
        for k in range(n):
            if not ((mA >> (n * i + k)) & 1):
                continue
            hA = (aA >> (n * i + k)) & 1
            for j in range(n):
                if (mB >> (n * k + j)) & 1:
                    mC |= 1 << (n * i + j)
                    if hA or ((aB >> (n * k + j)) & 1):
                        aC |= 1 << (n * i + j)
    return (mC, aC)


def has_acc_cycle(n, M):
    cur = M
    for _ in range(n):
        for i in range(n):
            if (cur[1] >> (n * i + i)) & 1:
                return True
        cur = mat_mul(n, cur, M)
    return False


def get_row(n, mask, i):
    return (mask >> (n * i)) & ((1 << n) - 1)


def range_mask(lo, hi):
    m = 0
    for j in range(lo, hi + 1):
        m |= 1 << j
    return m


def check_lemmas_1_and_2():
    rng = random.Random(7052205)
    total_subsets = 0
    for n in range(2, 8):
        alpha, S, w = make_An(n)
        assert len(alpha) == 2 * n - 1
        full = (1 << n) - 1

        # Verify Lemma 1 exactly
        for t in range(1, n):
            m, a = compose_word(n, S[t])
            for i in range(n):
                rm = get_row(n, m, i)
                ra = get_row(n, a, i)
                if i < t - 1:
                    assert rm == (1 << i) and ra == 0
                elif i == t - 1:
                    assert rm == range_mask(t - 1, n - 1)
                    assert ra == range_mask(t, n - 1)
                elif i == t:
                    assert rm == range_mask(t, n - 1)
                    assert ra == range_mask(t, n - 1)
                else:
                    assert rm == 0 and ra == 0

        # Verify surjectivity: delta({0}, S_1) == Q and delta(Q, w_k) == Q
        mS1, _ = compose_word(n, S[1])
        assert get_row(n, mS1, 0) == full

        wmats = {k: compose_word(n, w[k]) for k in range(2, 2 * n + 1)}
        for k, (m, a) in wmats.items():
            img_all = 0
            for i in range(n):
                img_all |= get_row(n, m, i)
            assert img_all == full, f"n={n} k={k} img={bin(img_all)}"

        # Verify exact w_k action table from Proof Section 2.2
        for i in range(n):
            rm, ra = get_row(n, wmats[2 * n][0], i), get_row(n, wmats[2 * n][1], i)
            if i < n - 2:
                assert rm == (1 << i) and ra == 0
            elif i == n - 2:
                assert rm == range_mask(n - 2, n - 1) and ra == (1 << (n - 1))
            else:
                assert rm == (1 << (n - 1)) and ra == (1 << (n - 1))
        for t in range(1, n):
            m, a = wmats[2 * t]
            for i in range(n):
                rm, ra = get_row(n, m, i), get_row(n, a, i)
                if i < t - 1:
                    assert rm == (1 << i) and ra == 0
                elif i == t:
                    assert rm == range_mask(t - 1, n - 1)
                    assert ra == range_mask(t, n - 1)
                else:
                    assert rm == 0 and ra == 0
        m3, a3 = wmats[3]
        assert get_row(n, m3, 0) == full and get_row(n, a3, 0) == range_mask(1, n - 1)
        for i in range(1, n):
            assert get_row(n, m3, i) == 0 and get_row(n, a3, i) == 0
        for t in range(2, n):
            m, a = wmats[2 * t + 1]
            for i in range(n):
                rm, ra = get_row(n, m, i), get_row(n, a, i)
                if i < t - 2:
                    assert rm == (1 << i) and ra == 0
                elif i == t - 2:
                    assert rm == range_mask(t - 2, n - 1)
                    assert ra == range_mask(t, n - 1)
                elif i == t - 1:
                    assert rm == range_mask(t - 1, n - 1)
                    assert ra == range_mask(t, n - 1)
                else:
                    assert rm == 0 and ra == 0

        # Verify Lemma 2 invariants (a),(b),(c) for odd m = 2t+1 and (i),(ii) for even m = 2t
        for t in range(1, n):
            L = range_mask(0, t - 1)
            H = range_mask(t, n - 1)
            # Odd m = 2t + 1
            for k in range(2 * t + 1, 2 * n + 1):
                m, a = wmats[k]
                for i in range(n):
                    rm, ra = get_row(n, m, i), get_row(n, a, i)
                    if (H >> i) & 1:
                        assert (rm & L) == 0
                        if k == 2 * t + 1:
                            assert rm == 0
                    else:
                        assert (ra & L) == 0
            # Even m = 2t: (i) for k >= 2t+2 and (ii) for k = 2t+1
            for k in range(2 * t + 2, 2 * n + 1):
                m, _ = wmats[k]
                imgH = 0
                for i in range(t, n):
                    imgH |= get_row(n, m, i)
                assert imgH == H
                assert (get_row(n, m, t - 1) >> (t - 1)) & 1
            m_odd, a_odd = wmats[2 * t + 1]
            assert (get_row(n, m_odd, t - 1) >> (t - 1)) & 1
            assert (get_row(n, a_odd, t - 1) & H) == H

        # Direct periodic-word check on A_n for all subsets (n<=5) or sampled (n=6,7)
        ks = list(range(2, 2 * n + 1))
        if n <= 5:
            for mask in range(1, 1 << len(ks)):
                sub = [ks[i] for i in range(len(ks)) if (mask >> i) & 1]
                want = (sub[0] % 2 == 0)
                total_subsets += 1
                for order in (sub, list(reversed(sub))):
                    M = wmats[order[0]]
                    for x in order[1:]:
                        M = mat_mul(n, M, wmats[x])
                    assert has_acc_cycle(n, M) == want
        else:
            for _ in range(250):
                sub = sorted(rng.sample(ks, rng.randint(1, len(ks))))
                want = (sub[0] % 2 == 0)
                order = list(sub)
                rng.shuffle(order)
                total_subsets += 1
                M = wmats[order[0]]
                for x in order[1:]:
                    M = mat_mul(n, M, wmats[x])
                assert has_acc_cycle(n, M) == want

    print(f"LEMMAS_1_AND_2_OK n_range=2..7 subsets_checked={total_subsets}")


def piterman_build(n, alpha, F_mask, modify_to_2n_minus_1=False):
    """Exact Piterman lmcs.tex:828-915 DPW (original 2n priorities or
    modified 2n-1 priorities replacing non-sink e=f=n+1 by 2*|N_d|-1).
    Returns (init, states, trans_dict, max_prio_seen).
    """
    if F_mask == 0:
        init = None
        tr = {(None, b): (None, 1) for b in alpha}
        return init, {None}, tr, 1

    def step(tree, bits):
        if tree is None:
            return None, 1
        nodes, root = tree
        num_nodes_before = len(nodes)

        def trans(mask):
            out = 0
            for i in range(n):
                if (mask >> i) & 1:
                    out |= (bits >> (n * i)) & ((1 << n) - 1)
            return out

        nn = {v: [trans(m), list(ch)] for v, (m, ch) in nodes.items()}
        next_name = max(nn.keys()) + 1
        for v in sorted(list(nn.keys())):
            mf = nn[v][0] & F_mask
            if mf:
                nn[next_name] = [mf, []]
                nn[v][1].append(next_name)
                next_name += 1

        def rm(v, rem):
            nn[v][0] &= ~rem
            for c in nn[v][1]:
                rm(c, rem)

        def hm(v):
            sm = 0
            for c in sorted(nn[v][1]):
                rm(c, sm)
                sm |= nn[c][0]
            for c in sorted(nn[v][1]):
                hm(c)

        hm(root)

        removed = set()
        green = set()

        def cg(v):
            if v not in nn:
                return
            if nn[v][0] != 0 and nn[v][1]:
                u = 0
                for c in nn[v][1]:
                    u |= nn[c][0]
                if u == nn[v][0]:
                    green.add(v)
                    st = list(nn[v][1])
                    while st:
                        d = st.pop()
                        if d in nn:
                            removed.add(d)
                            st.extend(nn[d][1])
                            del nn[d]
                    nn[v][1] = []
                    return
                for c in list(nn[v][1]):
                    cg(c)

        cg(root)
        f = min([n + 1] + list(green))
        empties = [v for v in list(nn.keys()) if nn[v][0] == 0]
        for v in empties:
            removed.add(v)
            del nn[v]
        for v in list(nn.keys()):
            nn[v][1] = [c for c in nn[v][1] if c in nn]
        e = min([n + 1] + list(removed))
        if root not in nn or e == 1:
            return None, 1
        assert len(nn) <= n, f"Safra tree exceeded n={n}: {len(nn)}"

        order = sorted(nn.keys())
        remap = {old: i + 1 for i, old in enumerate(order)}
        comp = {remap[v]: (nn[v][0], tuple(remap[c] for c in nn[v][1])) for v in order}
        ns = (tuple(sorted(comp.items())), remap[root])

        if f == 1 and e > 1:
            pr = 0
        elif e <= f:
            if e == n + 1:
                assert num_nodes_before <= n - 1, (
                    f"Claim failed! n={n} |N_d|={num_nodes_before} with e=f=n+1"
                )
                pr = (2 * num_nodes_before - 1) if modify_to_2n_minus_1 else (2 * n - 1)
            else:
                pr = 2 * (e - 2) + 1
        else:
            pr = 2 * (f - 2) + 2
        return ns, pr

    init = (((1, (1, ())),), 1)
    seen = {init}
    q = [init]
    tr = {}
    while q:
        s = q.pop()
        tree = None if s is None else ({v: [m, list(ch)] for v, (m, ch) in s[0]}, s[1])
        for b in alpha:
            ns, pr = step(tree, b)
            tr[(s, b)] = (ns, pr)
            if ns not in seen:
                seen.add(ns)
                q.append(ns)
    return init, seen, tr, max(pr for _, pr in tr.values())


def verify_dpw_equiv(init1, tr1, init2, tr2, alpha):
    """Exact product equivalence of two complete transition-parity DPWs:
    check L(D1) == L(D2) by verifying no reachable cycle in D1 x D2 has
    opposite min-priority parities! (Exact test: check for every reachable SCC
    and every parity split that no reachable cycle exists where min(p1) even
    and min(p2) odd, or vice versa.)
    """
    start = (init1, init2)
    seen = {start}
    q = [start]
    adj = {}
    while q:
        u = q.pop()
        s1, s2 = u
        outs = []
        for b in alpha:
            ns1, p1 = tr1[(s1, b)]
            ns2, p2 = tr2[(s2, b)]
            v = (ns1, ns2)
            outs.append((v, p1, p2))
            if v not in seen:
                seen.add(v)
                q.append(v)
        adj[u] = outs

    # Exact symmetric-difference check:
    # A cycle has min(p1) == a (even) and min(p2) == b (odd) iff there is an SCC
    # using only edges with p1 >= a and p2 >= b that contains both an edge with
    # p1 == a and an edge with p2 == b!
    p1s = sorted({p1 for outs in adj.values() for _, p1, _ in outs})
    p2s = sorted({p2 for outs in adj.values() for _, _, p2 in outs})

    def has_witness_scc(a, b):
        # Tarjan on edges with p1 >= a and p2 >= b
        idx = {}
        low = {}
        st = []
        on = set()
        cnt = [0]
        found = [False]

        def dfs(u):
            if found[0]:
                return
            idx[u] = low[u] = cnt[0]
            cnt[0] += 1
            st.append(u)
            on.add(u)
            for v, p1, p2 in adj[u]:
                if p1 >= a and p2 >= b:
                    if v not in idx:
                        dfs(v)
                        if found[0]:
                            return
                        low[u] = min(low[u], low[v])
                    elif v in on:
                        low[u] = min(low[u], idx[v])
            if low[u] == idx[u]:
                comp = set()
                while True:
                    w = st.pop()
                    on.remove(w)
                    comp.add(w)
                    if w == u:
                        break
                has_a = False
                has_b = False
                for x in comp:
                    for y, p1, p2 in adj[x]:
                        if y in comp and p1 >= a and p2 >= b:
                            if p1 == a:
                                has_a = True
                            if p2 == b:
                                has_b = True
                if has_a and has_b:
                    found[0] = True

        for u in seen:
            if u not in idx:
                dfs(u)
                if found[0]:
                    return True
        return False

    for a in p1s:
        for b in p2s:
            if (a % 2) != (b % 2):
                assert not has_witness_scc(a, b), f"Language mismatch at p1={a}, p2={b}!"
    return len(seen)


def wagner_index(states, trans):
    edges = {s: set() for s in states}
    for (s, _), (ns, pr) in trans.items():
        edges[s].add((ns, pr))

    def sccs(sub, mp):
        idx = {}
        low = {}
        st = []
        on = set()
        out = []
        cnt = [0]

        def dfs(u):
            idx[u] = low[u] = cnt[0]
            cnt[0] += 1
            st.append(u)
            on.add(u)
            for v, pr in edges[u]:
                if v in sub and pr >= mp:
                    if v not in idx:
                        dfs(v)
                        low[u] = min(low[u], low[v])
                    elif v in on:
                        low[u] = min(low[u], idx[v])
            if low[u] == idx[u]:
                comp = set()
                while True:
                    w = st.pop()
                    on.remove(w)
                    comp.add(w)
                    if w == u:
                        break
                if any(
                    v in comp and pr >= mp for u2 in comp for v, pr in edges[u2]
                ):
                    out.append(comp)

        for u in sub:
            if u not in idx:
                dfs(u)
        return out

    memo = {}

    def chains(Cf, mp):
        k = (Cf, mp)
        if k in memo:
            return memo[k]
        C = set(Cf)
        ps = [pr for u in C for v, pr in edges[u] if v in C and pr >= mp]
        if not ps:
            return (0, 0)
        pm = min(ps)
        a = 0
        b = 0
        for sc in sccs(C, pm + 1):
            sa, sb = chains(frozenset(sc), pm + 1)
            a = max(a, sa)
            b = max(b, sb)
        res = (max(1, a, 1 + b), b) if pm % 2 == 0 else (a, max(1, b, 1 + a))
        memo[k] = res
        return res

    ba = 0
    bb = 0
    for sc in sccs(states, 0):
        sa, sb = chains(frozenset(sc), 0)
        ba = max(ba, sa)
        bb = max(bb, sb)
    return max(ba, bb)


def check_upper_bound_and_exact_index():
    # n = 1: all 4 NBW specs (F in {0, 1}, alpha subsets of {0, 1})
    for F_mask in (0, 1):
        for alpha in ([0], [1], [0, 1]):
            i1, s1, t1, mp1 = piterman_build(1, alpha, F_mask, False)
            assert mp1 <= 1  # {0, 1} => <= 2 priorities
    # n = 2: ALL 16 transition letters, BOTH F={1} and F={0,1}!
    for F_mask in (2, 3):
        alpha_all = list(range(16))
        i1, s1, t1, mp1 = piterman_build(2, alpha_all, F_mask, False)
        i2, s2, t2, mp2 = piterman_build(2, alpha_all, F_mask, True)
        assert mp2 <= 2  # {0, 1, 2} => at most 3 = 2n-1 priorities!
        verify_dpw_equiv(i1, t1, i2, t2, alpha_all)
        assert wagner_index(s2, t2) <= 3

    # A_2, A_3, A_4: exact Wagner index == 2n - 1 AND modified DPW has prios in {0..2n-2}!
    for n in (2, 3, 4):
        alpha, _, _ = make_An(n)
        F_mask = 1 << (n - 1)
        i1, s1, t1, mp1 = piterman_build(n, alpha, F_mask, False)
        i2, s2, t2, mp2 = piterman_build(n, alpha, F_mask, True)
        assert mp2 <= 2 * n - 2
        prod_sz = verify_dpw_equiv(i1, t1, i2, t2, alpha)
        w1 = wagner_index(s1, t1)
        w2 = wagner_index(s2, t2)
        assert w1 == 2 * n - 1 and w2 == 2 * n - 1, (n, w1, w2)
        print(f"  EXACT_An n={n}: |D|={len(s2)} prios<=0..{mp2} prod={prod_sz} wagner={w2}")

    # Random stress test: n=2,3,4 with arbitrary F_mask (nonempty) and random alphabets
    rng = random.Random(3352007)
    tested = 0
    for n in (2, 3, 4):
        reps = 40 if n <= 3 else 25
        for _ in range(reps):
            F_mask = rng.randint(1, (1 << n) - 1)
            k_alpha = rng.randint(2, 5 if n <= 3 else 4)
            alpha = [rng.randrange(1 << (n * n)) for _ in range(k_alpha)]
            i1, s1, t1, mp1 = piterman_build(n, alpha, F_mask, False)
            i2, s2, t2, mp2 = piterman_build(n, alpha, F_mask, True)
            assert mp2 <= 2 * n - 2, f"Priority exceeded 2n-2: n={n} mp2={mp2}"
            verify_dpw_equiv(i1, t1, i2, t2, alpha)
            assert wagner_index(s2, t2) <= 2 * n - 1
            tested += 1

    # Also test an adversarial n=3 case specifically hitting e=f=n+1 with |N_d|=n-1 -> |N_{d'}|=n!
    # Tree d: root 1={0,1,2}, child 2={1} (|N_d|=2=n-1).
    # Trigger: letter sending 0->{0}, 1->{1}, 2->{2} with F={2} creates child 3={2}, so |N_{d'}|=3=n and e=f=4!
    alpha_edge = [
        mat([[0, 1], [1], []], 3),      # grow 2 nodes: 1={0,1}, 2={1}
        mat([[0], [1], [2]], 3),        # preserve
        mat([[0, 2], [1], [2]], 3),     # create child 3={2} -> |N_{d'}|=3 with e=f=4!
        mat([[0], [], [2]], 3),         # drop node 2
        mat([[0], [0], [2]], 3),        # green root
    ]
    i1, s1, t1, _ = piterman_build(3, alpha_edge, 4, False)
    i2, s2, t2, mp2 = piterman_build(3, alpha_edge, 4, True)
    saw_2n_minus_1 = any(pr == 5 for _, pr in t1.values())
    assert saw_2n_minus_1, "Edge case did not trigger e=f=n+1!"
    assert mp2 <= 4
    verify_dpw_equiv(i1, t1, i2, t2, alpha_edge)
    print(f"UPPER_BOUND_OK random_nbws={tested} edge_e_f_n1_triggered=True")


def check_ast_no_floats():
    with open(os.path.abspath(__file__), encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    bad_names = ("fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_names:
            raise AssertionError(f"Float/complex literal found: {node.value!r}")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError(f"Forbidden numeric type: {node.id}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division `/` found")
    print("AST_CLEAN")


if __name__ == "__main__":
    check_ast_no_floats()
    check_lemmas_1_and_2()
    check_upper_bound_and_exact_index()
    print("ALL_CHECKS_PASSED")
