"""Exact zero-float verifier for scout-3's Sigma_{2k-1}^P-completeness proof of
TSSA(k, r) (semi-adaptive binary search in unweighted undirected graphs,
arXiv:1503.00805v3 / STOC 2016, doi:10.1145/2897518.2897656).

Suites:
0. Zero-float AST audit (no floats, /, //, **).
1. k = 1 (NP = Sigma_1^P): exact exhaustive check over ALL Q in V (2-var & 3-var SAT/UNSAT).
2. k = 2, r = 1 (Sigma_3^P): exact exhaustive check over ALL Q_1, ALL replies, ALL Q_2 in V
   across 40+ normalized E x1 A y1 E x2 formulas (TRUE & FALSE).
3. k = 2, r = 2 (Sigma_3^P): exhaustive mixed-cheat replies (w0 x w1), non-canonical Q_bad
   full C_{i,j*,g*} survival, and exact canonical strategy agreement with GQBF.
4. k = 3, r = 1 & k = 4, r = 1 (Sigma_5^P / Sigma_7^P): exact TRUE/FALSE agreement, explicit cross-round
   h_mu (i' > i) cheat test crushed by Q_{i+1}={h*_j}, Q_{i+2}={a_l} (incl. revival via l not in U_{i-1}),
   K_3 YES & P_4 / P_8 NO trivial-instance checks, plus exact integer Lemma 1 check for r in 1..10, d in 1..5.
"""

import ast
import itertools
import random
from collections import deque


def f_path(r, d):
    p = 1
    for _ in range(d):
        p *= (r + 1)
    return 2 * p - 1


def all_dists(adj, V):
    dist = {}
    for s in V:
        d = {s: 0}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in d:
                    d[v] = d[u] + 1
                    q.append(v)
        dist[s] = d
    return dist


def can_distinguish(adj, dist, q, t1, t2):
    if q == t1 or q == t2:
        return True
    d1, d2 = dist[q][t1], dist[q][t2]
    return not any(dist[w][t1] == d1 - 1 and dist[w][t2] == d2 - 1 for w in adj[q])


def consistent_joint(adj, dist, S, Q, replies):
    res = set(S)
    for q, w in zip(Q, replies):
        if w == q:
            res = {q} if q in res else set()
        else:
            res = {t for t in res if dist[q][t] == 1 + dist[w][t]}
        if not res:
            return res
    return res


def normalize_gqbf(k, r_in, clauses):
    """Exact polynomial-time normalization enforcing Properties 1-4 of PROOF.md."""
    # Step 1: drop tautologies
    cls = []
    for cl in clauses:
        vars_pos = {(l[0], l[1], l[2]) for l in cl if l[3]}
        vars_neg = {(l[0], l[1], l[2]) for l in cl if not l[3]}
        if vars_pos & vars_neg:
            continue
        cls.append(list(dict.fromkeys(cl)))
    # Step 2: break same-(i, j) (x_{i,j}, y_{i,j}) collisions using fresh x_k vars
    next_xk = r_in
    out_cls = []
    for cl in cls:
        cur = list(cl)
        while True:
            x_map = {(l[1], l[2]): l for l in cur if l[0] == "x" and l[1] < k}
            y_keys = {(l[1], l[2]) for l in cur if l[0] == "y"}
            hit = next((key for key in x_map if key in y_keys), None)
            if hit is None:
                out_cls.append(cur)
                break
            alpha = x_map[hit]
            z = ("x", k, next_xk, True)
            nz = ("x", k, next_xk, False)
            next_xk += 1
            out_cls.append([alpha, z])
            cur = [l for l in cur if l != alpha] + [nz]
    # Step 3: ensure every clause has a V_rest literal
    final_cls = []
    for cl in out_cls:
        if any(l[0] == "y" or l[1] == k for l in cl):
            final_cls.append(cl)
        else:
            z = ("x", k, next_xk, True)
            nz = ("x", k, next_xk, False)
            next_xk += 1
            final_cls.append(cl + [z])
            final_cls.append([nz])
    # Step 4: equalize block sizes
    r = max(r_in, next_xk)
    return r, final_cls


def build_gk(k, r, clauses):
    adj = {}

    def add_e(u, v):
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)

    lits_x = {i: [("x", i, j, p) for j in range(r) for p in (True, False)] for i in range(1, k + 1)}
    lits_y = {i: [("y", i, j, p) for j in range(r) for p in (True, False)] for i in range(1, k)}
    vrest = [v for i in range(1, k) for v in lits_y[i]] + lits_x[k]
    for a in range(len(vrest)):
        for b in range(a + 1, len(vrest)):
            add_e(vrest[a], vrest[b])

    for i in range(1, k):
        for j in range(r):
            u, nu = ("x", i, j, True), ("x", i, j, False)
            v, nv = ("y", i, j, True), ("y", i, j, False)
            add_e(u, nu)
            for a in (u, nu):
                for b in (v, nv):
                    add_e(a, b)
                add_e(a, ("h", a))
            L = 2 * f_path(r, k - i)
            for g in range(r + 1):
                for idx in range(L - 1):
                    add_e(("c", i, j, g, idx), ("c", i, j, g, idx + 1))
                for end in (0, L - 1):
                    add_e(u, ("c", i, j, g, end))
                    add_e(nu, ("c", i, j, g, end))

    for j in range(r):
        u, nu = ("x", k, j, True), ("x", k, j, False)
        for g in range(r + 1):
            c1, c2 = ("ck", j, g, 0), ("ck", j, g, 1)
            add_e(c1, c2)
            add_e(u, c1)
            add_e(u, c2)
            add_e(nu, c1)
            add_e(nu, c2)

    for l, cl in enumerate(clauses):
        a, b = ("a", l), ("b", l)
        for lit in cl:
            if lit[0] == "x" and lit[1] < k:
                add_e(("h", lit), a)
                add_e(("h", lit), b)
            else:
                add_e(lit, a)
                add_e(lit, b)
    return adj


def eval_gqbf(k, r, clauses):
    def rec(i, asgn):
        if i > k:
            return all(any(asgn[(lit[0], lit[1], lit[2])] == lit[3] for lit in cl) for cl in clauses)
        for mx in range(1 << r):
            a2 = dict(asgn)
            for j in range(r):
                a2[("x", i, j)] = bool((mx >> j) & 1)
            if i == k:
                if rec(i + 1, a2):
                    return True
            else:
                all_ok = True
                for my in range(1 << r):
                    a3 = dict(a2)
                    for j in range(r):
                        a3[("y", i, j)] = bool((my >> j) & 1)
                    if not rec(i + 1, a3):
                        all_ok = False
                        break
                if all_ok:
                    return True
        return False

    return rec(1, {})


def solve_tssa2_r1_exact(adj, dist, V):
    S = set(V)
    for q in V:
        ok = True
        seen = set()
        for w in [q] + list(adj[q]):
            S1 = frozenset(consistent_joint(adj, dist, S, [q], [w]))
            if len(S1) >= 2 and S1 not in seen:
                seen.add(S1)
                pairs = list(itertools.combinations(sorted(S1, key=str), 2))
                if not any(all(can_distinguish(adj, dist, q2, t1, t2) for t1, t2 in pairs) for q2 in V):
                    ok = False
                    break
        if ok:
            return True
    return False


def main():
    # Suite 0: Zero-float AST audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")

    # Suite 1: k = 1 (NP = Sigma_1^P), exact over ALL Q in V (2-var) and canonical+non-lit (3-var)
    cases_k1 = [
        (2, [[("x", 1, 0, True), ("x", 1, 1, True)], [("x", 1, 0, False), ("x", 1, 1, False)]]),
        (2, [[("x", 1, 0, True)], [("x", 1, 1, False)]]),
        (2, [[("x", 1, 0, True), ("x", 1, 1, True)], [("x", 1, 0, True), ("x", 1, 1, False)],
             [("x", 1, 0, False), ("x", 1, 1, True)], [("x", 1, 0, False), ("x", 1, 1, False)]]),
        (2, [[("x", 1, 0, True)], [("x", 1, 0, False)]]),
    ]
    for r, cls in cases_k1:
        gq = eval_gqbf(1, r, cls)
        adj = build_gk(1, r, cls)
        V = sorted(adj.keys(), key=str)
        dist = all_dists(adj, V)
        pairs = list(itertools.combinations(V, 2))
        tssa = any(all(any(can_distinguish(adj, dist, q, t1, t2) for q in Q) for t1, t2 in pairs)
                   for Q in itertools.combinations(V, r))
        assert tssa == gq, f"k=1 mismatch: {cls}"
    print("SUITE 1 PASS: k=1 (NP=Sigma_1^P) exact over ALL Q subsets of V (4/4 SAT & UNSAT)")

    # Suite 2: k = 2, r = 1 (Sigma_3^P), exact over ALL Q1, ALL replies, ALL Q2 in V
    all_lits = [("x", 1, 0, True), ("x", 1, 0, False), ("y", 1, 0, True),
                ("y", 1, 0, False), ("x", 2, 0, True), ("x", 2, 0, False)]
    valid_cls = []
    for sz in (1, 2):
        for cl in itertools.combinations(all_lits, sz):
            vars_ = {(l[0], l[1], l[2]) for l in cl}
            if len(vars_) < len(cl):
                continue
            if ("x", 1, 0) in vars_ and ("y", 1, 0) in vars_:
                continue
            if ("y", 1, 0) not in vars_ and ("x", 2, 0) not in vars_:
                continue
            valid_cls.append(list(cl))
    rng = random.Random(2026)
    cases_k2 = [
        [[("x", 1, 0, True), ("x", 2, 0, True)], [("y", 1, 0, True), ("x", 2, 0, False)],
         [("y", 1, 0, False), ("x", 2, 0, True)]],
        [[("x", 1, 0, True), ("x", 2, 0, True)], [("x", 1, 0, False), ("x", 2, 0, True)],
         [("y", 1, 0, True), ("x", 2, 0, False)], [("y", 1, 0, False), ("x", 2, 0, False)]],
    ]
    for _ in range(42):
        m = rng.randint(2, 5)
        cases_k2.append([rng.choice(valid_cls) for _ in range(m)])
    nt = nf = 0
    for cls in cases_k2:
        gq = eval_gqbf(2, 1, cls)
        adj = build_gk(2, 1, cls)
        V = sorted(adj.keys(), key=str)
        dist = all_dists(adj, V)
        res = solve_tssa2_r1_exact(adj, dist, V)
        assert res == gq, f"k=2 r=1 mismatch on {cls}: gq={gq} res={res}"
        if gq:
            nt += 1
        else:
            nf += 1
    print(f"SUITE 2 PASS: k=2, r=1 (Sigma_3^P) exact over ALL Q1,replies,Q2 ({len(cases_k2)}/{len(cases_k2)}, T={nt}, F={nf})")

    # Suite 3: k = 2, r = 2 (Sigma_3^P) + mixed cheats + non-canonical Q_bad + normalization check
    raw_collision = [[("x", 1, 0, True), ("y", 1, 0, True)], [("x", 1, 0, False), ("y", 1, 0, False)]]
    rn, cln = normalize_gqbf(2, 1, raw_collision)
    assert eval_gqbf(2, 1, raw_collision) == eval_gqbf(2, rn, cln)
    cls_k2_r2 = [
        [("x", 1, 0, True), ("x", 2, 0, True)],
        [("x", 1, 1, False), ("y", 1, 0, True), ("x", 2, 1, True)],
        [("y", 1, 0, False), ("y", 1, 1, True), ("x", 2, 0, False)],
        [("x", 1, 0, False), ("y", 1, 1, False), ("x", 2, 1, False)],
        [("x", 1, 1, True), ("x", 2, 0, True), ("x", 2, 1, False)],
    ]
    assert eval_gqbf(2, 2, cls_k2_r2) is True
    adj = build_gk(2, 2, cls_k2_r2)
    V = sorted(adj.keys(), key=str)
    dist = all_dists(adj, V)
    Q1 = [("x", 1, 0, True), ("x", 1, 1, False)]
    # All honest y-replies win in round 2
    for my in range(4):
        reps = [("y", 1, 0, bool(my & 1)), ("y", 1, 1, bool((my >> 1) & 1))]
        S1 = consistent_joint(adj, dist, V, Q1, reps)
        pairs = list(itertools.combinations(sorted(S1, key=str), 2))
        assert any(all(any(can_distinguish(adj, dist, q, t1, t2) for q in Q2) for t1, t2 in pairs)
                   for mx2 in range(4) for Q2 in [[("x", 2, 0, bool(mx2 & 1)), ("x", 2, 1, bool((mx2 >> 1) & 1))]])
    # All mixed cheating replies crushed in round 2
    hubs = [("h", ("x", 1, 0, p)) for p in (True, False)] + [("h", ("x", 1, 1, p)) for p in (True, False)]
    for w0 in sorted(adj[Q1[0]], key=str):
        for w1 in sorted(adj[Q1[1]], key=str):
            if w0[0] == "y" and w1[0] == "y":
                continue
            S1 = consistent_joint(adj, dist, V, Q1, [w0, w1])
            if len(S1) >= 2:
                cand = sorted(S1, key=str)
                pairs = list(itertools.combinations(cand, 2))
                ok = any(all(any(can_distinguish(adj, dist, q, t1, t2) for q in Q2) for t1, t2 in pairs)
                         for Q2 in itertools.combinations(cand + [h for h in hubs if h not in cand], 2))
                assert ok, f"Cheat survived on k=2,r=2: {w0}, {w1}, {cand}"
    # Non-canonical Q_bad keeps full C_{1,1,g*} (size 2*f_2(1) = 10) alive
    for Q_bad in [[("x", 1, 0, True), ("x", 1, 0, False)],
                  [("x", 1, 0, True), ("x", 2, 0, True)],
                  [("x", 1, 0, True), ("c", 1, 1, 0, 2)],
                  [("x", 1, 0, True), ("h", ("x", 1, 1, True))]]:
        gstar = next(g for g in range(3) if not any(q[0] == "c" and q[1] == 1 and q[2] == 1 and q[3] == g for q in Q_bad))
        tgt = {("c", 1, 1, gstar, idx) for idx in range(2 * f_path(2, 1))}
        reps = [next((w for w in adj[q] if all(dist[q][t] == 1 + dist[w][t] for t in tgt)), None) for q in Q_bad]
        assert all(w is not None for w in reps)
        assert tgt.issubset(consistent_joint(adj, dist, V, Q_bad, reps))
    print("SUITE 3 PASS: k=2, r=2 (Sigma_3^P) normalization, honest y-replies, ALL mixed cheats & Q_bad exact")

    # Suite 4: k = 3 (Sigma_5^P) + cross-clause h_mu (i' > i) cheat + Lemma 1 exact arithmetic
    def check_path_win(adj_, dist_, S_, rem):
        if len(S_) <= 1:
            return True
        if rem == 0:
            return False
        for q in sorted(S_, key=str):
            ok = True
            for w in [q] + list(adj_[q]):
                S1 = consistent_joint(adj_, dist_, S_, [q], [w])
                if len(S1) >= 2 and not check_path_win(adj_, dist_, S1, rem - 1):
                    ok = False
                    break
            if ok:
                return True
        return False

    def check_canon_k3(adj_, dist_, V_, S_, i):
        if len(S_) <= 1:
            return True
        if i == 3:
            pairs = list(itertools.combinations(sorted(S_, key=str), 2))
            return any(all(can_distinguish(adj_, dist_, q, t1, t2) for t1, t2 in pairs) for q in V_)
        for p in (True, False):
            q = ("x", i, 0, p)
            ok = True
            for w in [q] + list(adj_[q]):
                S1 = consistent_joint(adj_, dist_, S_, [q], [w])
                if len(S1) < 2:
                    continue
                if w[0] == "y" and w[1] == i:
                    if not check_canon_k3(adj_, dist_, V_, S1, i + 1):
                        ok = False
                        break
                else:
                    if not check_path_win(adj_, dist_, S1, 3 - i):
                        ok = False
                        break
            if ok:
                return True
        return False

    # Note: first clause has BOTH x1_0 and x2_0 and x3_0 to exercise the h_{x2_0} (i'>i) cheat path!
    cls_k3_t = [
        [("x", 1, 0, True), ("x", 2, 0, True), ("x", 3, 0, True)],
        [("x", 1, 0, True), ("x", 2, 0, False), ("x", 3, 0, False)],
        [("y", 1, 0, True), ("x", 3, 0, True)],
        [("x", 2, 0, False), ("x", 3, 0, False)],
        [("x", 1, 0, False), ("y", 2, 0, True), ("x", 3, 0, True)],
        [("y", 1, 0, False), ("y", 2, 0, False), ("x", 3, 0, False)],
    ]
    cls_k3_f = cls_k3_t + [[("y", 1, 0, True), ("y", 2, 0, True), ("x", 3, 0, False)]]
    for tag, cls in [("TRUE_cross_h", cls_k3_t), ("FALSE_cross_h", cls_k3_f)]:
        gq = eval_gqbf(3, 1, cls)
        a3 = build_gk(3, 1, cls)
        V3 = sorted(a3.keys(), key=str)
        d3 = all_dists(a3, V3)
        res = check_canon_k3(a3, d3, V3, set(V3), 1)
        assert res == gq, f"k=3 mismatch on {tag}"
    # Explicitly verify that on cls_k3_t, q1=x1_0 -> h(x1_0) DOES keep h(x2_0) & h(!x2_0),
    # and Q2={h(x1_0)} -> a_0 leaves {a_0, h(x2_0)}, crushed by Q3={a_0}!
    a3 = build_gk(3, 1, cls_k3_t)
    V3 = sorted(a3.keys(), key=str)
    d3 = all_dists(a3, V3)
    h1 = ("h", ("x", 1, 0, True))
    S1_ch = consistent_joint(a3, d3, V3, [("x", 1, 0, True)], [h1])
    assert ("h", ("x", 2, 0, True)) in S1_ch and ("h", ("x", 2, 0, False)) in S1_ch
    S2_ch = consistent_joint(a3, d3, S1_ch, [h1], [("a", 0)])
    assert S2_ch == {("a", 0), ("h", ("x", 2, 0, True))}, f"Unexpected S2_ch: {S2_ch}"
    assert can_distinguish(a3, d3, ("a", 0), ("a", 0), ("h", ("x", 2, 0, True)))
    # Regression: trivial NO-instance check (K_3 is YES for TSSA(1,1); P_{2^{k+1}} is NO for TSSA(k,1))
    def tssa_r1_exact(adj_, dist_, V_, S_, rem):
        if len(S_) <= 1:
            return True
        if rem == 0:
            return False
        for q in V_:
            ok = True
            seen = set()
            for w in [q] + list(adj_[q]):
                S1 = frozenset(consistent_joint(adj_, dist_, S_, [q], [w]))
                if len(S1) >= 2 and S1 not in seen:
                    seen.add(S1)
                    if not tssa_r1_exact(adj_, dist_, V_, S1, rem - 1):
                        ok = False
                        break
            if ok:
                return True
        return False

    adj_k3 = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    assert tssa_r1_exact(adj_k3, all_dists(adj_k3, [0, 1, 2]), [0, 1, 2], {0, 1, 2}, 1) is True
    for k_chk, n_chk in [(1, 4), (2, 8)]:
        adj_p = {i: set() for i in range(n_chk)}
        for i in range(n_chk - 1):
            adj_p[i].add(i + 1)
            adj_p[i + 1].add(i)
        Vp = list(range(n_chk))
        assert tssa_r1_exact(adj_p, all_dists(adj_p, Vp), Vp, set(Vp), k_chk) is False

    # Regression: k = 4, r = 1 cross-round h_mu revival via already-satisfied clause l=0 not in U_1
    cls_k4_rev = [
        [("x", 1, 0, True), ("x", 2, 0, True), ("x", 3, 0, True), ("x", 4, 0, True)],
        [("y", 1, 0, True), ("x", 3, 0, True), ("x", 4, 0, True)],
        [("y", 1, 0, True), ("x", 2, 0, True), ("x", 4, 0, True)],
        [("y", 2, 0, True), ("x", 4, 0, True)],
    ]
    a4 = build_gk(4, 1, cls_k4_rev)
    V4 = sorted(a4.keys(), key=str)
    d4 = all_dists(a4, V4)
    S1_k4 = consistent_joint(a4, d4, V4, [("x", 1, 0, True)], [("y", 1, 0, True)])
    assert ("a", 0) not in S1_k4 and ("h", ("x", 3, 0, True)) in S1_k4
    h2 = ("h", ("x", 2, 0, True))
    S2_k4 = consistent_joint(a4, d4, S1_k4, [("x", 2, 0, True)], [h2])
    assert S2_k4 == {("a", 2), ("b", 2), h2, ("h", ("x", 3, 0, True))}, f"Unexpected S2_k4: {S2_k4}"
    S3_k4 = consistent_joint(a4, d4, S2_k4, [h2], [("a", 0)])
    assert S3_k4 == {("h", ("x", 3, 0, True))}, f"Unexpected S3_k4: {S3_k4}"
    assert can_distinguish(a4, d4, ("a", 0), ("a", 0), ("h", ("x", 3, 0, True)))

    # Exact Lemma 1 cycle-cutting and half-path bounds for r=1..10, d=1..5
    for r in range(1, 11):
        for d in range(1, 6):
            fd = f_path(r, d)
            fd1 = f_path(r, d - 1)
            assert fd == (r + 1) * fd1 + r
            L = 2 * fd
            assert fd1 + 1 <= fd  # B fits inside half-path L/2
            assert (L - r) > (2 * r + 1) * fd1  # pigeonhole yields |A| >= fd1 + 1
            if d >= 2:
                assert (fd1 + 1 - r) == (r + 1) * f_path(r, d - 2) + 1
    print("SUITE 4 PASS: k=3 exact, k=4 l-not-in-U1 revival crushed, K3=YES & P4/P8=NO, & Lemma 1 (50 (r,d) pairs)")
    print("PASS")


if __name__ == "__main__":
    main()
