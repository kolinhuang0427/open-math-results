# Pure-integer, zero-import verifier for barrett-dmtcs2294-sgee-sigma2p.
# Verifies the Sigma_2^p-completeness reduction of PROOF.md for general Boolean SGEE:
# 1. Exhaustive check over ALL 2^n target configurations C, ALL n! permutations pi,
#    and ALL 2^n initial configurations C' for:
#    - a=0, b=1 (n=3, all 4 truth tables of psi(y_1))
#    - a=1, b=1 (n=4, all 16 truth tables of psi(x_1, y_1))
#    - a=1, b=2 (n=5, 12 diverse truth tables of psi(x_1, y_1, y_2))
#    Confirming in every case that the exact SGE set equals
#    {(alpha, c=1, d=1, Y=0^b) : forall beta, psi(alpha, beta) == 0}.
# 2. Constructive predecessor witness verification for Cases 1, 2a, 2b, 3, and
#    Case 4 (<=) on ALL 2^{a+b+2} configurations for (a=2, b=2) (n=6, 64 configs)
#    and (a=2, b=3) (n=7, 128 configs), verifying exact simulation output C.
# 3. Structural graph check (simple, no self-loops, vc={c,d} covers all edges,
#    every formula depends only on N_G[v]) for (a=2, b=3).
# Uses only +, -, *, comparisons, indexing, loops, lists, dicts, sets, tuples,
# and integers (zero imports, zero floats, zero division, zero modulo, zero
# pow/bitwise/shifts).


def int_to_bits(val, width):
    # Pure-integer binary expansion (MSB first) without div/mod/bitwise.
    pows = [1]
    for _ in range(width):
        pows.append(pows[-1] + pows[-1])
    x = val
    bits = [0] * width
    i = width - 1
    while i >= 0:
        if x >= pows[i]:
            bits[width - 1 - i] = 1
            x = x - pows[i]
        i = i - 1
    assert x == 0
    return tuple(bits)


def bits_to_index(bits):
    idx = 0
    for b in bits:
        idx = idx + idx + b
    return idx


def two_pow(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


def all_perms(items):
    if len(items) <= 1:
        return [tuple(items)]
    out = []
    for i in range(len(items)):
        head = items[i]
        rest = items[:i] + items[i + 1:]
        for tail in all_perms(rest):
            out.append((head,) + tail)
    return out


def eval_local(node, state, a, b, psi_table):
    # Node layout: 0..a-1 are X, a..a+b-1 are Y, a+b is c, a+b+1 is d.
    idx_c = a + b
    idx_d = a + b + 1
    if node < a:
        return state[node]
    if node == idx_c:
        return 1 - state[idx_c]
    if node == idx_d:
        if state[idx_d] == 1:
            return 0
        psi_idx = bits_to_index(state[:a + b])
        if psi_table[psi_idx] == 1:
            return 1
        if state[idx_c] == 1:
            for j in range(a, a + b):
                if state[j] == 1:
                    return 1
        return 0
    # node in Y
    return 1 if (state[node] == 1 and state[idx_c] == state[idx_d]) else 0


def step_sds(init_state, perm, a, b, psi_table):
    st = list(init_state)
    for node in perm:
        st[node] = eval_local(node, st, a, b, psi_table)
    return tuple(st)


def expected_sge_set(a, b, psi_table):
    sges = set()
    na = two_pow(a)
    nb = two_pow(b)
    for ai in range(na):
        alpha = int_to_bits(ai, a)
        all_zero = True
        for bi in range(nb):
            beta = int_to_bits(bi, b)
            if psi_table[bits_to_index(alpha + beta)] == 1:
                all_zero = False
                break
        if all_zero:
            sges.add(alpha + (0,) * b + (1, 1))
    return sges


def check_exhaustive(a, b, psi_table):
    n = a + b + 2
    total_c = two_pow(n)
    all_c = [int_to_bits(i, n) for i in range(total_c)]
    perms = all_perms(list(range(n)))
    reached = set()
    for c_init in all_c:
        for perm in perms:
            reached.add(step_sds(c_init, perm, a, b, psi_table))
            if len(reached) == total_c:
                break
        if len(reached) == total_c:
            break
    actual_sge = set()
    for c in all_c:
        if c not in reached:
            actual_sge.add(c)
    exp_sge = expected_sge_set(a, b, psi_table)
    assert actual_sge == exp_sge
    return len(actual_sge)


def witness_for_config(target, a, b, psi_table):
    # Returns (C', perm) producing target according to Cases 1-4 of PROOF.md,
    # or None if target is an expected SGE.
    idx_c = a + b
    idx_d = a + b + 1
    alpha = target[:a]
    y_t = target[a:a + b]
    c_t = target[idx_c]
    d_t = target[idx_d]
    x_nodes = list(range(a))
    y_nodes = list(range(a, a + b))
    if d_t == 0:
        if c_t == 0:
            c_init = alpha + y_t + (1, 1)
            perm = [idx_d, idx_c] + y_nodes + x_nodes
        else:
            c_init = alpha + y_t + (0, 1)
            perm = [idx_c] + y_nodes + [idx_d] + x_nodes
        return c_init, tuple(perm)
    # d_t == 1
    has_y1 = False
    for val in y_t:
        if val == 1:
            has_y1 = True
            break
    if c_t == 0:
        if not has_y1:
            y_init = (1,) + (0,) * (b - 1)
            c_init = alpha + y_init + (1, 0)
            perm = [idx_d, idx_c] + y_nodes + x_nodes
        else:
            c_init = alpha + y_t + (1, 0)
            perm = [idx_d] + y_nodes + [idx_c] + x_nodes
        return c_init, tuple(perm)
    # d_t == 1 and c_t == 1
    if has_y1:
        c_init = alpha + y_t + (0, 0)
        perm = y_nodes + [idx_c, idx_d] + x_nodes
        return c_init, tuple(perm)
    # Case 4: d_t == 1, c_t == 1, Y == 0^b
    nb = two_pow(b)
    for bi in range(nb):
        beta = int_to_bits(bi, b)
        if psi_table[bits_to_index(alpha + beta)] == 1:
            c_init = alpha + beta + (0, 0)
            perm = [idx_d] + y_nodes + [idx_c] + x_nodes
            return c_init, tuple(perm)
    return None


def check_graph_and_locality(a, b):
    n = a + b + 2
    idx_c = a + b
    idx_d = a + b + 1
    edges = [(idx_c, idx_d)]
    for i in range(a):
        edges.append((i, idx_d))
    for j in range(a, a + b):
        edges.append((j, idx_c))
        edges.append((j, idx_d))
    assert len(edges) == a + b + b + 1
    # Check simple (no self-loops, no duplicate edges) and vc={c,d}
    seen_e = set()
    closed_nbr = [{v} for v in range(n)]
    for u, v in edges:
        assert u != v
        e = (u, v) if u < v else (v, u)
        assert e not in seen_e
        seen_e.add(e)
        assert u == idx_c or u == idx_d or v == idx_c or v == idx_d
        closed_nbr[u].add(v)
        closed_nbr[v].add(u)
    # Verify degree of X is 1, Y is 2, and every local rule depends only on N_G[v]
    for i in range(a):
        assert len(closed_nbr[i]) == 2
    for j in range(a, a + b):
        assert len(closed_nbr[j]) == 3
    # Locality check on a representative psi table
    total_xy = two_pow(a + b)
    psi_table = [1 if (i == 0 or i == total_xy - 1) else 0 for i in range(total_xy)]
    for v in range(n):
        for s_idx in range(two_pow(n)):
            st = list(int_to_bits(s_idx, n))
            base = eval_local(v, st, a, b, psi_table)
            for w in range(n):
                if w not in closed_nbr[v]:
                    st[w] = 1 - st[w]
                    assert eval_local(v, st, a, b, psi_table) == base
                    st[w] = 1 - st[w]
    return len(edges)


def main():
    # 1. Exhaustive (a=0, b=1): all 4 truth tables of psi(y_1)
    ex_01_yes = 0
    for tm in range(two_pow(2)):
        tbl = list(int_to_bits(tm, 2))
        cnt = check_exhaustive(0, 1, tbl)
        if cnt > 0:
            ex_01_yes = ex_01_yes + 1
    assert ex_01_yes == 1

    # 2. Exhaustive (a=1, b=1): all 16 truth tables of psi(x_1, y_1)
    ex_11_yes = 0
    for tm in range(two_pow(4)):
        tbl = list(int_to_bits(tm, 4))
        cnt = check_exhaustive(1, 1, tbl)
        if cnt > 0:
            ex_11_yes = ex_11_yes + 1
    # Out of 16 functions psi(x1,y1), 7 have at least one x1 with psi(x1,0)=psi(x1,1)=0
    assert ex_11_yes == 7
    print("EXHAUSTIVE_SMALL_OK a0b1=4/1 a1b1=16/7")

    # 3. Exhaustive (a=1, b=2): 12 diverse truth tables of psi(x_1, y_1, y_2)
    tables_12 = [
        [0, 0, 0, 0, 0, 0, 0, 0],  # UNSAT (2 SGEs)
        [1, 1, 1, 1, 1, 1, 1, 1],  # tautology (0 SGEs)
        [1, 0, 0, 0, 0, 0, 0, 0],  # x1=1 good, x1=0 bad (1 SGE)
        [0, 0, 0, 0, 0, 0, 0, 1],  # x1=0 good, x1=1 bad (1 SGE)
        [0, 1, 0, 0, 1, 0, 0, 0],  # both x1 bad (0 SGEs)
        [0, 0, 1, 0, 0, 0, 0, 1],  # both x1 bad (0 SGEs)
        [0, 1, 1, 1, 0, 0, 0, 0],  # x1=1 good (1 SGE)
        [0, 0, 0, 0, 1, 1, 1, 0],  # x1=0 good (1 SGE)
        [0, 0, 0, 1, 0, 1, 1, 0],  # both x1 bad (0 SGEs)
        [1, 0, 0, 1, 0, 0, 0, 0],  # x1=1 good (1 SGE)
        [0, 0, 0, 0, 0, 1, 0, 0],  # x1=0 good (1 SGE)
        [0, 1, 0, 0, 0, 0, 1, 0],  # both x1 bad (0 SGEs)
    ]
    ex_12_yes = 0
    for tbl in tables_12:
        cnt = check_exhaustive(1, 2, tbl)
        if cnt > 0:
            ex_12_yes = ex_12_yes + 1
    assert ex_12_yes == 7
    print("EXHAUSTIVE_A1B2_OK tables=12 yes=7")

    # 4. Witness verification of Cases 1-4 on (a=2, b=2) and (a=2, b=3)
    wit_checks = 0
    for a, b in ((2, 2), (2, 3)):
        tsize = two_pow(a + b)
        # 4 psi patterns: UNSAT, tautology, single-alpha-sat, single-point-sat
        pats = [
            [0] * tsize,
            [1] * tsize,
            [1 if i < two_pow(b) else 0 for i in range(tsize)],
            [1 if i == tsize - 1 else 0 for i in range(tsize)],
        ]
        # Verify the explicit constructive witnesses cover every non-expected-SGE config
        n = a + b + 2
        for tbl in pats:
            exp_sge = expected_sge_set(a, b, tbl)
            for ci in range(two_pow(n)):
                target = int_to_bits(ci, n)
                w = witness_for_config(target, a, b, tbl)
                if target in exp_sge:
                    assert w is None
                else:
                    assert w is not None
                    c_init, perm = w
                    assert len(perm) == n and len(set(perm)) == n
                    out = step_sds(c_init, perm, a, b, tbl)
                    assert out == target
                    wit_checks = wit_checks + 1
    print("WITNESS_CASES_OK checks=" + str(wit_checks))

    # 5. Graph structure & locality verification for (a=2, b=3)
    e_cnt = check_graph_and_locality(2, 3)
    print("LOCALITY_OK a2b3_edges=" + str(e_cnt))
    print("ALL_CHECKS_PASSED")


main()
