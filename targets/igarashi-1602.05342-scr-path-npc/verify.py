"""Exact zero-float stdlib verifier for targets/igarashi-1602.05342-scr-path-npc/PROOF.md."""


def build_game(n, clauses):
    """Build the exact path hedonic game G_phi from PROOF.md.

    clauses: list of lists of (var_idx in 0..n-1, is_pos bool).
    Returns (N, X_list, rank_fn) where rank_fn(u, l, r) returns int in {0..4}
    for player u in 0..N-1 and connected subpath [l, r] with l <= u <= r.
    """
    m = len(clauses)
    assert n >= 1 and m >= 1
    for c in clauses:
        vars_pos = {}
        for vi, pos in c:
            assert 0 <= vi < n
            if vi in vars_pos:
                assert vars_pos[vi] == pos, "tautological or duplicate check failed"
            vars_pos[vi] = pos

    # Vertex indexing:
    # 0 .. 2m-1: L_1 .. L_{2m}
    # 2m + 4*i + {0,1,2,3}: v_{i,1}, v_{i,2}, v_{i,3}, v_{i,4}
    # 2m + 4n .. 4m + 4n - 1: R_1 .. R_{2m}
    N = 4 * n + 4 * m
    v_start = 2 * m
    r_start = 2 * m + 4 * n

    x_map = {}  # (l, r) -> clause_idx j
    x_list = []
    for j in range(m):
        # X_{j,a}: L_{2j+1} (idx 2j) .. R_{2j+1} (idx r_start + 2j)
        xa = (2 * j, r_start + 2 * j)
        # X_{j,b}: L_{2j+2} (idx 2j+1) .. R_{2j+2} (idx r_start + 2j+1)
        xb = (2 * j + 1, r_start + 2 * j + 1)
        assert xa not in x_map and xb not in x_map and xa != xb
        x_map[xa] = j
        x_map[xb] = j
        x_list.append(xa)
        x_list.append(xb)

    # Check Observation 2 & 3
    assert len(x_list) == 2 * m
    for j in range(m):
        xa = x_list[2 * j]
        xb = x_list[2 * j + 1]
        assert xa[1] - xa[0] + 1 >= 4 * n + 2 * m + 1
        assert xb[1] - xb[0] + 1 >= 4 * n + 2 * m + 1
        assert xb[0] == xa[0] + 1 and xb[1] == xa[1] + 1

    # Literal lookup per variable: +1 if pos in C_j, -1 if neg in C_j, 0 else
    lit = [{} for _ in range(n)]
    for j, c in enumerate(clauses):
        for vi, pos in c:
            lit[vi][j] = 1 if pos else -1

    def rank(u, l, r):
        assert 0 <= l <= u <= r < N
        is_x = (l, r) in x_map
        if u < v_start or u >= r_start:
            if is_x:
                return 2
            if l == r:
                return 1
            return 0
        off = u - v_start
        i, pos = divmod(off, 4)
        base = v_start + 4 * i
        t_i = (base, base + 1)
        tp_i = (base + 2, base + 3)
        f_i = (base, base + 3)
        if is_x:
            j = x_map[(l, r)]
            lv = lit[i].get(j, 0)
            if pos == 0:
                return 3 if lv == 1 else 4
            if pos == 1:
                return 3
            if pos == 2:
                return 3 if lv == -1 else 4
            return 3
        if pos == 0:
            if (l, r) == t_i:
                return 4
            if (l, r) == f_i:
                return 2
            return 1 if l == r else 0
        if pos == 1:
            if (l, r) == f_i:
                return 3
            if (l, r) == t_i:
                return 2
            return 1 if l == r else 0
        if pos == 2:
            if (l, r) == f_i:
                return 4
            if (l, r) == tp_i:
                return 2
            return 1 if l == r else 0
        if (l, r) == tp_i:
            return 3
        if (l, r) == f_i:
            return 2
        return 1 if l == r else 0

    return N, x_list, rank


def all_scr_partitions(n, clauses):
    """Exhaustively test ALL 2^{N-1} connected partitions of P_N for SCR stability."""
    N, x_list, rank = build_game(n, clauses)
    # Precompute rank table R[u][(l, r)] for O(1) lookup
    subpaths = [(l, r) for l in range(N) for r in range(l, N)]
    rk = [{} for _ in range(N)]
    for l, r in subpaths:
        for u in range(l, r + 1):
            rk[u][(l, r)] = rank(u, l, r)

    scr = []
    total = 1 << (N - 1)
    for mask in range(total):
        # Bit b (0..N-2) == 1 means cut between b and b+1
        cur_rk = [0] * N
        parts = []
        l = 0
        for b in range(N - 1):
            if (mask >> b) & 1:
                iv = (l, b)
                parts.append(iv)
                for u in range(l, b + 1):
                    cur_rk[u] = rk[u][iv]
                l = b + 1
        iv = (l, N - 1)
        parts.append(iv)
        for u in range(l, N):
            cur_rk[u] = rk[u][iv]

        blocked = False
        for iv in subpaths:
            ll, rr = iv
            strict = False
            ok = True
            for u in range(ll, rr + 1):
                rv = rk[u][iv]
                cv = cur_rk[u]
                if rv < cv:
                    ok = False
                    break
                if rv > cv:
                    strict = True
            if ok and strict:
                blocked = True
                break
        if not blocked:
            scr.append(tuple(parts))
    return N, total, scr


def expected_scr_partitions(n, clauses):
    m = len(clauses)
    v_start = 2 * m
    r_start = 2 * m + 4 * n
    out = set()
    for amask in range(1 << n):
        assign = [(amask >> i) & 1 for i in range(n)]
        sat = True
        for c in clauses:
            if not any((assign[vi] == 1) == pos for vi, pos in c):
                sat = False
                break
        if not sat:
            continue
        parts = [(d, d) for d in range(v_start)]
        for i in range(n):
            b = v_start + 4 * i
            if assign[i] == 1:
                parts.append((b, b + 1))
                parts.append((b + 2, b + 3))
            else:
                parts.append((b, b + 3))
        parts.extend((d, d) for d in range(r_start, r_start + 2 * m))
        out.add(tuple(parts))
    return out


def suite_1_v_gadget_standalone():
    # Verify all 2^3 = 8 connected partitions of a single 4-vertex gadget V_i
    N, x_list, rank = build_game(1, [[(0, True)]])
    # Extract internal ranks on V_0 = [2, 5]
    v0 = 2
    sub = [(l, r) for l in range(v0, v0 + 4) for r in range(l, v0 + 4)]
    scr = []
    for mask in range(8):
        parts = []
        cur = {}
        l = v0
        for b in range(3):
            if (mask >> b) & 1:
                iv = (l, v0 + b)
                parts.append(iv)
                for u in range(iv[0], iv[1] + 1):
                    cur[u] = rank(u, iv[0], iv[1])
                l = v0 + b + 1
        iv = (l, v0 + 3)
        parts.append(iv)
        for u in range(iv[0], iv[1] + 1):
            cur[u] = rank(u, iv[0], iv[1])
        blocked = False
        for iv in sub:
            ok = True
            strict = False
            for u in range(iv[0], iv[1] + 1):
                rv = rank(u, iv[0], iv[1])
                if rv < cur[u]:
                    ok = False
                    break
                if rv > cur[u]:
                    strict = True
            if ok and strict:
                blocked = True
                break
        if not blocked:
            scr.append(tuple(parts))
    assert set(scr) == {((2, 3), (4, 5)), ((2, 5),)}
    print("PASS suite_1_v_gadget_standalone (8/8 partitions, exact {T, F})")


def suite_2_exhaustive_n1_m1_m2():
    cases = [
        ("n1_m1_pos", 1, [[(0, True)]]),
        ("n1_m1_neg", 1, [[(0, False)]]),
        ("n1_m2_unsat", 1, [[(0, True)], [(0, False)]]),
        ("n1_m2_sat_pos", 1, [[(0, True)], [(0, True)]]),
        ("n1_m2_sat_neg", 1, [[(0, False)], [(0, False)]]),
    ]
    for name, n, clauses in cases:
        N, total, scr = all_scr_partitions(n, clauses)
        exp = expected_scr_partitions(n, clauses)
        assert set(scr) == exp, f"{name}: got {scr}, exp {exp}"
        print(f"  {name}: N={N} checked {total} partitions, exact SCR count={len(scr)}")
    print("PASS suite_2_exhaustive_n1_m1_m2")


def suite_3_exhaustive_3sat_and_2sat():
    cases = [
        ("3sat_n3_m1", 3, [[(0, True), (1, False), (2, True)]]),
        ("2sat_n2_m2_xor", 2, [[(0, True), (1, True)], [(0, False), (1, False)]]),
        ("2sat_n2_m2_eq", 2, [[(0, True), (1, False)], [(0, False), (1, True)]]),
        ("2sat_n2_m2_dup", 2, [[(0, True), (1, False)], [(0, True), (1, False)]]),
    ]
    for name, n, clauses in cases:
        N, total, scr = all_scr_partitions(n, clauses)
        exp = expected_scr_partitions(n, clauses)
        assert set(scr) == exp, f"{name}: got {scr}, exp {exp}"
        print(f"  {name}: N={N} checked {total} partitions, exact SCR count={len(scr)}")
    print("PASS suite_3_exhaustive_3sat_and_2sat")


def suite_4_larger_3sat_witnesses():
    # For larger 3-SAT (incl. UNSAT 3-SAT on 3 vars with 8 clauses, and 4-var SAT),
    # verify EVERY canonical assignment partition pi_alpha is SCR iff alpha satisfies phi!
    unsat_clauses = []
    for mask in range(8):
        unsat_clauses.append([(i, bool((mask >> i) & 1)) for i in range(3)])
    N, x_list, rank = build_game(3, unsat_clauses)
    subpaths = [(l, r) for l in range(N) for r in range(l, N)]
    v_start = 2 * len(unsat_clauses)
    r_start = v_start + 12
    for amask in range(8):
        assign = [(amask >> i) & 1 for i in range(3)]
        cur_rk = [0] * N
        for d in range(v_start):
            cur_rk[d] = rank(d, d, d)
        for d in range(r_start, N):
            cur_rk[d] = rank(d, d, d)
        for i in range(3):
            b = v_start + 4 * i
            if assign[i] == 1:
                for u in (b, b + 1):
                    cur_rk[u] = rank(u, b, b + 1)
                for u in (b + 2, b + 3):
                    cur_rk[u] = rank(u, b + 2, b + 3)
            else:
                for u in range(b, b + 4):
                    cur_rk[u] = rank(u, b, b + 3)
        # Must be weakly blocked by the exact falsified clause's X_{j,a}
        blocked = False
        for iv in x_list:
            ok = True
            strict = False
            for u in range(iv[0], iv[1] + 1):
                rv = rank(u, iv[0], iv[1])
                if rv < cur_rk[u]:
                    ok = False
                    break
                if rv > cur_rk[u]:
                    strict = True
            if ok and strict:
                blocked = True
                break
        assert blocked

    # Also test a 4-var 5-clause 3-SAT instance: verify all 16 assignments match sat <=> SCR!
    c4 = [
        [(0, True), (1, True), (2, False)],
        [(0, False), (2, True), (3, True)],
        [(1, False), (2, False), (3, False)],
        [(0, True), (1, False), (3, True)],
        [(0, False), (1, True), (3, False)],
    ]
    N, x_list, rank = build_game(4, c4)
    subpaths = [(l, r) for l in range(N) for r in range(l, N)]
    v_start = 2 * len(c4)
    r_start = v_start + 16
    sat_cnt = 0
    for amask in range(16):
        assign = [(amask >> i) & 1 for i in range(4)]
        is_sat = all(any((assign[vi] == 1) == pos for vi, pos in c) for c in c4)
        cur_rk = [0] * N
        for d in range(v_start):
            cur_rk[d] = rank(d, d, d)
        for d in range(r_start, N):
            cur_rk[d] = rank(d, d, d)
        for i in range(4):
            b = v_start + 4 * i
            if assign[i] == 1:
                for u in (b, b + 1):
                    cur_rk[u] = rank(u, b, b + 1)
                for u in (b + 2, b + 3):
                    cur_rk[u] = rank(u, b + 2, b + 3)
            else:
                for u in range(b, b + 4):
                    cur_rk[u] = rank(u, b, b + 3)
        blocked = False
        for iv in subpaths:
            ok = True
            strict = False
            for u in range(iv[0], iv[1] + 1):
                rv = rank(u, iv[0], iv[1])
                if rv < cur_rk[u]:
                    ok = False
                    break
                if rv > cur_rk[u]:
                    strict = True
            if ok and strict:
                blocked = True
                break
        assert (not blocked) == is_sat
        if is_sat:
            sat_cnt += 1
    assert 0 < sat_cnt < 16
    print(f"PASS suite_4_larger_3sat_witnesses (UNSAT 3-SAT 8/8 blocked; 4-var 3-SAT {sat_cnt}/16 exact)")


def suite_5_x_self_blocking_check():
    # Confirm explicitly that every X_{j,a} is weakly blocked by X_{j,b} and vice versa
    # even when the rest of the path consists of arbitrary singletons
    clauses = [[(0, True), (1, False), (2, True)], [(0, False), (1, True), (2, False)]]
    N, x_list, rank = build_game(3, clauses)
    for j in range(len(clauses)):
        xa = x_list[2 * j]
        xb = x_list[2 * j + 1]
        for chosen, other in [(xa, xb), (xb, xa)]:
            cur_rk = [rank(u, u, u) for u in range(N)]
            for u in range(chosen[0], chosen[1] + 1):
                cur_rk[u] = rank(u, chosen[0], chosen[1])
            strict = False
            for u in range(other[0], other[1] + 1):
                rv = rank(u, other[0], other[1])
                assert rv >= cur_rk[u]
                if rv > cur_rk[u]:
                    strict = True
            assert strict
    print("PASS suite_5_x_self_blocking_check")


def main():
    suite_1_v_gadget_standalone()
    suite_2_exhaustive_n1_m1_m2()
    suite_3_exhaustive_3sat_and_2sat()
    suite_4_larger_3sat_witnesses()
    suite_5_x_self_blocking_check()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
