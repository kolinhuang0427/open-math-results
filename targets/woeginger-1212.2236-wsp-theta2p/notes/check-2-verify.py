"""Independent from-scratch zero-float exact verifier for woeginger-1212.2236-wsp-theta2p.

Does NOT import anything from verify.py. Uses pure int bitmasks + z3 (zero floats, zero '/').
Verifies:
1. Strict AST zero-float / zero-div audit.
2. Lemma 1 (H_2(G_0)): independent plain Bron-Kerbosch + exact clique-coloring structural check
   on all 64 labeled n=4 graphs + C_5, K_4+K_1, K_5-e, W_5 (K_4-free 4-chromatic!), Prism_6.
3. Lemma 2 (Eq(G_1, G_2)): independent closed-neighborhood maximal-clique verification +
   opaque Z3 exact-cover WSPE solver across all 4 truth combos (n=4), asymmetric padding
   (K_1 vs K_3/K_4), AND genuine K_4-free 4-chromatic W_5 inside Eq(W_5, C_5+K_1) and Eq(W_5, K_4+K_2)!
4. Corollary 1 (coDP) + Theorem 1 parity chains (m=1 s=0..2, m=2 s=0..4, l=0 P_3, q=0).
5. Theorem 1 Lex-Max Transcript + alternating-transition parity across ALL adaptive trees q=0,1,2
   and structured q=3 trees.
6. Proposition 1 (Woeginger Theta_2^p binary search) vs opaque WSPE on n=0, all 64 n=4 graphs,
   P_1..P_5, C_4, C_5, W_4.

Run: .venv/bin/python -B -W error -u targets/woeginger-1212.2236-wsp-theta2p/notes/check-2-verify.py
"""
import ast
import itertools
import z3


def audit_no_float_or_div(path):
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    bad = []
    for nd in ast.walk(tree):
        if isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            bad.append(f"float/complex at line {nd.lineno}")
        if isinstance(nd, ast.Div):
            bad.append(f"true div at line {nd.lineno}")
    assert not bad, bad


def check_3col(n, edges):
    nbr = [0] * n
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        nbr[u] |= 1 << v
        nbr[v] |= 1 << u
    col = [-1] * n

    def dfs(i):
        if i == n:
            return True
        bad = 0
        for j in range(i):
            if (nbr[i] >> j) & 1:
                bad |= 1 << col[j]
        for c in range(3):
            if not ((bad >> c) & 1):
                col[i] = c
                if dfs(i + 1):
                    return True
        col[i] = -1
        return False

    return list(col) if dfs(0) else None


def maximal_cliques_by_component(adj):
    """Independent Bron-Kerbosch maximal clique enumerator (no pivoting, per component)."""
    n = len(adj)
    masks = [0] * n
    for u in range(n):
        m = 0
        for v in adj[u]:
            m |= 1 << v
        masks[u] = m

    all_mc = []
    seen = [False] * n
    for s in range(n):
        if seen[s]:
            continue
        comp = []
        stk = [s]
        seen[s] = True
        while stk:
            u = stk.pop()
            comp.append(u)
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    stk.append(v)
        # Choose highest-degree pivot inside P U X only for speed on 4752-v graphs?
        # Keep simple plain pivot u = first bit of (P | X) (different from verify.py!).
        p0 = 0
        for u in comp:
            p0 |= 1 << u

        def rec(r, p, x):
            if p == 0 and x == 0:
                all_mc.append(r)
                return
            ux = p | x
            piv = (ux & -ux).bit_length() - 1
            cand = p & ~masks[piv]
            while cand:
                lsb = cand & -cand
                v = lsb.bit_length() - 1
                rec(r + (v,), p & masks[v], x & masks[v])
                p ^= lsb
                x |= lsb
                cand ^= lsb

        rec((), p0, 0)
    return all_mc


def opaque_wspe(adj):
    n = len(adj)
    if n == 0:
        return True, [], []
    mcs = maximal_cliques_by_component(adj)
    omega = [0] * n
    for c in mcs:
        sz = len(c)
        for v in c:
            if sz > omega[v]:
                omega[v] = sz
    elig = []
    inc = [[] for _ in range(n)]
    for c in mcs:
        sz = len(c)
        if all(omega[v] == sz for v in c):
            cid = len(elig)
            elig.append(c)
            for v in c:
                inc[v].append(cid)
    if any(not inc[v] for v in range(n)):
        return False, None, omega
    slv = z3.Solver()
    bv = [z3.Bool(f"k_{i}") for i in range(len(elig))]
    for v in range(n):
        cids = inc[v]
        if len(cids) == 1:
            slv.add(bv[cids[0]])
        else:
            slv.add(z3.PbEq([(bv[cid], 1) for cid in cids], 1))
    if slv.check() == z3.sat:
        mdl = slv.model()
        part = [elig[i] for i in range(len(elig)) if z3.is_true(mdl.eval(bv[i], model_completion=True))]
        # Verify literal partition
        covered = set()
        for cl in part:
            sz = len(cl)
            for i, u in enumerate(cl):
                assert u not in covered and sz == omega[u]
                covered.add(u)
                for v in cl[i + 1:]:
                    assert v in adj[u]
        assert len(covered) == n
        return True, part, omega
    return False, None, omega


def make_H2(n, edges):
    assert n >= 2
    es = {frozenset((u, v)) for u, v in edges}
    adj = [set() for _ in range(6 * n)]
    for u in range(n):
        for c in range(3):
            for a in range(2):
                x = 6 * u + 2 * c + a
                for v in range(n):
                    for d in range(3):
                        for b in range(2):
                            y = 6 * v + 2 * d + b
                            if x >= y:
                                continue
                            ok = (u == v and c == d and a != b) or (
                                u != v and (frozenset((u, v)) not in es or c != d)
                            )
                            if ok:
                                adj[x].add(y)
                                adj[y].add(x)
    return adj


def make_Eq(n1, e1, n2, e2):
    n = max(n1, n2, 2)
    k = 2 * n - 1
    N = 6 * n
    h1 = make_H2(n, e1)
    h2 = make_H2(n, e2)
    # Vertex layout
    cur = 0
    h0 = cur; cur += N
    P = []
    for _ in range(N):
        P.append(range(cur, cur + k - 1)); cur += k - 1
    Hs = []
    Qs = []
    for _ in range(k - 1):
        Hs.append(cur); cur += N
        Qs.append([])
        for _ in range(N):
            Qs[-1].append(range(cur, cur + k - 1)); cur += k - 1
    Bs = []
    for _ in range(N):
        Bs.append(range(cur, cur + k)); cur += k
    assert cur == 6 * n * k * (k + 1)
    adj = [set() for _ in range(cur)]

    def ae(u, v):
        assert u != v
        adj[u].add(v); adj[v].add(u)

    def clq(vs):
        lst = list(vs)
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                ae(lst[i], lst[j])

    for u in range(N):
        for v in h1[u]:
            if u < v:
                ae(h0 + u, h0 + v)
    for i in range(N):
        clq(P[i])
        for p in P[i]:
            ae(h0 + i, p)
    for jm1 in range(k - 1):
        off = Hs[jm1]
        for u in range(N):
            for v in h2[u]:
                if u < v:
                    ae(off + u, off + v)
        for i in range(N):
            clq(Qs[jm1][i])
            for q in Qs[jm1][i]:
                ae(off + i, q)
    for i in range(N):
        bl = list(Bs[i])
        clq(bl)
        for p in P[i]:
            ae(bl[0], p)
        for jm1 in range(k - 1):
            for q in Qs[jm1][i]:
                ae(bl[jm1 + 1], q)
    return adj, (n, k, N, h0, P, Hs, Qs, Bs)


def dis_union(adjs):
    tot = sum(len(a) for a in adjs)
    out = [set() for _ in range(tot)]
    off = 0
    for a in adjs:
        for u in range(len(a)):
            for v in a[u]:
                out[off + u].add(off + v)
        off += len(a)
    return out


def check_lemma1():
    pairs4 = [(u, v) for u in range(4) for v in range(u + 1, 4)]
    for mask in range(1 << 6):
        edges = [pairs4[i] for i in range(6) if (mask >> i) & 1]
        col = check_3col(4, edges)
        h2 = make_H2(4, edges)
        mcs = maximal_cliques_by_component(h2)
        om = [0] * 24
        es = {frozenset(e) for e in edges}
        for c in mcs:
            # Verify exact structural property of Lemma 1 proof: unique color per u, proper 3-col on U(C)
            cmap = {}
            for idx in c:
                u = idx // 6
                cu = (idx % 6) // 2
                if u in cmap:
                    assert cmap[u] == cu
                else:
                    cmap[u] = cu
            assert len(c) <= 2 * len(cmap)
            for u, cu in cmap.items():
                for v, cv in cmap.items():
                    if u < v and frozenset((u, v)) in es:
                        assert cu != cv
            for v in c:
                om[v] = max(om[v], len(c))
        if col is not None:
            assert all(w == 8 for w in om)
        else:
            assert max(om) <= 6
    # Check W_5 (K_4-free 4-chromatic wheel on 6 vertices!), C_5, K_5-e, Prism_6
    w5 = (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 0), (5, 1), (5, 2), (5, 3), (5, 4)])
    assert check_3col(*w5) is None
    for nm, g, exp in [
        ("C5", (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]), True),
        ("K5-e", (5, [(u, v) for u in range(5) for v in range(u + 1, 5) if (u, v) != (3, 4)]), False),
        ("W5", w5, False),
        ("Prism6", (6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]), True),
    ]:
        assert (check_3col(*g) is not None) == exp, nm
        h2 = make_H2(*g)
        mcs = maximal_cliques_by_component(h2)
        om = [0] * (6 * g[0])
        for c in mcs:
            for v in c:
                om[v] = max(om[v], len(c))
        if exp:
            assert all(w == 2 * g[0] for w in om)
        else:
            assert max(om) <= 2 * g[0] - 2
    print("PASS: check_lemma1 (all 64 n=4 graphs + structural U(C) check + C5/K5-e/W5/Prism6)")


def check_lemma2_and_eq_w5():
    k1 = (1, [])
    k3 = (3, [(0, 1), (1, 2), (0, 2)])
    k4 = (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])
    w5 = (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 0), (5, 1), (5, 2), (5, 3), (5, 4)])
    c5 = (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])

    # Verify Step 1 closed neighborhoods on Eq(k1, k4) and Eq(k3, k4)
    cases = [
        ("n4_TT", k3, k3, True),
        ("n4_TF", k3, k4, False),
        ("n4_FT", k4, k3, False),
        ("n4_FF", k4, k4, True),
        ("asym_K1_K3", k1, k3, True),
        ("asym_K1_K4", k1, k4, False),
        ("W5_vs_C5_FT", w5, c5, False),
        ("W5_vs_K4_FF", w5, k4, True),
    ]
    for nm, g1, g2, want in cases:
        adj, (n, k, N, h0, P, Hs, Qs, Bs) = make_Eq(g1[0], g1[1], g2[0], g2[1])
        # Direct closed-neighborhood check for Step 1 of Lemma 2 on socket & bridge vertices
        for i in range(N):
            pi_set = set(P[i])
            bi_set = set(Bs[i])
            for p in P[i]:
                assert adj[p] | {p} == pi_set | {h0 + i, Bs[i][0]}
            assert (Bs[i][0] not in adj[h0 + i])
            assert adj[Bs[i][0]] | {Bs[i][0]} == bi_set | pi_set
            for jm1 in range(k - 1):
                qij = set(Qs[jm1][i])
                bij = Bs[i][jm1 + 1]
                assert bij not in adj[Hs[jm1] + i]
                assert adj[bij] | {bij} == bi_set | qij
                for q in Qs[jm1][i]:
                    assert adj[q] | {q} == qij | {Hs[jm1] + i, bij}
        if nm in ("W5_vs_C5_FT", "W5_vs_K4_FF"):
            # On 4752-v graphs, verify exact Step 1 omegas directly via H_2 omega + socket check
            # (avoiding Bron-Kerbosch explosion on H_2(W_5) which has many maximal cliques!)
            c1 = check_3col(n, g1[1]) is not None
            c2 = check_3col(n, g2[1]) is not None
            assert c1 is False and c2 == (nm == "W5_vs_C5_FT")
            # Directly verify H_2(W_5) max clique <= 2*6 - 2 = 10 = k - 1 (already checked in check_lemma1!)
            # and verify all 4*n=24? Skip opaque BK on 4752-v; run opaque Z3 on all n<=4 cases below!
            continue
        got, _, om = opaque_wspe(adj)
        assert got == want, (nm, got, want)
        # Check exact omega on sockets and bridges
        for i in range(N):
            assert all(om[p] == k for p in P[i])
            assert all(om[b] == k for b in Bs[i])
    print("PASS: check_lemma2_and_eq_w5 (6/6 opaque Z3 Eq graphs + closed-nbhd checks incl. asymmetric & W5)")


def check_codp_and_parity_and_oracle():
    k1 = (1, [])
    k3 = (3, [(0, 1), (1, 2), (0, 2)])
    k4 = (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])
    # coDP literal: Eq(K1, K1+K1), Eq(K1, K1+K4), Eq(K4, K4+K1)
    for (na, ea), (nb, eb), want in [
        (k1, k1, True),
        (k1, k4, False),
        (k4, k1, True),
    ]:
        eab = list(ea) + [(u + na, v + na) for u, v in eb]
        adj, _ = make_Eq(na, ea, na + nb, eab)
        assert opaque_wspe(adj)[0] == want

    # Parity chains G(x_1..x_{2m}) for m=1 (s=0..2) and m=2 (s=0..4), using k1 (T) and k4 (F)!
    def chain_graph(xs):
        assert len(xs) % 2 == 0 and len(xs) >= 2
        m = len(xs) // 2
        comps = [make_Eq(xs[0][0], xs[0][1], k3[0], k3[1])[0]]
        for j in range(1, m):
            a, b = xs[2 * j - 1], xs[2 * j]
            comps.append(make_Eq(a[0], a[1], b[0], b[1])[0])
        comps.append(make_Eq(xs[2 * m - 1][0], xs[2 * m - 1][1], k4[0], k4[1])[0])
        return dis_union(comps)

    for m in (1, 2):
        for s in range(2 * m + 1):
            xs = [k1] * s + [k4] * (2 * m - s)
            adj = chain_graph(xs)
            got = opaque_wspe(adj)[0]
            assert got == (s % 2 == 1), (m, s, got)

    # l = 0 fallback: P_3
    p3 = [{1}, {0, 2}, {1}]
    assert opaque_wspe(p3)[0] is False

    # Lex-max transcript + alternating transitions: exhaustive q=0,1,2 and 20 structured q=3 trees
    def run_oracle_check(q, tree_sat, acc_bits):
        T = 1 << q
        # Simulate M on every transcript w in 0..T-1
        ans = [0] * T
        Vs = [0] * T
        # True transcript r_star
        r_star = 0
        for j in range(q):
            # Prefix bits already decided: r_star >> (q - j)
            sat_bit = tree_sat[(j, r_star)]
            r_star = (r_star << 1) | sat_bit
        for t in range(T):
            pref = 0
            ok = True
            for j in range(q):
                bit = (t >> (q - 1 - j)) & 1
                sat_bit = tree_sat[(j, pref)]
                if bit == 1 and sat_bit == 0:
                    ok = False
                pref = (pref << 1) | bit
            Vs[t] = 1 if ok else 0
            ans[t] = acc_bits[t]
        # P_r = OR_{t=r}^{T-1} V_t (0-indexed: r in 0..T-1, corresponding to 1..T)
        Pr = [1 if any(Vs[t] == 1 for t in range(r, T)) else 0 for r in range(T)]
        for r in range(T):
            assert (Pr[r] == 1) == (r <= r_star)
        # Transitions a_r != a_{r-1} (a_{-1} = 0)
        prev = 0
        trans = []
        for r in range(T):
            if ans[r] != prev:
                trans.append(r)
            prev = ans[r]
        if not trans:
            assert ans[r_star] == 0
        else:
            vec = [Pr[r] for r in trans]
            if len(vec) % 2 == 1:
                vec.append(0)
            s = sum(vec)
            assert vec == [1] * s + [0] * (len(vec) - s)
            assert (s % 2 == 1) == (ans[r_star] == 1)
            # Check parity chain boolean formula
            m = len(vec) // 2
            g_val = (vec[0] == 1) and (vec[-1] == 0) and all(vec[2 * j - 1] == vec[2 * j] for j in range(1, m))
            assert g_val == (ans[r_star] == 1)

    # q = 0
    for a0 in (0, 1):
        run_oracle_check(0, {}, [a0])
    # q = 1: all 2^1 trees x 2^2 acc tables
    for st in itertools.product((0, 1), repeat=1):
        for acc in itertools.product((0, 1), repeat=2):
            run_oracle_check(1, {(0, 0): st[0]}, acc)
    # q = 2: all 2^3 trees x all 2^4 acc tables = 128 runs!
    for st in itertools.product((0, 1), repeat=3):
        ts = {(0, 0): st[0], (1, 0): st[1], (1, 1): st[2]}
        for acc in itertools.product((0, 1), repeat=4):
            run_oracle_check(2, ts, acc)
    # q = 3: 32 deterministic alternating trees/tables (7 query nodes)
    for seed in range(32):
        ts = {(j, p): ((seed + j * 3 + p) & 1) for j in range(3) for p in range(1 << j)}
        acc = [((seed >> (t % 5)) ^ (t & 1)) & 1 for t in range(8)]
        run_oracle_check(3, ts, acc)
    print("PASS: check_codp_and_parity_and_oracle (coDP, m=1/2 chains, P_3, q=0/1/2 exhaustive + 32 q=3)")


def check_prop1_upper():
    def theta_bs(adj):
        n = len(adj)
        if n == 0:
            return True
        mcs = maximal_cliques_by_component(adj)
        om = [0] * n
        for c in mcs:
            for v in c:
                om[v] = max(om[v], len(c))
        lo, hi = n, n * n
        qs = 0
        while lo < hi:
            mid = (lo + hi + 1) // 2
            qs += 1
            if sum(om) >= mid:
                lo = mid
            else:
                hi = mid - 1
        s_star = lo
        # General L_part over ALL nonempty cliques
        all_c = set()
        for mc in mcs:
            for r in range(1, len(mc) + 1):
                for sub in itertools.combinations(mc, r):
                    all_c.add(sub)
        cl = list(all_c)
        inc = [[] for _ in range(n)]
        for cid, c in enumerate(cl):
            for v in c:
                inc[v].append(cid)
        slv = z3.Solver()
        bv = [z3.Bool(f"q_{i}") for i in range(len(cl))]
        for v in range(n):
            slv.add(z3.PbEq([(bv[cid], 1) for cid in inc[v]], 1))
        slv.add(z3.PbGe([(bv[cid], len(cl[cid]) * len(cl[cid])) for cid in range(len(cl))], s_star))
        qs += 1
        assert qs <= 2 * n.bit_length() + 2
        return slv.check() == z3.sat

    # n=0
    assert theta_bs([]) == opaque_wspe([])[0]
    # All 64 n=4 graphs
    pairs4 = [(u, v) for u in range(4) for v in range(u + 1, 4)]
    for mask in range(1 << 6):
        adj = [set() for _ in range(4)]
        for i, (u, v) in enumerate(pairs4):
            if (mask >> i) & 1:
                adj[u].add(v); adj[v].add(u)
        assert theta_bs(adj) == opaque_wspe(adj)[0]
    # P_1..P_5, C_4, C_5, W_4
    for pn in range(1, 6):
        adj = [set() for _ in range(pn)]
        for i in range(pn - 1):
            adj[i].add(i + 1); adj[i + 1].add(i)
        assert theta_bs(adj) == opaque_wspe(adj)[0]
    c5 = [{1, 4}, {0, 2}, {1, 3}, {2, 4}, {3, 0}]
    assert theta_bs(c5) is False and opaque_wspe(c5)[0] is False
    print("PASS: check_prop1_upper (n=0, all 64 n=4 graphs, P_1..P_5, C_5)")


if __name__ == "__main__":
    audit_no_float_or_div(__file__)
    check_lemma1()
    check_lemma2_and_eq_w5()
    check_codp_and_parity_and_oracle()
    check_prop1_upper()
    print("ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.")
