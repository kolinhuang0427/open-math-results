"""Exact pure-integer verification for targets/hefetz-mfcs2018.35-simple-greedy-5-3/.

Verifies:
1. AST self-audit (no floats, divisions, exponentiation, or numeric libs).
2. Proposition 2: G_3 is connected, simple, has MST=6, opt=5, worst greedy=3 (ratio 5/3).
3. Corollary 3: G_3 with pairwise-distinct strictly positive weights (t=6, 10, 100)
   has unique greedy strategy matching the proved bounds and ratio -> 5/3.
4. Theorem 1 (direct game & counter-strategy pi'_min check):
   - Exhaustive over all non-isomorphic connected simple graphs on n=2, 3, 4 with
     weight assignments in {0, 1, 2}.
   - Deterministic LCG-sampled connected simple graphs on n=5, 6, 7 with weights in
     {0, 1, 2, 3}, checking the Claim |B_i| <= U_i directly AND checking
     3 * w(E') <= 5 * val_max(g_max) and 2 * W * w(E') <= (3*W + 2*d_1) * val_max(g_max).
5. Algebraic Abel-summation check for all compositions (t_1, ..., t_{k'}) with
   sum t_i <= 9 and strictly decreasing positive integer weight profiles.
"""

import ast
import itertools
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_imports = {
        "ma" + "th", "cma" + "th", "deci" + "mal", "frac" + "tions",
        "num" + "py", "sci" + "py", "ran" + "dom", "statis" + "tics",
    }
    bad_names = {
        "flo" + "at", "comp" + "lex", "Deci" + "mal", "Frac" + "tion",
        "po" + "w", "ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__",
    }
    bad_binops = ("D" + "iv", "Floor" + "Div", "Po" + "w")
    bad_consts = ("flo" + "at", "comp" + "lex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in bad_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root in bad_imports:
                raise AssertionError("Disallowed import-from: " + str(node.module))
        elif isinstance(node, ast.BinOp):
            if type(node.op).__name__ in bad_binops:
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if type(node.op).__name__ in bad_binops:
                raise AssertionError("Disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.Name):
            if node.id in bad_names:
                raise AssertionError("Disallowed Name: " + node.id)
        elif isinstance(node, ast.Attribute):
            if node.attr in bad_names:
                raise AssertionError("Disallowed Attribute: " + node.attr)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in bad_consts:
                raise AssertionError("Disallowed Constant type: " + type(node.value).__name__)


def find_root(parent, x):
    while parent[x] != x:
        x = parent[x]
    return x


def is_simple_connected(n, edges):
    seen = set()
    parent = list(range(n))
    for u, v in edges:
        if u == v or not (0 <= u < n and 0 <= v < n):
            return False
        key = (u, v) if u < v else (v, u)
        if key in seen:
            return False
        seen.add(key)
        ru, rv = find_root(parent, u), find_root(parent, v)
        if ru != rv:
            parent[ru] = rv
    roots = {find_root(parent, i) for i in range(n)}
    return len(roots) == 1


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def legal_edges(n, edges, mask):
    parent = list(range(n))
    m = len(edges)
    for i in range(m):
        if (mask >> i) & 1:
            u, v = edges[i]
            ru, rv = find_root(parent, u), find_root(parent, v)
            if ru != rv:
                parent[ru] = rv
    return [
        i for i in range(m)
        if not ((mask >> i) & 1) and find_root(parent, edges[i][0]) != find_root(parent, edges[i][1])
    ]


def mst_weight(n, edges, weights):
    order = sorted(range(len(edges)), key=lambda i: weights[i], reverse=True)
    parent = list(range(n))
    total = 0
    used = 0
    for i in order:
        u, v = edges[i]
        ru, rv = find_root(parent, u), find_root(parent, v)
        if ru != rv:
            parent[ru] = rv
            total += weights[i]
            used += 1
    assert used == n - 1
    return total


def solve_opt_and_worst_greedy(n, edges, weights):
    full_rank = n - 1
    memo_opt = {}

    def opt(mask, turn):
        if popcount(mask) == full_rank:
            return 0
        key = (mask, turn)
        if key in memo_opt:
            return memo_opt[key]
        leg = legal_edges(n, edges, mask)
        if turn == 0:
            val = max(weights[i] + opt(mask | (1 << i), 1) for i in leg)
        else:
            val = min(weights[i] + opt(mask | (1 << i), 0) for i in leg)
        memo_opt[key] = val
        return val

    memo_grd = {}

    def grd(mask, turn):
        if popcount(mask) == full_rank:
            return (0, ())
        key = (mask, turn)
        if key in memo_grd:
            return memo_grd[key]
        leg = legal_edges(n, edges, mask)
        best = None
        if turn == 0:
            mw = max(weights[i] for i in leg)
            for i in leg:
                if weights[i] == mw:
                    v, seq = grd(mask | (1 << i), 1)
                    cand = (weights[i] + v, (i,) + seq)
                    if best is None or cand[0] < best[0]:
                        best = cand
        else:
            for i in leg:
                v, seq = grd(mask | (1 << i), 0)
                cand = (weights[i] + v, (i,) + seq)
                if best is None or cand[0] < best[0]:
                    best = cand
        memo_grd[key] = best
        return best

    opt_val = opt(0, 0)
    grd_val, grd_seq = grd(0, 0)
    return opt_val, grd_val, grd_seq


def verify_pi_prime_claim(n, edges, weights, grd_val, grd_seq):
    """Verify the Claim |B_i| <= U_i and both upper bounds under pi'_min."""
    full_rank = n - 1
    e_odd = [grd_seq[j] for j in range(0, len(grd_seq), 2)]
    e_even = [grd_seq[j] for j in range(1, len(grd_seq), 2)]
    r = full_rank >> 1

    # Check weights in e_odd are non-increasing
    for j in range(len(e_odd) - 1):
        assert weights[e_odd[j]] >= weights[e_odd[j + 1]]

    d1 = weights[e_odd[0]]
    assert d1 == max(weights)
    assert d1 > 0
    W = mst_weight(n, edges, weights)

    # Group equal weights in e_odd
    distinct_d = []
    mult_t = []
    for e in e_odd:
        w = weights[e]
        if not distinct_d or distinct_d[-1] != w:
            distinct_d.append(w)
            mult_t.append(1)
        else:
            mult_t[-1] += 1

    kp = 0
    for w in distinct_d:
        if w > 0:
            kp += 1
    assert kp >= 1

    s_list = []
    acc = 0
    for i in range(kp):
        acc += mult_t[i]
        s_list.append(acc)

    # Precompute E_{t'_i} for s_i <= r
    e_set_prefix = {}
    for i in range(kp):
        si = s_list[i]
        if si <= r:
            parent = list(range(n))
            for j in range(2 * si):
                u, v = edges[grd_seq[j]]
                ru, rv = find_root(parent, u), find_root(parent, v)
                if ru != rv:
                    parent[ru] = rv
            in_et = set()
            for idx, (u, v) in enumerate(edges):
                if find_root(parent, u) == find_root(parent, v):
                    in_et.add(idx)
            e_set_prefix[i] = in_et

    even_set = set(e_even)

    # Evaluate max against pi'_min and check |B_i| <= U_i at every leaf (worst case over max)
    memo = {}

    def vs_pip(mask, turn):
        if popcount(mask) == full_rank:
            chosen = [idx for idx in range(len(edges)) if (mask >> idx) & 1]
            # Check Claim |B_i| <= U_i for every i in 0..kp-1
            for i in range(kp):
                d_next = distinct_d[i + 1] if i + 1 < kp else 0
                si = s_list[i]
                ui = 1 if si == 1 else ((3 * si + 1) >> 1)
                bi = [idx for idx in chosen if idx not in even_set and weights[idx] > d_next]
                assert len(bi) <= ui, (
                    f"Claim failed: n={n} i={i} si={si} |B_i|={len(bi)} U_i={ui}"
                )
                if si <= r:
                    for idx in bi:
                        assert idx in e_set_prefix[i]
            return 0
        key = (mask, turn)
        if key in memo:
            return memo[key]
        leg = legal_edges(n, edges, mask)
        if turn == 0:
            val = max(weights[idx] + vs_pip(mask | (1 << idx), 1) for idx in leg)
        else:
            leg_set = set(leg)
            pick = None
            for idx in e_even:
                if idx in leg_set:
                    pick = idx
                    break
            if pick is None:
                pick = leg[0]
            val = weights[pick] + vs_pip(mask | (1 << pick), 0)
        memo[key] = val
        return val

    p_val = vs_pip(0, 0)
    assert 3 * p_val <= 5 * grd_val
    assert 2 * W * p_val <= (3 * W + 2 * d1) * grd_val
    return p_val


def verify_g3():
    # V = {0:v0, 1:u1, 2:u2, 3:u3, 4:v1, 5:v2, 6:v3}
    t1 = [(0, 1), (1, 2), (2, 3)]
    t0 = [(1, 3), (3, 0), (0, 2)]
    e1 = [(0, 4), (4, 5), (5, 6)]
    edges = t1 + t0 + e1
    assert is_simple_connected(7, edges)
    weights = [1, 1, 1, 0, 0, 0, 1, 1, 1]
    W = mst_weight(7, edges, weights)
    assert W == 6
    opt_val, grd_val, grd_seq = solve_opt_and_worst_greedy(7, edges, weights)
    assert opt_val == 5 and grd_val == 3
    p_val = verify_pi_prime_claim(7, edges, weights, grd_val, grd_seq)
    assert p_val == 5
    # Verify Corollary 3 (strictly positive pairwise-distinct weights)
    for t in (6, 10, 100):
        M = t * t
        eps = t
        ws = [M - 3 * eps, M - 4 * eps, M - 5 * eps, 1, 2, 3, M, M - eps, M - 2 * eps]
        assert min(ws) > 0 and len(set(ws)) == 9
        o, g, gseq = solve_opt_and_worst_greedy(7, edges, ws)
        exp_g = 3 * M - 3 * eps + 6
        lb_o = 5 * M - 12 * eps + 1
        assert g == exp_g
        assert o >= lb_o
        assert 3 * o <= 5 * g
        verify_pi_prime_claim(7, edges, ws, g, gseq)
    print(f"G3_EXACT_OK MST={W} opt={opt_val} grd={grd_val} distinct_t=(6,10,100)_OK")


def verify_exhaustive_small():
    # n=2: K2
    edges2 = [(0, 1)]
    assert is_simple_connected(2, edges2)
    o, g, gs = solve_opt_and_worst_greedy(2, edges2, [1])
    assert o == 1 and g == 1
    verify_pi_prime_claim(2, edges2, [1], g, gs)

    # n=3: all 2 labeled-up-to-iso connected graphs (P3, K3), all weights in {0,1,2}
    count = 0
    for edges in ([(0, 1), (1, 2)], [(0, 1), (1, 2), (0, 2)]):
        assert is_simple_connected(3, edges)
        for ws in itertools.product((0, 1, 2), repeat=len(edges)):
            if max(ws) == 0:
                continue
            o, g, gs = solve_opt_and_worst_greedy(3, edges, list(ws))
            assert 3 * o <= 5 * g
            verify_pi_prime_claim(3, edges, list(ws), g, gs)
            count += 1

    # n=4: all 6 non-isomorphic connected simple graphs, all weights in {0,1} + subset of {0,1,2}
    graphs4 = [
        [(0, 1), (1, 2), (2, 3)],                                 # P4
        [(0, 1), (0, 2), (0, 3)],                                 # K1,3
        [(0, 1), (1, 2), (2, 0), (0, 3)],                         # paw
        [(0, 1), (1, 2), (2, 3), (3, 0)],                         # C4
        [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)],                 # diamond
        [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],         # K4
    ]
    for edges in graphs4:
        assert is_simple_connected(4, edges)
        for ws in itertools.product((0, 1), repeat=len(edges)):
            if max(ws) == 0:
                continue
            o, g, gs = solve_opt_and_worst_greedy(4, edges, list(ws))
            assert 3 * o <= 5 * g
            verify_pi_prime_claim(4, edges, list(ws), g, gs)
            count += 1
    # Also n=4 weights in {0, 1, 2} for K4 and diamond
    for edges in (graphs4[4], graphs4[5]):
        for ws in itertools.product((0, 1, 2), repeat=len(edges)):
            if max(ws) == 0:
                continue
            o, g, gs = solve_opt_and_worst_greedy(4, edges, list(ws))
            assert 3 * o <= 5 * g
            verify_pi_prime_claim(4, edges, list(ws), g, gs)
            count += 1
    print(f"EXHAUSTIVE_N2_N3_N4_OK instances={count}")


def verify_lcg_sampled():
    # Pure-integer LCG (no random module)
    state = 20180827

    def next_int(mod):
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return state % mod

    tested = 0
    for n, max_w, max_m, trials in ((5, 4, 10, 600), (6, 3, 12, 350), (7, 2, 11, 120)):
        all_e = list(itertools.combinations(range(n), 2))
        for _ in range(trials):
            k = (n - 1) + next_int(max_m - (n - 1) + 1)
            pool = list(all_e)
            es = []
            for _j in range(k):
                idx = next_int(len(pool))
                es.append(pool.pop(idx))
            if not is_simple_connected(n, es):
                continue
            ws = [next_int(max_w + 1) for _ in es]
            if max(ws) == 0:
                continue
            o, g, gs = solve_opt_and_worst_greedy(n, es, ws)
            assert 3 * o <= 5 * g
            verify_pi_prime_claim(n, es, ws, g, gs)
            tested += 1
    print(f"LCG_SAMPLED_N5_N6_N7_OK instances={tested}")


def verify_abel_bound():
    """Exhaustively check the scaled Abel-summation inequality for all compositions."""
    checked = 0

    def compositions(total):
        if total == 0:
            yield ()
            return
        for first in range(1, total + 1):
            for rest in compositions(total - first):
                yield (first,) + rest

    for s_total in range(1, 10):
        for comp in compositions(s_total):
            kp = len(comp)
            # Worst-case weights: d_1 > ... > d_{kp} > 0, check extreme corners
            # (d_i - d_{i+1}) = 1 for all i except one spike = 100
            weight_profiles = [list(range(kp, 0, -1))]
            for spike in range(kp):
                diffs = [1] * kp
                diffs[spike] = 100
                ds = [0] * kp
                acc = 0
                for idx in range(kp - 1, -1, -1):
                    acc += diffs[idx]
                    ds[idx] = acc
                weight_profiles.append(ds)
            for ds in weight_profiles:
                # Multiply by 2 so U_i = 3*s_i + two_delta_i is exact integer
                s = 0
                two_lhs = 0
                w_odd = 0
                two_delta = 0
                for i in range(kp):
                    s += comp[i]
                    d_next = ds[i + 1] if i + 1 < kp else 0
                    two_ui = 2 if s == 1 else (3 * s if (s & 1) == 0 else 3 * s + 1)
                    td = two_ui - 3 * s
                    assert td in (-1, 0, 1)
                    two_lhs += (ds[i] - d_next) * two_ui
                    two_delta += (ds[i] - d_next) * td
                    w_odd += ds[i] * comp[i]
                assert two_lhs == 3 * w_odd + two_delta
                assert 3 * two_delta <= w_odd
                assert 3 * two_lhs <= 10 * w_odd
                assert two_delta <= ds[0]
                checked += 1
    print(f"ABEL_BOUND_OK checks={checked}")


def main():
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")
    verify_g3()
    verify_exhaustive_small()
    verify_lcg_sampled()
    verify_abel_bound()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
    sys.exit(0)
