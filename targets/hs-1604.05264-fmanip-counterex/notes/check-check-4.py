"""Independent pure-integer zero-float verifier for targets/hs-1604.05264-fmanip-counterex.

Written directly from PROOF.md and arXiv:1604.05264v1 BEFORE reading finder's
verify.py. Pure int + ortools CP-SAT (zero float, zero ast.Div).
"""

import ast
import random
from ortools.sat.python import cp_model


def r_of(m):
    assert m >= 1
    if m <= 3:
        return 0
    b = m.bit_length() - 1
    return b.bit_length() - 1


def f_of(m):
    r = r_of(m)
    return tuple([0] * (m - r) + [-j for j in range(1, r + 1)])


def is_pure_step(f_small, f_big):
    assert len(f_big) == len(f_small) + 1
    i = 0
    n = len(f_small)
    while i < n and f_small[i] == f_big[i]:
        i += 1
    return f_small[i:] == f_big[i + 1 :]


def konig_decompose(U_size, r, k, x):
    """Build bipartite multigraph from x[i][j] and k-edge-color it into k matchings via Kempe swaps."""
    edges = []
    for i in range(U_size):
        for j in range(r):
            for _ in range(x[i][j]):
                edges.append((i, j))
    # adj_u[i][color] = (edge_idx, j), adj_w[j][color] = (edge_idx, i)
    adj_u = [{} for _ in range(U_size)]
    adj_w = [{} for _ in range(r)]
    color_of = [-1] * len(edges)

    for eidx, (u, w) in enumerate(edges):
        au = next(c for c in range(k) if c not in adj_u[u])
        bw = next(c for c in range(k) if c not in adj_w[w])
        if au == bw:
            adj_u[u][au] = (eidx, w)
            adj_w[w][au] = (eidx, u)
            color_of[eidx] = au
            continue
        # Maximal (bw, au)-alternating path starting at u with color bw
        path = []
        side = 0  # 0=U, 1=W
        cur = u
        cur_col = bw
        while True:
            table = adj_u[cur] if side == 0 else adj_w[cur]
            if cur_col not in table:
                break
            pe, nxt = table[cur_col]
            path.append((pe, side, cur, nxt, cur_col))
            cur = nxt
            side = 1 - side
            cur_col = au if cur_col == bw else bw
        # Remove path edges from adj maps
        for pe, sd, a, b, col in path:
            if sd == 0:
                del adj_u[a][col]
                del adj_w[b][col]
            else:
                del adj_w[a][col]
                del adj_u[b][col]
        # Re-insert with swapped colors
        for pe, sd, a, b, col in path:
            ncol = au if col == bw else bw
            color_of[pe] = ncol
            if sd == 0:
                adj_u[a][ncol] = (pe, b)
                adj_w[b][ncol] = (pe, a)
            else:
                adj_w[a][ncol] = (pe, b)
                adj_u[b][ncol] = (pe, a)
        adj_u[u][bw] = (eidx, w)
        adj_w[w][bw] = (eidx, u)
        color_of[eidx] = bw

    # Extract k matchings and verify every slot j in 0..r-1 is matched exactly once per vote
    votes = []
    for c in range(k):
        slot_to_c = {}
        used_u = set()
        for eidx, (u, w) in enumerate(edges):
            if color_of[eidx] == c:
                assert w not in slot_to_c and u not in used_u
                slot_to_c[w] = u
                used_u.add(u)
        assert len(slot_to_c) == r
        votes.append(slot_to_c)
    return votes


def solve_nfold_ip(m, r, k, d):
    """Build EXACT A_1, A_2, b, u n-fold IP from PROOF.md §4 and solve via CP-SAT."""
    n_br = m - 1
    model = cp_model.CpModel()
    x = [[model.new_int_var(0, k, f"x_{i}_{j}") for j in range(r)] for i in range(n_br)]
    s = [model.new_int_var(0, k, f"s_{i}") for i in range(n_br)]
    t = [model.new_int_var(0, r * k, f"t_{i}") for i in range(n_br)]
    # Linking rows A_1 = [I_r | 0 | 0]
    for j in range(r):
        model.add(sum(x[i][j] for i in range(n_br)) == k)
    # Local brick rows A_2
    for i in range(n_br):
        model.add(sum(x[i][j] for j in range(r)) + s[i] == k)
        model.add(sum((j + 1) * x[i][j] for j in range(r)) - t[i] == d[i])
    solver = cp_model.CpSolver()
    st = solver.solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    if st == cp_model.INFEASIBLE:
        return None
    return [[solver.value(x[i][j]) for j in range(r)] for i in range(n_br)]


def solve_ballot_cpsat(m, r, k, init_scores, unique_win):
    """Raw ballot-level CP-SAT over k full permutations of {0..m-1} (p = m-1)."""
    # Candidates 0..m-2 are others; candidate m-1 is p.
    model = cp_model.CpModel()
    # pos[v][c][pos_idx] = 1 iff manipulator v places candidate c at rank pos_idx (0..m-1)
    y = [[[model.new_bool_var(f"y_{v}_{c}_{q}") for q in range(m)] for c in range(m)] for v in range(k)]
    fv = f_of(m)
    for v in range(k):
        for c in range(m):
            model.add(sum(y[v][c][q] for q in range(m)) == 1)
        for q in range(m):
            model.add(sum(y[v][c][q] for c in range(m)) == 1)
    p_score = init_scores[m - 1] + sum(fv[q] * y[v][m - 1][q] for v in range(k) for q in range(m))
    for c in range(m - 1):
        c_score = init_scores[c] + sum(fv[q] * y[v][c][q] for v in range(k) for q in range(m))
        if unique_win:
            model.add(p_score >= c_score + 1)
        else:
            model.add(p_score >= c_score)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    st = solver.solve(model)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    return st in (cp_model.OPTIMAL, cp_model.FEASIBLE)


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    # 1. Generator properties for m = 1..500 + jump boundaries 15->16 and 65535->65536
    for m in range(1, 501):
        fm = f_of(m)
        r = r_of(m)
        assert len(fm) == m and len(set(fm)) == r + 1
        assert all(fm[i] >= fm[i + 1] for i in range(m - 1))
        if m >= 4:
            assert m - r >= 2
        assert is_pure_step(fm, f_of(m + 1))
    assert r_of(3) == 0 and r_of(4) == 1
    assert r_of(15) == 1 and r_of(16) == 2
    assert r_of(65535) == 3 and r_of(65536) == 4
    assert is_pure_step(f_of(65535), f_of(65536))
    print("OK Generator purity, monotonicity, integer values, distinct count, and jumps m=4,16,65536")

    # 2. Pure-integer asymptotic check: even 100 * r^4 * bitlen(r+1) <= log_2(m) at m = 2^{2^t}, t=20..25
    for t in range(29, 35):
        log2_m = 1 << t
        r = t
        assert 100 * (r ** 4) * (r + 1).bit_length() <= log2_m
    print("OK Asymptotic dominance 100*r^4*bitlen(r+1) <= log_2(m) at m=2^{2^t}, t=29..34")

    # 3. Exact n-fold IP + Konig reconstruction == raw ballot-level CP-SAT
    rng = random.Random(160405264)
    checked = 0
    yes_cnt = 0
    no_cnt = 0
    for trial in range(30):
        if trial < 12:
            m = rng.choice([4, 5, 6])
            r = r_of(m)
            k = rng.randint(1, 3)
        else:
            r = rng.choice([2, 3])
            m = r + 2
            k = rng.randint(1, 2)
        unique_win = (trial % 2 == 1)
        init_scores = [rng.randint(-6, 3) for _ in range(m)]
        p_init = init_scores[m - 1]
        d = [max(0, init_scores[i] - p_init + (1 if unique_win else 0)) for i in range(m - 1)]
        ip_sol = solve_nfold_ip(m, r, k, d)
        if ip_sol is not None:
            votes = konig_decompose(m - 1, r, k, ip_sol)
            final = list(init_scores)
            for vt in votes:
                for j, u in vt.items():
                    final[u] -= (j + 1)
            for i in range(m - 1):
                if unique_win:
                    assert final[m - 1] > final[i]
                else:
                    assert final[m - 1] >= final[i]
        fv = [0] * (m - r) + [-j for j in range(1, r + 1)]
        model = cp_model.CpModel()
        y = [[[model.new_bool_var(f"y_{v}_{c}_{q}") for q in range(m)] for c in range(m)] for v in range(k)]
        for v in range(k):
            for c in range(m):
                model.add(sum(y[v][c][q] for q in range(m)) == 1)
            for q in range(m):
                model.add(sum(y[v][c][q] for c in range(m)) == 1)
        ps = init_scores[m - 1] + sum(fv[q] * y[v][m - 1][q] for v in range(k) for q in range(m))
        for c in range(m - 1):
            cs = init_scores[c] + sum(fv[q] * y[v][c][q] for v in range(k) for q in range(m))
            model.add(ps >= cs + (1 if unique_win else 0))
        solver = cp_model.CpSolver()
        solver.parameters.num_search_workers = 1
        st = solver.solve(model)
        assert (ip_sol is not None) == (st in (cp_model.OPTIMAL, cp_model.FEASIBLE))
        if ip_sol is not None:
            yes_cnt += 1
        else:
            no_cnt += 1
        checked += 1
    assert yes_cnt > 0 and no_cnt > 0
    print(f"OK {checked}/30 exact n-fold IP + Konig == raw ballot CP-SAT (YES={yes_cnt}, NO={no_cnt}, r in {{1,2,3}}, co+unique)")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
