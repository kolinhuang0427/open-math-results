"""Independent pure-integer zero-float + raw PySAT verifier for targets/cem-1308.1068-matching-dlhom.

Written directly from PROOF.md and arXiv:1308.1068 BEFORE reading finder's
verify.py. Pure int + pysat Cadical195 + CardEnc (zero float, zero ast.Div).
"""

import ast
from collections import deque
import itertools
import random
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195


def has_mc_clique(k, N, edges_rs):
    for comb in itertools.product(range(1, N + 1), repeat=k):
        if all((comb[r - 1], comb[s - 1]) in edges_rs[(r, s)] for r in range(1, k + 1) for s in range(r + 1, k + 1)):
            return comb
    return None


def build_dlhom_instance(k, N, edges_rs):
    assert k >= 2 and N >= 1
    pairs = [(r, s) for r in range(1, k + 1) for s in range(r + 1, k + 1)]
    K = 4 * len(pairs)
    colors = []
    C_r = {}
    for r in range(1, k + 1):
        lst = []
        for v in range(1, N + 1):
            cid = len(colors)
            colors.append(("v", r, v))
            lst.append(cid)
        C_r[r] = set(lst)
    C_rs = {}
    for (r, s) in pairs:
        lst = []
        for (x, y) in sorted(edges_rs[(r, s)]):
            cid = len(colors)
            colors.append(("e", r, s, x, y))
            lst.append(cid)
        C_rs[(r, s)] = set(lst)
    n_col = len(colors)

    side = []
    I_list = []
    adj = []

    def new_v(s_bit, I_set):
        vid = len(side)
        side.append(s_bit)
        I_list.append(set(I_set))
        adj.append(set())
        return vid

    def add_e(u, v):
        assert u != v and side[u] != side[v]
        adj[u].add(v)
        adj[v].add(u)

    U_A = {}
    for r in range(1, k + 1):
        ua = [new_v(0, C_r[r]) for _ in range(K + 1)]
        ub = [new_v(1, C_r[r]) for _ in range(K + 1)]
        for a in ua:
            for b in ub:
                add_e(a, b)
        U_A[r] = ua

    P_A = {}
    for (r, s) in pairs:
        pa = [new_v(0, C_rs[(r, s)]) for _ in range(K + 1)]
        pb = [new_v(1, C_rs[(r, s)]) for _ in range(K + 1)]
        for a in pa:
            for b in pb:
                add_e(a, b)
        P_A[(r, s)] = pa

    q_w = {}
    qt_w = {}
    for (r, s) in pairs:
        for t in (r, s):
            def proj(x, y, t=t, r=r):
                return x if t == r else y

            # Forward path Q_{r,s}^{(t)}
            Iw = [set(C_r[t])]
            for b in range(1, N + 1):
                s_v = {cid for cid in C_r[t] if colors[cid][2] > b}
                s_e = {cid for cid in C_rs[(r, s)] if proj(colors[cid][3], colors[cid][4]) < b}
                Iw.append(s_v | s_e)
            Iw.append(set(C_rs[(r, s)]))
            ws = [None] + [new_v(0, Iw[b]) for b in range(1, N + 1)]
            zs = [None] + [new_v(1, Iw[b - 1] | Iw[b]) for b in range(1, N + 2)]
            for u in U_A[t]:
                add_e(u, zs[1])
            for b in range(1, N + 1):
                add_e(zs[b], ws[b])
                add_e(ws[b], zs[b + 1])
            for p in P_A[(r, s)]:
                add_e(zs[N + 1], p)
            q_w[(r, s, t)] = (ws, zs)

            # Reverse path Q~_{r,s}^{(t)}
            Itw = [set(C_rs[(r, s)])]
            for b in range(1, N + 1):
                s_e = {cid for cid in C_rs[(r, s)] if proj(colors[cid][3], colors[cid][4]) > b}
                s_v = {cid for cid in C_r[t] if colors[cid][2] < b}
                Itw.append(s_e | s_v)
            Itw.append(set(C_r[t]))
            tws = [None] + [new_v(0, Itw[b]) for b in range(1, N + 1)]
            tzs = [None] + [new_v(1, Itw[b - 1] | Itw[b]) for b in range(1, N + 2)]
            for p in P_A[(r, s)]:
                add_e(p, tzs[1])
            for b in range(1, N + 1):
                add_e(tzs[b], tws[b])
                add_e(tws[b], tzs[b + 1])
            for u in U_A[t]:
                add_e(tzs[N + 1], u)
            qt_w[(r, s, t)] = (tws, tzs)

    nv = len(side)
    assert nv == 2 * (K + 1) * (k + len(pairs)) + 4 * len(pairs) * (2 * N + 1)
    # Check connectedness
    vis = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if w not in vis:
                vis.add(w)
                dq.append(w)
    assert len(vis) == nv
    return nv, side, I_list, adj, n_col, K, colors, q_w, qt_w


def verify_dlhom_solution(nv, side, I_list, adj, K, S):
    assert len(S) <= K
    rem = set(range(nv)) - set(S)
    vis = set()
    for start in rem:
        if start in vis:
            continue
        comp = []
        dq = deque([start])
        vis.add(start)
        while dq:
            u = dq.popleft()
            comp.append(u)
            for w in adj[u]:
                if w in rem and w not in vis:
                    vis.add(w)
                    dq.append(w)
        common = set(I_list[comp[0]])
        for u in comp[1:]:
            common &= I_list[u]
        assert common, f"Component has empty color intersection: size={len(comp)}"


def solve_raw_dlhom_sat(nv, side, I_list, adj, n_col, K):
    """Exact raw SAT encoding of DL-Hom(nK_2): del_v in {0,1}, sum(del_v)<=K, col[v,c] in {0,1}."""
    del_var = [v + 1 for v in range(nv)]
    nxt = nv + 1
    # Only allocate col_var for (v, c) with c in I_list[v]!
    col_var = {}
    for v in range(nv):
        for c in I_list[v]:
            col_var[(v, c)] = nxt
            nxt += 1
    clauses = []
    # Cardinality sum(del_var) <= K
    cnf_card = CardEnc.atmost(lits=del_var, bound=K, top_id=nxt - 1, encoding=EncType.totalizer)
    nxt = max(nxt, cnf_card.nv + 1)
    clauses.extend(cnf_card.clauses)
    # Every surviving vertex gets exactly one allowed color
    for v in range(nv):
        vs = [col_var[(v, c)] for c in I_list[v]]
        clauses.append([del_var[v]] + vs)
        # At most one (pairwise)
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                clauses.append([-vs[i], -vs[j]])
    # Every edge uv must match colors (a_c <-> b_c) when both survive
    for u in range(nv):
        for v in adj[u]:
            if u >= v:
                continue
            for c in I_list[u]:
                if (v, c) in col_var:
                    # If not del_u and not del_v and col(u,c) => col(v,c)
                    clauses.append([del_var[u], del_var[v], -col_var[(u, c)], col_var[(v, c)]])
                else:
                    clauses.append([del_var[u], del_var[v], -col_var[(u, c)]])
            for c in I_list[v]:
                if (u, c) not in col_var:
                    clauses.append([del_var[u], del_var[v], -col_var[(v, c)]])
    with Cadical195(bootstrap_with=clauses) as sv:
        ok = sv.solve()
        if not ok:
            return False, None
        model = set(sv.get_model())
        S = {v for v in range(nv) if del_var[v] in model}
        return True, S


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    rng = random.Random(13081068)
    tests = [
        # (k, N, edges_rs)
        (2, 2, {(1, 2): {(1, 2)}}),
        (2, 2, {(1, 2): {(2, 1)}}),
        (3, 2, {(1, 2): {(1, 1), (2, 2)}, (1, 3): {(1, 2), (2, 1)}, (2, 3): {(1, 1), (2, 2)}}),  # NO triangle!
        (3, 2, {(1, 2): {(1, 2)}, (1, 3): {(1, 1)}, (2, 3): {(2, 1)}}),  # YES (1, 2, 1)
        (3, 3, {(1, 2): {(1, 3), (2, 1)}, (1, 3): {(1, 2), (3, 1)}, (2, 3): {(3, 2), (1, 1)}}),  # YES (1, 3, 2)
        (3, 3, {(1, 2): {(1, 2), (2, 3), (3, 1)}, (1, 3): {(1, 2), (2, 3), (3, 1)}, (2, 3): {(1, 2), (2, 3), (3, 1)}}),  # NO
    ]
    for _ in range(4):
        k, N = 3, 3
        es = {}
        for r in range(1, k + 1):
            for s in range(r + 1, k + 1):
                s_e = {(x, y) for x in range(1, N + 1) for y in range(1, N + 1) if rng.randrange(2) == 0}
                if not s_e:
                    s_e.add((1, 1))
                es[(r, s)] = s_e
        tests.append((k, N, es))

    yes_cnt = no_cnt = 0
    for idx, (k, N, es) in enumerate(tests):
        clq = has_mc_clique(k, N, es)
        nv, side, I_list, adj, n_col, K, colors, q_w, qt_w = build_dlhom_instance(k, N, es)
        if clq is not None:
            S_wit = set()
            for r in range(1, k + 1):
                for s in range(r + 1, k + 1):
                    for t in (r, s):
                        S_wit.add(q_w[(r, s, t)][0][clq[t - 1]])
                        S_wit.add(qt_w[(r, s, t)][0][clq[t - 1]])
            verify_dlhom_solution(nv, side, I_list, adj, K, S_wit)
            yes_cnt += 1
        else:
            no_cnt += 1
        got, S_sat = solve_raw_dlhom_sat(nv, side, I_list, adj, n_col, K)
        assert got == (clq is not None), f"Mismatch test {idx}: got={got}, clq={clq}"
        if got:
            verify_dlhom_solution(nv, side, I_list, adj, K, S_sat)
        print(f"OK test {idx}: k={k} N={N} |V|={nv} n={n_col} K={K} -> {'YES' if got else 'NO'}")
    print(f"ALL CHECKS PASSED ({yes_cnt} YES, {no_cnt} NO, 0 mismatches)")


if __name__ == "__main__":
    main()
