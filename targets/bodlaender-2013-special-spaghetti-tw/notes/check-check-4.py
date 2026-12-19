"""Independent pure-integer zero-float + raw special-TD PySAT verifier for targets/bodlaender-2013-special-spaghetti-tw.

Written strictly from PROOF.md BEFORE reading finder's verify.py.
Pure int + pysat Cadical195 (zero float, zero ast.Div).
"""

import ast
from collections import deque
import itertools
import random
from pysat.solvers import Cadical195


def verify_special_td(n, edges, root, parent, bags, want_width):
    """Verify all axioms (T1), (T2), (T3), (S), nonempty bags, tree structure, exact width."""
    nodes = list(bags.keys())
    assert root in bags and parent[root] is None
    # Verify rooted tree
    children = {x: [] for x in nodes}
    for x in nodes:
        if x != root:
            p = parent[x]
            assert p in bags
            children[p].append(x)
    # BFS from root to confirm tree (all reachable, no cycles)
    seen = {root}
    dq = deque([root])
    while dq:
        u = dq.popleft()
        for c in children[u]:
            assert c not in seen
            seen.add(c)
            dq.append(c)
    assert len(seen) == len(nodes)
    # Nonempty + width
    for x, B in bags.items():
        assert len(B) >= 1
        assert len(B) - 1 <= want_width
    # (T1)
    assert set().union(*bags.values()) == set(range(n))
    # (T2)
    for u, v in edges:
        assert any(u in B and v in B for B in bags.values()), f"edge {(u,v)} uncovered"
    # (T3) & (S): P(T, v) induces a single directed path toward root
    for v in range(n):
        pv = {x for x, B in bags.items() if v in B}
        assert pv
        # Find top nodes (parent not in pv)
        tops = [x for x in pv if x == root or parent[x] not in pv]
        assert len(tops) == 1, f"vertex {v} disconnected in T: tops={tops}"
        # Every node in pv has AT MOST ONE child in pv!
        for x in pv:
            ch_in = [c for c in children[x] if c in pv]
            assert len(ch_in) <= 1, f"vertex {v} branches at {x}: {ch_in}"


def solve_spctw_dp(n, edges):
    """Exact O(2^n (n+m)) DP + reconstruction from PROOF.md §§2–5."""
    adj = [0] * n
    adj_list = [[] for _ in range(n)]
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
        adj_list[u].append(v)
        adj_list[v].append(u)
    if n == 0:
        return 0, None, None, None

    # Connected components
    comp_seen = 0
    comps = []
    for s in range(n):
        if (comp_seen >> s) & 1:
            continue
        cm = []
        dq = deque([s])
        comp_seen |= 1 << s
        while dq:
            u = dq.popleft()
            cm.append(u)
            for v in adj_list[u]:
                if not ((comp_seen >> v) & 1):
                    comp_seen |= 1 << v
                    dq.append(v)
        comps.append(cm)

    def solve_conn(verts):
        k = len(verts)
        idx = {v: i for i, v in enumerate(verts)}
        ladj = [0] * k
        for i, v in enumerate(verts):
            mk = 0
            for u in adj_list[v]:
                mk |= 1 << idx[u]
            ladj[i] = mk

        def nbr_mask(U):
            nb = 0
            tmp = U
            while tmp:
                lb = tmp & -tmp
                u = lb.bit_length() - 1
                nb |= ladj[u]
                tmp ^= lb
            return nb & ~U

        def conflict_groups(U, N):
            rem = U
            groups = []
            while rem:
                lb = rem & -rem
                seed = lb.bit_length() - 1
                # BFS on H_U: edges inside U, and between U and N (NOT inside N!)
                visU = 1 << seed
                visN = 0
                q = deque([(0, seed)])
                while q:
                    side, x = q.popleft()
                    if side == 0:
                        # go to U
                        nxtU = ladj[x] & U & ~visU
                        while nxtU:
                            b = nxtU & -nxtU
                            nxtU ^= b
                            visU |= b
                            q.append((0, b.bit_length() - 1))
                        # go to N
                        nxtN = ladj[x] & N & ~visN
                        while nxtN:
                            b = nxtN & -nxtN
                            nxtN ^= b
                            visN |= b
                            q.append((1, b.bit_length() - 1))
                    else:
                        # from N go only to U
                        nxtU = ladj[x] & U & ~visU
                        while nxtU:
                            b = nxtU & -nxtU
                            nxtU ^= b
                            visU |= b
                            q.append((0, b.bit_length() - 1))
                groups.append(visU)
                rem &= ~visU
            return groups

        f = [0] * (1 << k)
        choice = [-1] * (1 << k)  # -1 = split, >=0 = add vertex
        for U in range(1, 1 << k):
            N = nbr_mask(U)
            grps = conflict_groups(U, N)
            if len(grps) >= 2:
                val = N.bit_count()
                for g in grps:
                    if f[g] > val:
                        val = f[g]
                f[U] = val
                choice[U] = -1
            else:
                best_sub = k + 1
                best_v = -1
                tmp = U
                while tmp:
                    lb = tmp & -tmp
                    v = lb.bit_length() - 1
                    tmp ^= lb
                    fv = f[U ^ lb]
                    if fv < best_sub:
                        best_sub = fv
                        best_v = v
                ns = N.bit_count() + 1
                f[U] = ns if ns > best_sub else best_sub
                choice[U] = best_v

        # Reconstruct
        nid = [0]
        parent = {}
        bags = {}
        def build(U, par):
            x = nid[0]; nid[0] += 1
            parent[x] = par
            N = nbr_mask(U)
            if choice[U] == -1:
                grps = conflict_groups(U, N)
                bags[x] = {verts[i] for i in range(k) if (N >> i) & 1}
                for g in grps:
                    build(g, x)
            else:
                v = choice[U]
                bag = N | (1 << v)
                bags[x] = {verts[i] for i in range(k) if (bag >> i) & 1}
                Up = U ^ (1 << v)
                if Up:
                    build(Up, x)
            return x
        rt = build((1 << k) - 1, None)
        assert len(bags) <= 2 * k - 1
        return f[(1 << k) - 1] - 1, rt, parent, bags

    max_w = 0
    glob_root = None
    glob_par = {}
    glob_bags = {}
    off = 0
    for cm in comps:
        wc, rt, par, bgs = solve_conn(cm)
        max_w = max(max_w, wc)
        remap = {x: x + off for x in bgs}
        for x, b in bgs.items():
            glob_bags[remap[x]] = b
            glob_par[remap[x]] = None if par[x] is None else remap[par[x]]
        if glob_root is None:
            glob_root = remap[rt]
        else:
            glob_par[remap[rt]] = glob_root
        off += len(bgs)
    verify_special_td(n, edges, glob_root, glob_par, glob_bags, max_w)
    return max_w, glob_root, glob_par, glob_bags


def raw_special_td_sat(n, edges, q):
    """Exact raw SAT: exists a rooted special tree decomposition of bag-cap q (i.e. width q-1)?
    Without loss of generality, use a rooted tree on n nodes 0..n-1 with parent[i] < i (Wait: NO!
    any special TD can be normalized by contracting redundant bags so <= n bags! To be 100% safe
    against any non-obvious bag count, use M = 2*n - 1 nodes, rooted at 0, parent[i] < i!).
    """
    M = 2 * n - 1
    if q >= n:
        return True
    if q <= 0:
        return n == 0
    nxt = 1
    # parent[x, p] for x in 1..M-1, p in 0..x-1
    par = {}
    cls = []
    for x in range(1, M):
        vs = []
        for p in range(x):
            par[(x, p)] = nxt; vs.append(nxt); nxt += 1
        cls.append(vs)
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                cls.append([-vs[i], -vs[j]])
    # in_bag[x, v]
    bag = {}
    for x in range(M):
        for v in range(n):
            bag[(x, v)] = nxt; nxt += 1
    # (T1)
    for v in range(n):
        cls.append([bag[(x, v)] for x in range(M)])
    # (T2)
    ev = {}
    for u, v in edges:
        vs = []
        for x in range(M):
            e_x = nxt; nxt += 1
            vs.append(e_x)
            cls.append([-e_x, bag[(x, u)]])
            cls.append([-e_x, bag[(x, v)]])
        cls.append(vs)
    # (T3) + (S): for each v, is_top[x, v] <=> bag[x, v] and (x==0 or not bag[par(x), v])
    # Exactly ONE top per v! And at every node p, AT MOST ONE child x has bag[x, v]!
    top = {}
    for x in range(M):
        for v in range(n):
            t = nxt; nxt += 1
            top[(x, v)] = t
            cls.append([-t, bag[(x, v)]])
            if x == 0:
                cls.append([-bag[(0, v)], t])
            else:
                for p in range(x):
                    # if par(x, p) and bag(x, v) and not bag(p, v) => top(x, v)
                    cls.append([-par[(x, p)], -bag[(x, v)], bag[(p, v)], t])
                    # if par(x, p) and top(x, v) => not bag(p, v)
                    cls.append([-par[(x, p)], -t, -bag[(p, v)]])
    for v in range(n):
        ts = [top[(x, v)] for x in range(M)]
        cls.append(ts)
        for i in range(M):
            for j in range(i + 1, M):
                cls.append([-ts[i], -ts[j]])
    # (S): for every p, v, and distinct x1, x2 > p: forbid par(x1,p) & par(x2,p) & bag(p,v) & bag(x1,v) & bag(x2,v)
    for p in range(M):
        for x1 in range(p + 1, M):
            for x2 in range(x1 + 1, M):
                for v in range(n):
                    cls.append([-par[(x1, p)], -par[(x2, p)], -bag[(p, v)], -bag[(x1, v)], -bag[(x2, v)]])
    # Bag size <= q via sequential counter
    for x in range(M):
        lits = [bag[(x, v)] for v in range(n)]
        # At most q out of n: for small n (<=7), use totalizer from pysat!
        from pysat.card import CardEnc, EncType
        ce = CardEnc.atmost(lits=lits, bound=q, top_id=nxt - 1, encoding=EncType.seqcounter)
        nxt = max(nxt, ce.nv + 1)
        cls.extend(ce.clauses)
    with Cadical195(bootstrap_with=cls) as sv:
        ok = sv.solve()
        if not ok:
            return False
        m = set(sv.get_model())
        parent = {0: None}
        for x in range(1, M):
            parent[x] = next(p for p in range(x) if par[(x, p)] in m)
        bags = {x: {v for v in range(n) if bag[(x, v)] in m} for x in range(M)}
        # Drop empty bags cleanly
        # Ensure nonempty before calling verify_special_td: contract empty nodes into parent (or re-root)
        active = {x for x in range(M) if bags[x]}
        # Re-check (T1)-(T3) & (S) directly on full M (allowing empty bags)
        for u, v in edges:
            assert any(u in b and v in b for b in bags.values())
        for v in range(n):
            pv = {x for x in range(M) if v in bags[x]}
            assert len([x for x in pv if x == 0 or parent[x] not in pv]) == 1
            for x in pv:
                assert sum(1 for c in range(x + 1, M) if parent[c] == x and c in pv) <= 1
        return True


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    # 1. Named classic graphs (incl. 3-sun where spctw=3 > tw=2!)
    named = [
        ("K1", 1, [], 0),
        ("K2", 2, [(0, 1)], 1),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2),
        ("K33", 6, [(i, j) for i in range(3) for j in range(3, 6)], 3),
        ("3-sun", 6, [(0,1),(1,2),(2,0),(0,3),(1,3),(1,4),(2,4),(0,5),(2,5)], 3),
        ("Octa", 6, [(i, j) for i in range(6) for j in range(i+1, 6) if (i,j) not in ((0,5),(1,4),(2,3))], 4),
        ("disconn_3sun_K2", 8, [(0,1),(1,2),(2,0),(0,3),(1,3),(1,4),(2,4),(0,5),(2,5),(6,7)], 3),
    ]
    for nm, n, es, want in named:
        got, *_ = solve_spctw_dp(n, es)
        assert got == want, (nm, got, want)
        if n <= 6:
            assert raw_special_td_sat(n, es, got + 1), (nm, "unsound")
            if got > 0:
                assert not raw_special_td_sat(n, es, got), (nm, "incomplete")
    print(f"OK Named suite ({len(named)}/{len(named)}, incl. 3-sun spctw=3 > tw=2 & raw SAT)!")

    # 2. Exhaustive ALL 64 labeled n=4 graphs vs raw special-TD SAT!
    pairs4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    for mk in range(1 << len(pairs4)):
        es = [pairs4[i] for i in range(len(pairs4)) if (mk >> i) & 1]
        got, *_ = solve_spctw_dp(4, es)
        assert raw_special_td_sat(4, es, got + 1)
        if got > 0:
            assert not raw_special_td_sat(4, es, got)
    print("OK EXHAUSTIVE n=4: 64/64 labeled graphs match raw special-TD SAT (M=7)!")

    # 3. 30 random n=5 and 20 random n=6 graphs vs raw special-TD SAT!
    rng = random.Random(133312013)
    for n, cnt in ((5, 30), (6, 20)):
        ps = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for _ in range(cnt):
            es = [e for e in ps if rng.randrange(2) == 0]
            got, *_ = solve_spctw_dp(n, es)
            assert raw_special_td_sat(n, es, got + 1)
            if got > 0:
                assert not raw_special_td_sat(n, es, got)
    print("OK RANDOM n=5,6: 50/50 graphs match raw special-TD SAT (M=2n-1)!")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
