import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.USub, ast.Not)
    nodes = 0
    found = set()
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for a in node.names:
                found.add(a.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("BinOp forbidden: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("AugAssign forbidden: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise AssertionError("UnaryOp forbidden: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Float/complex forbidden")
    if found != allowed_imports:
        raise AssertionError("Bad imports: " + str(sorted(found)))
    print("AST_SELF_AUDIT=PASS imports=" + str(sorted(found)) + " nodes=" + str(nodes))


def wrap(x, p):
    while x < 0:
        x = x + p
    while x >= p:
        x = x - p
    return x


def parity(x):
    return wrap(x, 2)


def xor_bit(a, b):
    return 1 if a != b else 0


def parse_grid(rows):
    n = len(rows)
    m = len(rows[0])
    bits = []
    for r in rows:
        assert len(r) == m
        for ch in r:
            if ch == "0":
                bits.append(0)
            elif ch == "1":
                bits.append(1)
            else:
                raise AssertionError("Bad char: " + ch)
    return n, m, bits


def bits_to_key(bits):
    # Exact base-2 encoding using only + and *.
    val = 0
    p = 1
    for b in bits:
        if b == 1:
            val = val + p
        p = p * 2
    return val


def build_pows(nc):
    pows = [1] * nc
    i = 1
    while i < nc:
        pows[i] = pows[i - 1] * 2
        i = i + 1
    return pows


def build_neighbors(n, m):
    nbrs = []
    for i in range(n):
        im = wrap(i - 1, n)
        ip = wrap(i + 1, n)
        for j in range(m):
            jm = wrap(j - 1, m)
            jp = wrap(j + 1, m)
            nbrs.append((
                im * m + jm, im * m + j, im * m + jp,
                i * m + jm,  i * m + j,  i * m + jp,
                ip * m + jm, ip * m + j, ip * m + jp,
            ))
    return nbrs


def moore_sum_and_pot(bits, nb9, center_val):
    s9 = (
        bits[nb9[0]] + bits[nb9[1]] + bits[nb9[2]]
        + bits[nb9[3]] + bits[nb9[4]] + bits[nb9[5]]
        + bits[nb9[6]] + bits[nb9[7]] + bits[nb9[8]]
    )
    # Potential v_ij = (# of 8 neighbors equal to center_val) - 2.
    if center_val == 0:
        v = 6 - s9
        nxt = 1 if s9 <= 4 else 0
    else:
        v = s9 - 3
        nxt = 1 if s9 <= 4 else 0
    return s9, v, nxt


def scan_state(bits, nbrs):
    act = []
    irrev = 0
    energy = 0
    idx = 0
    nc = len(bits)
    while idx < nc:
        cv = bits[idx]
        s9, v, nxt = moore_sum_and_pot(bits, nbrs[idx], cv)
        energy = energy + v
        if nxt != cv:
            act.append((idx, s9, v))
            if v >= 3:
                irrev = irrev + 1
        idx = idx + 1
    return act, irrev, energy


def bfs_component(bits0, n, m, max_states):
    nc = n * m
    nbrs = build_neighbors(n, m)
    pows = build_pows(nc)
    k0 = bits_to_key(bits0)
    vis = {k0: 0}
    queue = [(k0, list(bits0))]
    edges = []
    head = 0
    stable_cnt = 0
    irrev_cnt = 0
    min_act = nc + 1
    max_act = 0
    energies = set()
    truncated = False
    while head < len(queue):
        key, cur = queue[head]
        head = head + 1
        act, ir, en = scan_state(cur, nbrs)
        energies.add(en)
        irrev_cnt = irrev_cnt + ir
        la = len(act)
        if la == 0:
            stable_cnt = stable_cnt + 1
        if la < min_act:
            min_act = la
        if la > max_act:
            max_act = la
        for idx, s9, v in act:
            cv = cur[idx]
            if cv == 0:
                nkey = key + pows[idx]
            else:
                nkey = key - pows[idx]
            edges.append((key, nkey))
            if nkey not in vis:
                if len(vis) >= max_states:
                    truncated = True
                    return {
                        "truncated": True,
                        "count": len(vis),
                        "irrev": irrev_cnt,
                        "stable": stable_cnt,
                    }
                nb = list(cur)
                nb[idx] = 1 - cv
                vis[nkey] = len(vis)
                queue.append((nkey, nb))
    # Verify exact reversibility of every directed edge (implies strong connectivity).
    edge_set = set(edges)
    all_rev = True
    for u, v in edges:
        if (v, u) not in edge_set:
            all_rev = False
            break
    return {
        "truncated": truncated,
        "count": len(vis),
        "keys": set(vis.keys()),
        "stable": stable_cnt,
        "irrev": irrev_cnt,
        "min_act": min_act,
        "max_act": max_act,
        "energies": sorted(energies),
        "num_dir_edges": len(edges),
        "all_reversible": all_rev,
    }


def make_cb_from_b0_delta(n, m, b0, delta):
    two_n = 2 * n
    assert len(delta) == two_n
    b = [0] * (two_n + 1)
    b[0] = b0
    t = 0
    while t < two_n:
        assert delta[t] == 0 or delta[t] == 1
        b[t + 1] = b[t] + delta[t]
        t = t + 1
    assert b[two_n] == b0 + m
    bits = [0] * (n * m)
    i = 0
    while i < n:
        pi = parity(i)
        bi = b[i]
        bin_ = b[i + n]
        wi = bin_ - bi
        assert wi >= 1 and wi <= m - 1
        j = 0
        while j < m:
            off = wrap(j - bi, m)
            e_val = 1 if off < wi else 0
            bits[i * m + j] = xor_bit(e_val, pi)
            j = j + 1
        i = i + 1
    return bits


def generate_analytic_set(n, m, k_zeros):
    # Generates all keys for A_{n, m} where 2n - m = k_zeros.
    two_n = 2 * n
    assert two_n - m == k_zeros
    keys = set()
    pows = build_pows(n * m)
    # Enumerate all subsets of {0, ..., two_n - 1} of size k_zeros via recursion.
    delta = [1] * two_n

    def rec(start, left):
        if left == 0:
            b0 = 0
            while b0 < m:
                bits = make_cb_from_b0_delta(n, m, b0, delta)
                val = 0
                idx = 0
                while idx < len(bits):
                    if bits[idx] == 1:
                        val = val + pows[idx]
                    idx = idx + 1
                keys.add(val)
                b0 = b0 + 1
            return
        pos = start
        limit = two_n - left + 1
        while pos < limit:
            delta[pos] = 0
            rec(pos + 1, left - 1)
            delta[pos] = 1
            pos = pos + 1

    rec(0, k_zeros)
    return keys


def transpose_bits(bits, n, m):
    out = [0] * (n * m)
    for i in range(n):
        for j in range(m):
            out[j * n + i] = bits[i * m + j]
    return out


def reflect_cols(bits, n, m):
    out = [0] * (n * m)
    for i in range(n):
        for j in range(m):
            out[i * m + (m - 1 - j)] = bits[i * m + j]
    return out


def verify_single_boundary_table():
    # Verify directly against Definition 2 (9-cell Moore sum on c = e XOR (t mod 2))
    # for both row parities p in {0, 1}, all 4 increment pairs (d0, d1) in {0, 1}^2,
    # and all offsets u = j - b0 in {-2, -1, 0, 1, 2}.
    expected = {
        (0, 0): (0, 1, 1, 0, 0),
        (0, 1): (0, 0, 2, 1, 0),
        (1, 0): (1, 2, 0, 0, 0),
        (1, 1): (1, 1, 1, 1, 0),
    }
    checked = 0
    for d0 in (0, 1):
        for d1 in (0, 1):
            bm1 = 0
            b0 = d0
            b1 = d0 + d1
            b_row = [bm1, b0, b1]
            for p_center in (0, 1):
                got_v = []
                for u in (-2, -1, 0, 1, 2):
                    j = b0 + u
                    s9 = 0
                    for r_idx in (0, 1, 2):
                        rp = p_center if r_idx == 1 else (1 - p_center)
                        for dj in (-1, 0, 1):
                            jj = j + dj
                            ev = 1 if jj >= b_row[r_idx] else 0
                            cv = xor_bit(ev, rp)
                            s9 = s9 + cv
                    ec = 1 if j >= b0 else 0
                    cc = xor_bit(ec, p_center)
                    if cc == 0:
                        v = 6 - s9
                        act = 1 if s9 <= 4 else 0
                    else:
                        v = s9 - 3
                        act = 1 if s9 >= 5 else 0
                    assert act == (1 if v >= 2 else 0)
                    got_v.append(v)
                    checked = checked + 1
                assert tuple(got_v) == expected[(d0, d1)]
                assert sum(got_v) == 2 + d0 + d1
    return checked


def verify_two_boundary_separation():
    # For W_min = 4 and W_min = 5, verify no boundary interference in any 3-row window
    # [b_r, a_r) with increments in {0, 1}, and confirm W_min = 3 has a violation.
    results = {}
    for w_min in (3, 4, 5):
        viols = 0
        for d0 in (0, 1):
            for d1 in (0, 1):
                for u0 in (0, 1):
                    for u1 in (0, 1):
                        wm1 = w_min
                        while wm1 <= w_min + 3:
                            bm1, b0, b1 = 0, d0, d0 + d1
                            am1, a0, a1 = wm1, wm1 + u0, wm1 + u0 + u1
                            w0 = a0 - b0
                            w1 = a1 - b1
                            if w0 >= w_min and w1 >= w_min:
                                bs = [bm1, b0, b1]
                                as_ = [am1, a0, a1]
                                j = -2
                                while j <= a1 + 2:
                                    for p_center in (0, 1):
                                        s9 = 0
                                        for r_idx in (0, 1, 2):
                                            rp = p_center if r_idx == 1 else (1 - p_center)
                                            for dj in (-1, 0, 1):
                                                jj = j + dj
                                                ev = 1 if (jj >= bs[r_idx] and jj < as_[r_idx]) else 0
                                                s9 = s9 + xor_bit(ev, rp)
                                        ec = 1 if (j >= b0 and j < a0) else 0
                                        cc = xor_bit(ec, p_center)
                                        v = (6 - s9) if cc == 0 else (s9 - 3)
                                        exp_act = (
                                            (d0 == 0 and d1 == 1 and j == b0)
                                            or (d0 == 1 and d1 == 0 and j == b0 - 1)
                                            or (u0 == 0 and u1 == 1 and j == a0)
                                            or (u0 == 1 and u1 == 0 and j == a0 - 1)
                                        )
                                        if v >= 3 or ((v == 2) != exp_act):
                                            viols = viols + 1
                                    j = j + 1
                            wm1 = wm1 + 1
        results[w_min] = viols
    assert results[3] > 0
    assert results[4] == 0
    assert results[5] == 0
    return results


def verify_phase_cycle(bits0, n, m, analytic_keys):
    # Alternating Phase I (add diamond: d_ij = 0 -> 1) and Phase II (delete diamond: d_ij = 1 -> 0)
    # where d_ij = c_ij XOR (j mod 2), starting from bits0 in A_{7, 12}.
    assert parity(m) == 0
    nbrs = build_neighbors(n, m)
    cur = list(bits0)
    seen = {}
    phase = 0
    while phase < 20:
        key = bits_to_key(cur)
        assert key in analytic_keys
        tag = (key, parity(phase))
        if tag in seen:
            return seen[tag], phase
        seen[tag] = phase
        target_d = parity(phase)  # 0 = add diamond (Phase I), 1 = delete diamond (Phase II)
        while True:
            picked = -1
            i = 0
            while i < n and picked == -1:
                j = 0
                while j < m:
                    idx = i * m + j
                    cv = cur[idx]
                    dv = xor_bit(cv, parity(j))
                    if dv == target_d:
                        _, v, nxt = moore_sum_and_pot(cur, nbrs[idx], cv)
                        if nxt != cv:
                            assert v == 2
                            picked = idx
                            break
                    j = j + 1
                i = i + 1
            if picked == -1:
                break
            cur[picked] = 1 - cur[picked]
            assert bits_to_key(cur) in analytic_keys
        phase = phase + 1
    raise AssertionError("Did not repeat within 20 phases")


def main():
    ast_self_audit(__file__)

    # 1. Explicit 7x12 counterexample c^0 (n=7 odd, m=12 even, N=84).
    rows_7x12 = [
        "111110000000",
        "000000111111",
        "111111100000",
        "100000001111",
        "001111111000",
        "111000000011",
        "000011111110",
    ]
    n, m, c0 = parse_grid(rows_7x12)
    assert n == 7 and m == 12
    assert parity(n) == 1 and parity(m) == 0
    assert c0 == make_cb_from_b0_delta(7, 12, 0, [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])

    nbrs_7x12 = build_neighbors(7, 12)
    act0, ir0, en0 = scan_state(c0, nbrs_7x12)
    assert len(act0) == 2 and ir0 == 0 and en0 == 52
    assert act0[0] == (0 * 12 + 11, 4, 2)
    assert act0[1] == (2 * 12 + 0, 5, 2)
    print("CEX_7X12_C0_OK active=[(0,11,s9=4,v=2),(2,0,s9=5,v=2)] energy=" + str(en0))

    # 2. Verify a stable configuration exists on 7x12 (vertical stripes c_ij = j mod 2).
    vstripe = [parity(j) for i in range(7) for j in range(12)]
    acts, irs, ens = scan_state(vstripe, nbrs_7x12)
    assert len(acts) == 0 and irs == 0 and ens == 0
    print("STABLE_7X12_EXISTS_OK active=0 energy=0")

    # 3. Full exhaustive BFS from c^0 on 7x12 + bijection with analytic set A_{7,12}.
    res_7x12 = bfs_component(c0, 7, 12, 5000)
    assert not res_7x12["truncated"]
    assert res_7x12["count"] == 1092  # 12 * C(14, 2) = 12 * 91
    assert res_7x12["stable"] == 0
    assert res_7x12["irrev"] == 0
    assert res_7x12["min_act"] == 2
    assert res_7x12["max_act"] == 4
    assert res_7x12["energies"] == [52]
    assert res_7x12["all_reversible"]
    ana_7x12 = generate_analytic_set(7, 12, 2)
    assert len(ana_7x12) == 1092
    assert res_7x12["keys"] == ana_7x12

    # Check the random-probe witness lies in the exact same 1092-state attractor,
    # and its column-reflection is disjoint (second 1092-state attractor).
    rows_probe = [
        "000111110000",
        "111100000111",
        "000001111100",
        "111111000001",
        "000000011111",
        "011111100000",
        "110000011111",
    ]
    _, _, c_probe = parse_grid(rows_probe)
    assert bits_to_key(c_probe) in ana_7x12
    c_refl = reflect_cols(c0, 7, 12)
    assert bits_to_key(c_refl) not in ana_7x12
    res_refl = bfs_component(c_refl, 7, 12, 5000)
    assert not res_refl["truncated"] and res_refl["count"] == 1092
    assert res_refl["stable"] == 0 and res_refl["energies"] == [52]
    assert res_refl["keys"].isdisjoint(ana_7x12)
    print(
        "BFS_7X12_OK states=" + str(res_7x12["count"])
        + " stable=" + str(res_7x12["stable"])
        + " irrev=" + str(res_7x12["irrev"])
        + " act_range=[" + str(res_7x12["min_act"]) + "," + str(res_7x12["max_act"]) + "]"
        + " energies=" + str(res_7x12["energies"])
        + " dir_edges=" + str(res_7x12["num_dir_edges"])
        + " reversible=" + str(res_7x12["all_reversible"])
        + " bijection_exact=True"
    )

    # 4. Verify alternating Phase I / Phase II diamond cycle on 7x12 stays trapped at E=52.
    p_start, p_end = verify_phase_cycle(c0, 7, 12, ana_7x12)
    print("PHASE_I_II_CYCLE_7X12_OK repeat_phase=" + str(p_start) + "->" + str(p_end) + " constant_E=52")

    # 5. Full exhaustive BFS of transpose 12x7 (n=12 even, m=7 odd).
    c0_t = transpose_bits(c0, 7, 12)
    res_12x7 = bfs_component(c0_t, 12, 7, 5000)
    assert not res_12x7["truncated"]
    assert res_12x7["count"] == 1092
    assert res_12x7["stable"] == 0 and res_12x7["irrev"] == 0
    assert res_12x7["energies"] == [52] and res_12x7["all_reversible"]
    print("BFS_12X7_OK states=1092 stable=0 irrev=0 energies=[52] reversible=True")

    # 6. Full exhaustive BFS of next family member 9x16 (n=9 odd, m=16 even, 16*C(18,2)=2448).
    c0_9x16 = make_cb_from_b0_delta(9, 16, 0, [0, 0] + [1] * 16)
    res_9x16 = bfs_component(c0_9x16, 9, 16, 5000)
    assert not res_9x16["truncated"]
    assert res_9x16["count"] == 2448
    assert res_9x16["stable"] == 0 and res_9x16["irrev"] == 0
    assert res_9x16["min_act"] == 2 and res_9x16["max_act"] == 4
    assert res_9x16["energies"] == [68] and res_9x16["all_reversible"]
    ana_9x16 = generate_analytic_set(9, 16, 2)
    assert res_9x16["keys"] == ana_9x16
    print("BFS_9X16_OK states=2448 stable=0 irrev=0 energies=[68] reversible=True bijection_exact=True")

    # 7. Full exhaustive BFS of 9x14 (k=4, 14*C(18,4)=42840) and 11x20 (k=2, 20*C(22,2)=4620),
    #    plus direct scan of all local proof tables (40 single-boundary + 3-row separation).
    c0_9x14 = make_cb_from_b0_delta(9, 14, 0, [0, 0, 0, 0] + [1] * 14)
    res_9x14 = bfs_component(c0_9x14, 9, 14, 50000)
    assert not res_9x14["truncated"] and res_9x14["count"] == 42840
    assert res_9x14["stable"] == 0 and res_9x14["irrev"] == 0
    assert res_9x14["min_act"] == 2 and res_9x14["max_act"] == 8
    assert res_9x14["energies"] == [64] and res_9x14["all_reversible"]
    ana_9x14 = generate_analytic_set(9, 14, 4)
    assert res_9x14["keys"] == ana_9x14
    print("BFS_9X14_OK states=42840 stable=0 irrev=0 act_range=[2,8] energies=[64] reversible=True bijection_exact=True")

    c0_11x20 = make_cb_from_b0_delta(11, 20, 0, [0, 0] + [1] * 20)
    res_11x20 = bfs_component(c0_11x20, 11, 20, 10000)
    assert not res_11x20["truncated"] and res_11x20["count"] == 4620
    assert res_11x20["stable"] == 0 and res_11x20["irrev"] == 0
    assert res_11x20["energies"] == [84] and res_11x20["all_reversible"]
    print("BFS_11X20_OK states=4620 stable=0 irrev=0 energies=[84] reversible=True")

    checked_sb = verify_single_boundary_table()
    sep_res = verify_two_boundary_separation()
    print(
        "LOCAL_LEMMAS_OK single_boundary_cases=" + str(checked_sb)
        + " separation_violations=" + str(sep_res)
    )

    # 8. Confirm sharpness: 5x8 (m - n = 3) hits an irreversible cell (v >= 3).
    c0_5x8 = make_cb_from_b0_delta(5, 8, 0, [0, 0] + [1] * 8)
    # Check width-3 diagonal band directly in a short BFS (exits within 200 states).
    res_5x8 = bfs_component(c0_5x8, 5, 8, 200)
    assert res_5x8["irrev"] > 0
    print("SHARPNESS_5X8_EXITS_OK irrev_seen=" + str(res_5x8["irrev"]))

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
