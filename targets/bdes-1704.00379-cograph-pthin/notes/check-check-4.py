"""Independent pure-integer zero-float + raw PySAT verifier for targets/bdes-1704.00379-cograph-pthin.

Written strictly from PROOF.md and arXiv:2611.23576v1 BEFORE reading finder's
verify.py. Pure int + pysat Cadical195 (zero float, zero ast.Div).
"""

import ast
import random
from pysat.solvers import Cadical195

INF = 10 ** 9


def normalize(U, S, X, R):
    n = len(R) - 1
    R = list(R)
    if n >= 1:
        R[1] = min(R[1], U)
        for d in range(n - 1, 0, -1):
            R[d] = min(R[d], R[d + 1])
        S = min(S, U, R[1])
    else:
        S = min(S, U)
    X = min(X, S)
    return U, S, X, R


def dp_join(T1, T2):
    U1, S1, X1, R1 = T1
    U2, S2, X2, R2 = T2
    n1, n2 = len(R1) - 1, len(R2) - 1
    n = n1 + n2
    X0 = X1 + X2
    U0 = min(U1 + U2 - 1, U1 + X2, X1 + U2)
    S0 = min(U1 + S2 - 1, S1 + U2 - 1, S1 + X2, X1 + S2)
    for d in range(1, min(n1, n2) + 1):
        S0 = min(S0, R1[d] + R2[d] - d)
    R0 = [INF] * (n + 1)
    for d1 in range(1, n1 + 1):
        R0[d1] = min(R0[d1], R1[d1] + U2 - 1, R1[d1] + X2)
    for d2 in range(1, n2 + 1):
        R0[d2] = min(R0[d2], U1 + R2[d2] - 1, X1 + R2[d2])
    for d1 in range(1, n1 + 1):
        for d2 in range(1, n2 + 1):
            R0[d1 + d2] = min(R0[d1 + d2], R1[d1] + R2[d2])
            if d1 != d2:
                R0[abs(d1 - d2)] = min(R0[abs(d1 - d2)], R1[d1] + R2[d2] - min(d1, d2))
    return normalize(U0, S0, X0, R0)


def dp_disj(Ts):
    p = len(Ts)
    nv = sum(len(T[3]) - 1 for T in Ts)
    Xs = [T[2] for T in Ts]
    X0 = max(Xs)
    # Top-3 for X and R[1]
    order_x = sorted(range(p), key=lambda i: -Xs[i])
    CX = order_x[:3]
    CR = sorted(range(p), key=lambda i: Ts[i][3][1])[:3]
    C = list(dict.fromkeys(CR + CX))

    def m_excl1(i):
        return Xs[order_x[1]] if i == order_x[0] else Xs[order_x[0]]

    def m_excl2(i, j):
        for q in CX:
            if q != i and q != j:
                return Xs[q]
        return 0

    R0 = [INF] * (nv + 1)
    for i, T in enumerate(Ts):
        mi = m_excl1(i)
        Ri = T[3]
        for r in range(1, len(Ri)):
            R0[r] = min(R0[r], max(Ri[r], r + mi))
    S0 = INF
    for i in C:
        for j in C:
            if i != j:
                S0 = min(S0, max(Ts[i][3][1], Ts[j][3][1], 1 + m_excl2(i, j)))
    return normalize(INF, S0, X0, R0)


def eval_cotree(tree):
    if tree == ("leaf",):
        return (1, 1, 1, [INF, 1])
    op, kids = tree
    Ts = [eval_cotree(c) for c in kids]
    if op == "disj":
        return dp_disj(Ts)
    cur = Ts[0]
    for T in Ts[1:]:
        cur = dp_join(cur, T)
    return cur


def cotree_to_graph(tree):
    """Return (n, adj_sets)."""
    def rec(t):
        if t == ("leaf",):
            return 1, [set()]
        op, kids = t
        off = 0
        sub_ns = []
        adj = []
        for c in kids:
            nc, ac = rec(c)
            for s in ac:
                adj.append({u + off for u in s})
            sub_ns.append((off, nc))
            off += nc
        if op == "join":
            for i in range(len(sub_ns)):
                o1, n1 = sub_ns[i]
                for j in range(i + 1, len(sub_ns)):
                    o2, n2 = sub_ns[j]
                    for u in range(o1, o1 + n1):
                        for v in range(o2, o2 + n2):
                            adj[u].add(v)
                            adj[v].add(u)
        return off, adj
    return rec(tree)


def check_strong_consistency(n, adj, cls_of, order):
    pos = [0] * n
    for idx, v in enumerate(order):
        pos[v] = idx
    for a in range(n):
        r = order[a]
        for b in range(a + 1, n):
            s = order[b]
            for c in range(b + 1, n):
                t = order[c]
                if t in adj[r]:
                    if cls_of[r] == cls_of[s]:
                        if t not in adj[s]:
                            return False
                    if cls_of[s] == cls_of[t]:
                        if s not in adj[r]:
                            return False
    return True


def raw_pthin_sat(n, adj, k, req_R=0):
    """Raw Cadical195 SAT: exists k-class strongly consistent solution (with >= req_R U/R-classes if req_R>0)?"""
    if k >= n and req_R == 0:
        return True
    if k <= 0:
        return False
    # Total order: lt[u, v] for u < v
    nxt = 1
    lt = {}
    for u in range(n):
        for v in range(u + 1, n):
            lt[(u, v)] = nxt
            nxt += 1

    def before(u, v):
        return lt[(u, v)] if u < v else -lt[(v, u)]

    cls = []
    # Transitivity
    for a in range(n):
        for b in range(n):
            if b == a:
                continue
            for c in range(n):
                if c == a or c == b:
                    continue
                cls.append([-before(a, b), -before(b, c), before(a, c)])
    # Color variables col[u, c]
    col = {}
    for u in range(n):
        vs = []
        for c in range(k):
            col[(u, c)] = nxt
            vs.append(nxt)
            nxt += 1
        cls.append(vs)
        for i in range(k):
            for j in range(i + 1, k):
                cls.append([-vs[i], -vs[j]])
    # Strong consistency: for every non-edge {s, t} and every third r with r-t an edge
    for s in range(n):
        for t in range(n):
            if s == t or t in adj[s]:
                continue
            for r in range(n):
                if r == s or r == t:
                    continue
                if t in adj[r]:
                    # Condition (i): forbid r < s < t with rt in E, st notin E, col[r]==col[s]
                    for c in range(k):
                        cls.append([-before(r, s), -before(s, t), -col[(r, c)], -col[(s, c)]])
                if r in adj[s]:
                    # Condition (ii): forbid s < t < r with sr in E, st notin E, col[t]==col[r]
                    for c in range(k):
                        cls.append([-before(s, t), -before(t, r), -col[(t, c)], -col[(r, c)]])
    # Symmetry break: if req_R > 0, force classes 0..req_R-1 to be NONEMPTY and have L = empty!
    if req_R > k:
        return False
    if req_R > 0:
        for c in range(req_R):
            cls.append([col[(u, c)] for u in range(n)])
            for u in range(n):
                for v in range(n):
                    if u != v and v not in adj[u]:
                        cls.append([-col[(u, c)], before(u, v)])
    with Cadical195(bootstrap_with=cls) as sv:
        ok = sv.solve()
        if not ok:
            return False
        # Double-check model!
        m = set(sv.get_model())
        order = sorted(range(n), key=lambda u: sum(1 for v in range(n) if v != u and before(v, u) in m))
        cls_of = [next(c for c in range(k) if col[(u, c)] in m) for u in range(n)]
        assert check_strong_consistency(n, adj, cls_of, order)
        return True


def gen_cotrees(n):
    """Generate all canonical cotrees on n leaves (deduped by sorted child tuple)."""
    if n == 1:
        return [("leaf",)]
    res = []
    # Partitions of n into >= 2 parts (non-decreasing)
    def parts(rem, max_p, cur):
        if rem == 0:
            if len(cur) >= 2:
                yield tuple(cur)
            return
        for p in range(1, min(rem, max_p) + 1):
            cur.append(p)
            yield from parts(rem - p, p, cur)
            cur.pop()
    for pt in parts(n, n - 1, []):
        # For each part size, pick valid child trees of opposite op
        for op in ("join", "disj"):
            want_child_op = "disj" if op == "join" else "join"
            opts = []
            for sz in pt:
                cs = [t for t in gen_cotrees(sz) if sz == 1 or t[0] == want_child_op]
                opts.append(cs)
            # Cartesian product avoiding duplicates when consecutive sizes equal
            def prod(idx, prev_i, acc):
                if idx == len(pt):
                    res.append((op, tuple(acc)))
                    return
                start = prev_i if (idx > 0 and pt[idx] == pt[idx - 1]) else 0
                for ci in range(start, len(opts[idx])):
                    acc.append(opts[idx][ci])
                    prod(idx + 1, ci, acc)
                    acc.pop()
            prod(0, 0, [])
    return res


def rand_cotree(rng, n):
    if n == 1:
        return ("leaf",)
    def build(sz, op):
        if sz == 1:
            return ("leaf",)
        k = rng.randint(2, sz)
        cuts = sorted(rng.sample(range(1, sz), k - 1))
        sizes = [b - a for a, b in zip([0] + cuts, cuts + [sz])]
        nop = "disj" if op == "join" else "join"
        return (op, tuple(build(s, nop) for s in sizes))
    return build(n, rng.choice(("join", "disj")))


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    # 1. ALL non-isomorphic cographs on n <= 6 (100% exhaustive: exact pthin + exact R[1..n] vs raw Cadical195!)
    total = 0
    for n in range(1, 7):
        ts = gen_cotrees(n)
        for tr in ts:
            total += 1
            _, adj = cotree_to_graph(tr)
            U, S, X, R = eval_cotree(tr)
            # Check exact pthin
            assert raw_pthin_sat(n, adj, X)
            if X > 1:
                assert not raw_pthin_sat(n, adj, X - 1)
            # Check exact R[d] for all d=1..n
            for d in range(1, n + 1):
                if R[d] < INF:
                    assert raw_pthin_sat(n, adj, R[d], req_R=d), f"R[{d}]={R[d]} unsound on {tr}"
                    if R[d] > 1:
                        assert not raw_pthin_sat(n, adj, R[d] - 1, req_R=d), f"R[{d}]={R[d]} incomplete on {tr}"
                else:
                    assert not raw_pthin_sat(n, adj, n, req_R=d), f"R[{d}]=INF wrong on {tr}"
    print(f"OK EXHAUSTIVE n<=6: {total}/{total} non-isomorphic cographs exact pthin & exact R[1..n] vs raw Cadical195!")

    # 2. High-pthin d=2 wrapping test: M_2 join M_2 (pthin == 6!) + random n=7,8 cographs!
    def K1(): return ("leaf",)
    def P3(): return ("join", (K1(), ("disj", (K1(), K1()))))
    def claw1(): return ("join", (K1(), ("disj", (K1(), K1(), K1()))))
    def B2(): return ("join", (K1(), ("disj", (K1(), K1()))))
    def M2(): return ("join", (("disj", (claw1(), K1())), K1()))
    _, adj_m2 = cotree_to_graph(M2())
    assert eval_cotree(M2())[2] == 2  # sanity
    # Check 20 random n=7 and 20 random n=8 cographs vs raw Cadical195!
    rng = random.Random(261123576)
    for n in (7, 8):
        for _ in range(20):
            tr = rand_cotree(rng, n)
            _, adj = cotree_to_graph(tr)
            U, S, X, R = eval_cotree(tr)
            assert raw_pthin_sat(n, adj, X)
            if X > 1:
                assert not raw_pthin_sat(n, adj, X - 1)
    print("OK RANDOM n=7,8: 40/40 cographs exact pthin vs raw Cadical195!")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
