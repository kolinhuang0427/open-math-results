"""Independent pure-integer zero-float + raw CP-SAT + tw=2 verifier for targets/fiala-1507.00640-ca-tw2.

Written directly from PROOF.md BEFORE reading finder's verify.py.
Pure int + ortools CP-SAT (zero float, zero ast.Div).
"""

import ast
from collections import deque
from ortools.sat.python import cp_model


def build_sp_ca(a_list):
    n = len(a_list)
    total = sum(a_list)
    assert n >= 1 and all(a >= 1 for a in a_list) and total % 2 == 0
    S = total // 2
    K = 4 * S + 4
    D = [K * (3 ** (k - 1)) for k in range(1, n + 1)]
    B = list(D)
    q = list(D)
    cA = [D[k] + a_list[k] for k in range(n)]
    cB = list(D)
    Dmax = K * (3 ** n - 1) + 2 * S
    GAP = 10 * Dmax + 100
    Y0 = GAP + 2 * Dmax + 100
    X0 = Y0 + GAP
    M = X0 + GAP + 2 * Dmax + 100
    L = 2 * M
    T = (3 * K * (3 ** n - 1)) // 2 + S
    P = Q = GAP - T

    nv = 0
    edges = {}
    adj = []

    def new_v():
        nonlocal nv
        v = nv
        nv += 1
        adj.append(set())
        return v

    def add_e(u, v, w):
        assert u != v and w >= 1
        key = (u, v) if u < v else (v, u)
        assert key not in edges, f"parallel edge {key}"
        edges[key] = w
        adj[u].add(v)
        adj[v].add(u)

    def add_pin(v, lo, hi):
        assert 1 <= lo <= hi <= M - 1
        a, b = new_v(), new_v()
        add_e(a, b, L)
        add_e(v, a, lo)
        add_e(v, b, L - hi)
        return a, b

    def add_sh(u, v):
        w = new_v()
        add_e(u, w, M + 1)
        add_e(w, v, M + 1)
        return w

    def build_stair(c_vec):
        xs = [new_v() for _ in range(n + 1)]
        ys = [new_v() for _ in range(n + 1)]
        pins = []
        shs = []
        left_z = []
        right_z = []
        coups = []

        pins.append((add_pin(xs[0], X0, X0), False))
        pins.append((add_pin(ys[0], Y0, Y0), False))
        shs.append(add_sh(xs[0], ys[0]))

        dxmin = 0
        dxmax = 0
        for idx in range(n):
            k = idx + 1
            Bk, qk, ck = B[idx], q[idx], c_vec[idx]
            pk = ck
            Xmin_prev = X0 - dxmax
            Xmax_prev = X0 - dxmin
            Ymin_prev = Y0 + dxmin
            Ymax_prev = Y0 + dxmax
            # G_left(x_k, x_{k-1})
            add_e(xs[k], xs[k - 1], Bk)
            zl = new_v()
            add_e(xs[k], zl, pk)
            add_e(zl, xs[k - 1], qk)
            shs.append(add_sh(zl, xs[k - 1]))
            c1x = Xmin_prev - Bk - pk
            c2x = Xmin_prev + qk - 1
            pins.append((add_pin(zl, c1x, c2x), False))
            left_z.append((zl, c1x, qk))
            shs.append(add_sh(xs[k], xs[k - 1]))
            # G_right(y_{k-1}, y_k)
            add_e(ys[k - 1], ys[k], Bk)
            zr = new_v()
            add_e(ys[k - 1], zr, qk)
            add_e(zr, ys[k], pk)
            shs.append(add_sh(ys[k - 1], zr))
            c1y = Ymax_prev - qk + 1
            c2y = Ymax_prev + Bk + pk
            pins.append((add_pin(zr, c1y, c2y), False))
            right_z.append((zr, c2y, qk))
            shs.append(add_sh(ys[k - 1], ys[k]))
            # Update cumulative
            dxmin += Bk
            dxmax += Bk + ck
            pins.append((add_pin(xs[k], X0 - dxmax, X0 - dxmin), False))
            pins.append((add_pin(ys[k], Y0 + dxmin, Y0 + dxmax), False))
            # 2-Bit Coupler
            Xlow = (Xmin_prev - Bk - ck, Xmax_prev - Bk - ck)
            Xhigh = (Xmin_prev - Bk, Xmax_prev - Bk)
            Ylow = (Ymin_prev + Bk, Ymax_prev + Bk)
            Yhigh = (Ymin_prev + Bk + ck, Ymax_prev + Bk + ck)
            two_delta = (Xhigh[0] + Xhigh[1]) - (Ylow[0] + Ylow[1])
            assert two_delta % 2 == 0
            delta = two_delta // 2
            alpha = delta // 2
            beta = delta - alpha
            wuv = min((Xlow[0] + alpha) - (Ylow[1] + beta), (Xhigh[0] - alpha) - (Yhigh[1] - beta))
            assert wuv > (dxmax - dxmin - ck)
            u, v = new_v(), new_v()
            add_e(xs[k], u, alpha)
            add_e(u, v, wuv)
            add_e(v, ys[k], beta)
            shs.append(add_sh(xs[k], u))
            shs.append(add_sh(u, v))
            shs.append(add_sh(v, ys[k]))
            pins.append((add_pin(u, Xhigh[0] - alpha, Xlow[1] + alpha), False))
            pins.append((add_pin(v, Yhigh[0] - beta, Ylow[1] + beta), False))
            coups.append((u, v, alpha, beta))
        return xs, ys, pins, shs, left_z, right_z, coups

    gA = build_stair(cA)
    gB = build_stair(cB)
    xsA, ysA = gA[0], gA[1]
    xsB, ysB = gB[0], gB[1]
    add_e(xsA[n], ysB[n], P)
    shAB = add_sh(xsA[n], ysB[n])
    add_e(xsB[n], ysA[n], Q)
    shBA = add_sh(xsB[n], ysA[n])

    assert nv == 50 * n + 16
    assert len(edges) == 82 * n + 22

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

    # Verify treewidth <= 2 via greedy degree-<=2 elimination (every tw<=2 graph collapses completely!)
    rem_adj = [set(s) for s in adj]
    alive = set(range(nv))
    while alive:
        picked = next((u for u in alive if len(rem_adj[u]) <= 2), None)
        assert picked is not None, f"treewidth > 2! Remaining {len(alive)} vertices"
        nbrs = list(rem_adj[picked])
        alive.remove(picked)
        for u in nbrs:
            rem_adj[u].remove(picked)
        if len(nbrs) == 2:
            a, b = nbrs
            rem_adj[a].add(b)
            rem_adj[b].add(a)

    # Return witness builder too
    def make_witness(I_set):
        ell = {}
        for g, c_vec in ((gA, cA), (gB, cB)):
            xs, ys, pins, shs, left_z, right_z, coups = g
            ell[xs[0]] = X0
            ell[ys[0]] = Y0
            for idx in range(n):
                k = idx + 1
                Bk, ck = B[idx], c_vec[idx]
                if k in I_set:
                    ell[xs[k]] = ell[xs[k - 1]] - (Bk + ck)
                    ell[ys[k]] = ell[ys[k - 1]] + Bk
                    zl, c1x, qk = left_z[idx]
                    ell[zl] = ell[xs[k - 1]] - qk
                    zr, c2y, qk = right_z[idx]
                    ell[zr] = c2y
                    u, v, alpha, beta = coups[idx]
                    ell[u] = ell[xs[k]] + alpha
                    ell[v] = ell[ys[k]] + beta
                else:
                    ell[xs[k]] = ell[xs[k - 1]] - Bk
                    ell[ys[k]] = ell[ys[k - 1]] + (Bk + ck)
                    zl, c1x, qk = left_z[idx]
                    ell[zl] = c1x
                    zr, c2y, qk = right_z[idx]
                    ell[zr] = ell[ys[k - 1]] + qk
                    u, v, alpha, beta = coups[idx]
                    ell[u] = ell[xs[k]] - alpha
                    ell[v] = ell[ys[k]] - beta
            for (pa, pb), _ in pins:
                ell[pa] = 0
                ell[pb] = L
            for sw in shs:
                ell[sw] = L
        ell[shAB] = L
        ell[shBA] = L
        assert len(ell) == nv
        for v, val in ell.items():
            assert 0 <= val <= L
        for (u, v), w in edges.items():
            assert abs(ell[u] - ell[v]) >= w, f"witness fail ({u},{v}): |{ell[u]}-{ell[v]}| < {w}"
        return ell

    return nv, edges, L, make_witness


def solve_raw_ca_cpsat(nv, edges, L):
    model = cp_model.CpModel()
    x = [model.new_int_var(0, L, f"l_{i}") for i in range(nv)]
    for idx, ((u, v), w) in enumerate(edges.items()):
        b = model.new_bool_var(f"dir_{idx}")
        model.add(x[u] - x[v] >= w).only_enforce_if(b)
        model.add(x[v] - x[u] >= w).only_enforce_if(b.Not())
    sv = cp_model.CpSolver()
    sv.parameters.num_search_workers = 1
    st = sv.solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    return st in (cp_model.OPTIMAL, cp_model.FEASIBLE)


def solve_partition(a_list):
    n = len(a_list)
    S = sum(a_list) // 2
    for mk in range(1 << n):
        if sum(a_list[i] for i in range(n) if (mk >> i) & 1) == S:
            return {i + 1 for i in range(n) if (mk >> i) & 1}
    return None


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    tests = [
        [2],
        [1, 1],
        [2, 4],
        [1, 2, 3],
        [1, 2, 5],
        [3, 3, 6],
        [100, 201, 303, 404],
        [100, 201, 303, 406],
        [1, 2, 4, 8, 15],
        [1, 2, 4, 8, 13],
        [2, 3, 5, 7, 11],
        [10, 11, 12, 13, 14, 60],
    ]
    yes_cnt = no_cnt = 0
    for a_list in tests:
        I_set = solve_partition(a_list)
        nv, edges, L, mk_wit = build_sp_ca(a_list)
        if I_set is not None:
            mk_wit(I_set)
            yes_cnt += 1
        else:
            no_cnt += 1
        got = solve_raw_ca_cpsat(nv, edges, L)
        assert got == (I_set is not None), f"Mismatch on {a_list}: got={got}, part={I_set}"
        print(f"OK {str(a_list):28s} n={len(a_list)} |V|={nv} tw<=2 L={L} -> {'YES' if got else 'NO'}")
    print(f"ALL CHECKS PASSED ({yes_cnt} YES, {no_cnt} NO, 0 mismatches)")


if __name__ == "__main__":
    main()
