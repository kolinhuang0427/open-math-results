#!/usr/bin/env python3
"""Independent zero-float verifier for targets/chukhin-2611.06231-ov-const-depth."""

import itertools
from collections import deque


def floor_log2(x):
    assert isinstance(x, int) and x >= 1
    return x.bit_length() - 1


def ceil_log2(x):
    assert isinstance(x, int) and x >= 1
    return (x - 1).bit_length()


def floor_logk(x, k):
    """Return floor(log_k(x)) for integers x >= 1, k >= 2."""
    assert x >= 1 and k >= 2
    p = 1
    e = 0
    while p * k <= x:
        p *= k
        e += 1
    return e


def eval_ov(lists, d):
    """Direct brute-force evaluation of k-OV_{n, d} from preliminaries.tex L9-13."""
    k = len(lists)
    for choice in itertools.product(*lists):
        ortho = True
        for q in range(d):
            prod_q = 1
            for vec in choice:
                prod_q &= vec[q]
            if prod_q == 1:
                ortho = False
                break
        if ortho:
            return 1
    return 0


def eval_H(a, b, t, x_bits):
    """Evaluate H_{a, b, t}(x) directly from PROOF.md L28."""
    # x_bits indexed as (u, j, r) with 0 <= u < a, 0 <= j < b, 0 <= r < t
    for u in range(a):
        row_ok = False
        for j in range(b):
            entry_ok = True
            for r in range(t):
                if x_bits[(u, j, r)] == 0:
                    entry_ok = False
                    break
            if entry_ok:
                row_ok = True
                break
        if not row_ok:
            return 0
    return 1


def verify_lemma1_minterms():
    """Verify Lemma 1: CNF with <= w distinct positive literals/clause has <= w^s size-s minterms."""
    def eval_cnf(clauses, assign_mask, n_vars):
        for pos_set, neg_set in clauses:
            sat = False
            for v in pos_set:
                if (assign_mask >> v) & 1:
                    sat = True
                    break
            if not sat:
                for v in neg_set:
                    if not ((assign_mask >> v) & 1):
                        sat = True
                        break
            if not sat:
                return 0
        return 1

    def count_size_s_minterms(clauses, n_vars, s):
        truth = [eval_cnf(clauses, m, n_vars) for m in range(1 << n_vars)]
        cnt = 0
        for m in range(1 << n_vars):
            if m.bit_count() == s and truth[m] == 1:
                is_min = True
                for b in range(n_vars):
                    if (m >> b) & 1:
                        if truth[m ^ (1 << b)] == 1:
                            is_min = False
                            break
                if is_min:
                    cnt += 1
        return cnt

    # Extremal CNF: s clauses, each a disjoint OR of w positive literals -> exact w^s minterms of size s
    for w, s in [(2, 2), (2, 3), (3, 2)]:
        n_vars = w * s
        clauses = [(set(range(i * w, (i + 1) * w)), set()) for i in range(s)]
        cnt = count_size_s_minterms(clauses, n_vars, s)
        assert cnt == w ** s, f"Extremal CNF w={w}, s={s}: got {cnt} != {w**s}"

    # General CNFs with mixed positive/negative literals, tautologies, and repeated vars
    test_cnfs = [
        (5, 2, [({0, 1}, {2}), ({2, 3}, {0}), ({1, 4}, {3}), ({0, 4}, set())]),
        (6, 2, [({0, 1}, {0}), ({2, 3}, {1, 4}), ({4, 5}, {2}), ({0, 3}, {5})]),
        (6, 3, [({0, 1, 2}, {3}), ({1, 3, 4}, {0}), ({2, 4, 5}, {1}), ({0, 5}, {2, 4})]),
    ]
    for n_vars, w, clauses in test_cnfs:
        # Check max distinct positive literals <= w (ignoring tautologies, though bound holds either way)
        assert all(len(pos) <= w for pos, _ in clauses)
        for s in range(1, n_vars + 1):
            cnt = count_size_s_minterms(clauses, n_vars, s)
            assert cnt <= w ** s, f"Lemma 1 violated: cnt={cnt} > {w**s}"
    print("LEMMA1_MINTERMS: OK")


def verify_lemma2_restriction():
    """Verify Lemma 2 random-restriction identity, heavy-clause probability, and H_{a,b,1} minterms."""
    for a, b, t in [(2, 2, 2), (2, 3, 2), (3, 2, 2)]:
        ab = a * b
        total_tau = t ** ab
        # Check across sampled or all tau that H_{a,b,t}|_tau == H_{a,b,1}
        for tau_id in range(total_tau):
            tmp = tau_id
            r_star = {}
            for u in range(a):
                for j in range(b):
                    r_star[(u, j)] = tmp % t
                    tmp //= t
            for y_mask in range(1 << ab):
                y_bits = {}
                x_bits = {}
                idx = 0
                for u in range(a):
                    for j in range(b):
                        yv = (y_mask >> idx) & 1
                        y_bits[(u, j, 0)] = yv
                        for r in range(t):
                            x_bits[(u, j, r)] = yv if r == r_star[(u, j)] else 1
                        idx += 1
                assert eval_H(a, b, t, x_bits) == eval_H(a, b, 1, y_bits)

        # Check H_{a, b, 1} has exactly b^a minterms of size a
        n_y = ab
        h1_truth = []
        for y_mask in range(1 << n_y):
            yb = {}
            idx = 0
            for u in range(a):
                for j in range(b):
                    yb[(u, j, 0)] = (y_mask >> idx) & 1
                    idx += 1
            h1_truth.append(eval_H(a, b, 1, yb))
        minterm_count = 0
        for y_mask in range(1 << n_y):
            if h1_truth[y_mask] == 1:
                is_min = True
                for bit in range(n_y):
                    if (y_mask >> bit) & 1:
                        if h1_truth[y_mask ^ (1 << bit)] == 1:
                            is_min = False
                            break
                if is_min:
                    assert y_mask.bit_count() == a
                    minterm_count += 1
        assert minterm_count == b ** a

        # Verify heavy clause failure count under all t^(ab) restrictions <= t^(ab - (w+1))
        coords = [(u, j, r) for u in range(a) for j in range(b) for r in range(t)]
        for w in range(1, b + 1):
            p = w + 1
            if p <= len(coords):
                # Test colliding & non-colliding positive-variable subsets of size p
                sample_clauses = []
                # Non-colliding in first p distinct entries
                distinct_entries = [(u, j, 0) for u in range(a) for j in range(b)][:p]
                if len(distinct_entries) == p:
                    sample_clauses.append(distinct_entries)
                # Colliding in entry (0, 0)
                colliding = [(0, 0, 0), (0, 0, 1)] + distinct_entries[1:p - 1]
                if len(set(colliding)) == p:
                    sample_clauses.append(colliding)
                for pos_vars in sample_clauses:
                    fail_cnt = 0
                    for tau_id in range(total_tau):
                        tmp = tau_id
                        r_star = {}
                        for u in range(a):
                            for j in range(b):
                                r_star[(u, j)] = tmp % t
                                tmp //= t
                        fixed_to_1 = any(r != r_star[(u, j)] for (u, j, r) in pos_vars)
                        if not fixed_to_1:
                            fail_cnt += 1
                    # fail_cnt / t^(ab) <= t^(-(w+1))  <=>  fail_cnt * t^(w+1) <= t^(ab)
                    assert fail_cnt * (t ** (w + 1)) <= total_tau

    print("LEMMA2_RESTRICTION: OK")


def verify_lemma3_sigma3_proj():
    """Verify Lemma 3: H_{k, n, t} <=_proj k-OV_{n, d} for all d >= k*t."""
    cases = [
        (2, 2, 1, 2),
        (2, 2, 2, 4),
        (2, 2, 2, 6),  # padded d > k*t
        (2, 3, 1, 3),  # padded d > k*t
        (2, 3, 2, 4),
        (3, 2, 1, 3),
        (3, 2, 2, 6),
        (3, 2, 2, 8),  # padded d > k*t
        (4, 2, 1, 5),
    ]
    for k, n, t, d in cases:
        assert d >= k * t
        n_vars = k * n * t
        assert n_vars <= 12
        for mask in range(1 << n_vars):
            x_bits = {}
            idx = 0
            for i in range(k):
                for j in range(n):
                    for r in range(t):
                        x_bits[(i, j, r)] = (mask >> idx) & 1
                        idx += 1
            lists = []
            for i in range(k):
                li = []
                for j in range(n):
                    vec = []
                    for p in range(k):
                        for r in range(t):
                            vec.append(1 - x_bits[(i, j, r)] if p == i else 1)
                    for _ in range(k * t, d):
                        vec.append(0)
                    assert len(vec) == d
                    li.append(tuple(vec))
                lists.append(li)
            assert eval_H(k, n, t, x_bits) == eval_ov(lists, d), f"Lemma 3 mismatch at {(k, n, t, d)}"
    print(f"LEMMA3_PROJ: OK ({len(cases)} tuples exhaustive)")


def verify_lemma4_pi3_proj():
    """Verify Lemma 4: ~H_{a, k, t} <=_proj k-OV_{n, d} for d >= k*(1 + ceil(log a)), n >= a*t."""
    cases = [
        (1, 2, 1, 2, 2),   # a=1 (m=0), n=1 < 2? wait n >= a*t = 1
        (1, 2, 2, 2, 2),   # a=1, t=2, n=2
        (2, 2, 1, 2, 4),   # a=2 (m=1), t=1, n=2, d=4
        (2, 2, 2, 4, 4),   # a=2, t=2, n=4, d=4
        (2, 2, 2, 6, 7),   # padded n > a*t and padded d > d0
        (3, 2, 1, 3, 6),   # non-power-of-2 a=3 (m=2), n=3, d=6
        (3, 2, 2, 7, 7),   # a=3, t=2, n=7 > 6, d=7 > 6
        (4, 2, 1, 5, 8),   # a=4 (m=2), n=5 > 4, d=8 > 6
        (2, 3, 1, 2, 6),   # k=3, a=2, t=1, n=2, d=6
        (3, 3, 1, 4, 10),  # k=3, a=3, t=1, n=4 > 3, d=10 > 9
        (2, 4, 1, 2, 8),   # k=4, a=2, t=1, n=2, d=8
    ]
    for a, k, t, n, d in cases:
        m = ceil_log2(a)
        d0 = k * (1 + m)
        assert k >= 2 and a >= 1 and t >= 1 and n >= a * t and d >= d0
        n_vars = a * k * t
        assert n_vars <= 12

        def build_vec(i, u, r):
            vec = []
            # Agreement block: (p, q) in [0..k-1] x [0..m-1]
            for p in range(k):
                p_plus = (p + 1) % k
                for q in range(m):
                    bit_u = (u >> q) & 1
                    if i == p:
                        vec.append(("CONST", bit_u))
                    elif i == p_plus:
                        vec.append(("CONST", 1 - bit_u))
                    else:
                        vec.append(("CONST", 1))
            # Zero-check block: p in [0..k-1]
            for p in range(k):
                if i == p:
                    vec.append(("VAR", (u, i, r)))
                else:
                    vec.append(("CONST", 1))
            # Padding
            for _ in range(d0, d):
                vec.append(("CONST", 0))
            assert len(vec) == d
            return vec

        # Prebuild projection templates
        templates = []
        for i in range(k):
            li_tmpl = []
            for u in range(a):
                for r in range(t):
                    li_tmpl.append(build_vec(i, u, r))
            while len(li_tmpl) < n:
                li_tmpl.append(build_vec(i, 0, 0))
            assert len(li_tmpl) == n
            templates.append(li_tmpl)

        for mask in range(1 << n_vars):
            x_bits = {}
            idx = 0
            for u in range(a):
                for i in range(k):
                    for r in range(t):
                        x_bits[(u, i, r)] = (mask >> idx) & 1
                        idx += 1
            lists = []
            for i in range(k):
                li = []
                for vec_tmpl in templates[i]:
                    li.append(tuple(val if kind == "CONST" else x_bits[val] for kind, val in vec_tmpl))
                lists.append(li)
            expected = 1 - eval_H(a, k, t, x_bits)
            got = eval_ov(lists, d)
            assert got == expected, f"Lemma 4 mismatch at {(a, k, t, n, d)}: got={got}, exp={expected}"
    print(f"LEMMA4_PROJ: OK ({len(cases)} tuples exhaustive)")


def verify_theorem1_inequalities():
    """Exact integer verification of Bernoulli & parameter bounds in Theorem 1."""
    # Bernoulli: (k/(k-1))^k > 2 <=> k^k > 2 * (k-1)^k for k >= 2
    for k in range(2, 101):
        assert k ** k > 2 * ((k - 1) ** k)

    # Concrete finite-n parameter checks for Theorem 1 Parts 1-3
    for k in (2, 3, 4, 5, 10):
        for exp in range(7, 25):
            n = 1 << exp  # log2(n) = exp
            a = k * (k * exp)  # since log2(n)=exp is integer, ceil(k log n) = k*exp
            d0 = k * (1 + ceil_log2(a))
            if n < 2 * a:
                continue
            t = n // a
            assert t >= 2 and a * t <= n and t < n
            assert d0 > 2 * k
            # Check (k/(k-1))^a > n^k > t^k via cross-multiplication
            assert (k ** a) > (n ** k) * ((k - 1) ** a)
            assert n ** k > t ** k
            # Part 1 (t = 2, w = k*exp <= n)
            w = k * exp
            assert 1 <= w <= n
            # (n / w)^k >= floor(n / a)^k <=> n^k >= (w * floor(n/a))^k
            assert n >= w * t

    # Check growing-d Part 1 (d >= ceil(c * log n)) parameters
    for k in (2, 3, 4):
        for exp in (10, 20, 40):
            n = 1 << exp
            for d in (2 * k, k * 3, 4 * exp):
                t = min(n, d // k)
                if t >= 2:
                    # w = floor(k * log2(n) / log2(t))
                    # Verify t^(w+1) > n^k via floor_log2 or exact power when t is small
                    log_t_floor = floor_log2(t)
                    # Conservative integer check with t_pow = 2^log_t_floor <= t
                    w = (k * exp) // log_t_floor
                    # Actually exact w satisfies t^w <= n^k < t^(w+1)
                    w_exact = floor_logk(n ** k, t)
                    assert t ** w_exact <= n ** k < t ** (w_exact + 1)
                    assert w_exact <= n
                    assert t ** (w_exact + 1) > (n // w_exact) ** k
    print("THEOREM1_INEQUALITIES: OK")


def build_and_verify_circuits_thm2(k, n, d, check_truth_table=True):
    """Independently build C_{Pi3} and C_4 DAGs from PROOF.md L178-200 and verify depth, gate count, and truth table."""
    # Input literals indexed by ("LIT", i, j, l, negated=True/False) or ("CONST", 0/1)
    # Gate representation: dict gate_id -> (op, list_of_child_ids)
    def build_bottom_layer():
        gates = {}
        b_node = {}  # (i, j, mask_S) -> node_id
        for i in range(k):
            for j in range(n):
                for s_mask in range(1 << d):
                    bits = [l for l in range(d) if (s_mask >> l) & 1]
                    if len(bits) == 0:
                        b_node[(i, j, s_mask)] = ("CONST", 1)
                    elif len(bits) == 1:
                        b_node[(i, j, s_mask)] = ("NLIT", i, j, bits[0])
                    else:
                        gid = ("B", i, j, s_mask)
                        gates[gid] = ("AND", [("NLIT", i, j, l) for l in bits])
                        b_node[(i, j, s_mask)] = gid
        assert len(gates) == k * n * ((1 << d) - d - 1)
        return gates, b_node

    def compute_depths_and_eval(gates, root_id, ov_lists):
        # Verify DAG via BFS/memoized DFS and compute exact max gate depth
        memo_depth = {}
        memo_val = {}
        visiting = set()

        def dfs(node):
            if node in memo_depth:
                return memo_depth[node], memo_val[node]
            if node[0] == "CONST":
                return 0, node[1]
            if node[0] == "NLIT":
                _, i, j, l = node
                return 0, 1 - ov_lists[i][j][l]
            assert node not in visiting, f"Cycle at {node}"
            visiting.add(node)
            op, children = gates[node]
            max_cd = 0
            if op == "AND":
                val = 1
                for ch in children:
                    cd, cv = dfs(ch)
                    if cd > max_cd:
                        max_cd = cd
                    val &= cv
            else:
                assert op == "OR"
                val = 0
                for ch in children:
                    cd, cv = dfs(ch)
                    if cd > max_cd:
                        max_cd = cd
                    val |= cv
            visiting.remove(node)
            memo_depth[node] = max_cd + 1
            memo_val[node] = val
            return max_cd + 1, val

        return dfs(root_id)

    # All functions f: [d] -> [k]
    all_f = list(itertools.product(range(k), repeat=d))
    assert len(all_f) == k ** d

    # 1. Build C_{Pi3}
    g_pi3, b_pi3 = build_bottom_layer()
    d_gates = []
    # g: F -> [k], indexed as tuple of length k^d
    for g_tuple in itertools.product(range(k), repeat=len(all_f)):
        # Check if any f has f^{-1}(g(f)) == empty
        skip = False
        or_inputs = []
        for f_idx, f_tuple in enumerate(all_f):
            i_target = g_tuple[f_idx]
            s_mask = 0
            for l in range(d):
                if f_tuple[l] == i_target:
                    s_mask |= (1 << l)
            if s_mask == 0:
                skip = True
                break
            for j in range(n):
                or_inputs.append(b_pi3[(i_target, j, s_mask)])
        if not skip:
            gid = ("DG", g_tuple)
            g_pi3[gid] = ("OR", or_inputs)
            d_gates.append(gid)
    root_pi3 = ("OUT_PI3",)
    g_pi3[root_pi3] = ("AND", d_gates)
    assert len(g_pi3) <= 1 + (k ** (k ** d)) + k * n * ((1 << d) - d - 1)

    # 2. Build C_4
    g_s4, b_s4 = build_bottom_layer()
    e_node = {}
    for i in range(k):
        for s_mask in range(1, 1 << d):
            gid = ("E", i, s_mask)
            g_s4[gid] = ("OR", [b_s4[(i, j, s_mask)] for j in range(n)])
            e_node[(i, s_mask)] = gid
    assert len(g_s4) == k * ((1 << d) - 1) + k * n * ((1 << d) - d - 1)

    a_gates = []
    for f_tuple in all_f:
        pre = [0] * k
        for l in range(d):
            pre[f_tuple[l]] |= (1 << l)
        and_inputs = [e_node[(i, pre[i])] for i in range(k) if pre[i] != 0]
        gid = ("AF", f_tuple)
        g_s4[gid] = ("AND", and_inputs)
        a_gates.append(gid)
    root_s4 = ("OUT_S4",)
    g_s4[root_s4] = ("OR", a_gates)
    assert len(g_s4) <= 1 + (k ** d) + k * ((1 << d) - 1) + k * n * ((1 << d) - d - 1)

    # Check depths and truth tables
    if check_truth_table:
        n_bits = k * n * d
        assert n_bits <= 12
        for mask in range(1 << n_bits):
            ov_lists = []
            idx = 0
            for i in range(k):
                li = []
                for j in range(n):
                    vec = []
                    for l in range(d):
                        vec.append((mask >> idx) & 1)
                        idx += 1
                    li.append(tuple(vec))
                ov_lists.append(li)
            expected = eval_ov(ov_lists, d)
            d_pi3, v_pi3 = compute_depths_and_eval(g_pi3, root_pi3, ov_lists)
            d_s4, v_s4 = compute_depths_and_eval(g_s4, root_s4, ov_lists)
            assert d_pi3 <= 3 and d_s4 <= 4
            assert v_pi3 == expected, f"C_Pi3 mismatch for {(k, n, d)}"
            assert v_s4 == expected, f"C_4 mismatch for {(k, n, d)}"
    else:
        dummy = [[tuple([0] * d) for _ in range(n)] for _ in range(k)]
        d_pi3, _ = compute_depths_and_eval(g_pi3, root_pi3, dummy)
        d_s4, _ = compute_depths_and_eval(g_s4, root_s4, dummy)
        assert d_pi3 <= 3 and d_s4 <= 4

    return len(g_pi3), len(g_s4)


def verify_theorem2_circuits_and_asymptotics():
    """Verify Theorem 2 explicit circuits and threshold asymptotics."""
    exhaustive_cases = [(2, 1, 1), (2, 2, 1), (2, 2, 2), (2, 3, 2), (3, 2, 1)]
    for k, n, d in exhaustive_cases:
        sz3, sz4 = build_and_verify_circuits_thm2(k, n, d, check_truth_table=True)
    # Larger structural check (k=3, n=2, d=2: k^(k^d) = 3^9 = 19683)
    sz3_b, sz4_b = build_and_verify_circuits_thm2(3, 2, 2, check_truth_table=False)

    # Check Theorem 2 threshold algebra cleanly with exact integers:
    # For d <= floor_logk(floor_logk(n, k), k), check k^(k^d) <= n
    for k in (2, 3, 4):
        for exp in (10, 20, 40):
            n = 1 << exp
            lk_n = floor_logk(n, k)
            if lk_n >= k:
                d_thresh = floor_logk(lk_n, k)
                assert k ** (k ** d_thresh) <= n
            # At d = d0(k, n), check 2^d0 <= 2^k * (2*a)^k where a = k * ceil(k log n)
            a = k * (k * exp)
            d0 = k * (1 + ceil_log2(a))
            assert (1 << d0) <= (1 << k) * ((2 * a) ** k)

    print(f"THEOREM2_CIRCUITS: OK (exhaustive={len(exhaustive_cases)}, extra={(3, 2, 2)} sizes={(sz3_b, sz4_b)})")


def main():
    verify_lemma1_minterms()
    verify_lemma2_restriction()
    verify_lemma3_sigma3_proj()
    verify_lemma4_pi3_proj()
    verify_theorem1_inequalities()
    verify_theorem2_circuits_and_asymptotics()
    print("PASS")


if __name__ == "__main__":
    main()
