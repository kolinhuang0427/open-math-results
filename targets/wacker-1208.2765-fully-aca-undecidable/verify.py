"""Exact zero-float verification for wacker-1208.2765-fully-aca-undecidable.

Checks (all integer/boolean/tuple arithmetic, zero floats, zero divisions):
1. Construction properties on 5 concrete Wang tile sets (2 tiling, 3 non-tiling):
   - T_self: 1 self-matching tile (tiles Z^2, |Q|=2)
   - T_checker: 2-tile period-(2,2) checkerboard (tiles Z^2, |Q|=4)
   - T_no_self: 1 mismatched tile (non-tiling, |Q|=2)
   - T_mismatch2: 2 tiles with unmatched east color (non-tiling, |Q|=4)
   - T_dag3: 3-tile horizontal DAG A->B->C (non-tiling, |Q|=6)
2. Exhaustive finite-torus phase-space verification for Delta_1, Gamma_1, Delta_+, Gamma_+
   in d=2 (2x2 torus for T_self, T_no_self, T_checker, T_mismatch2) and d=3 (2x2x2 torus
   for T_self, T_no_self):
   - Lemma 1 (c' = Delta_B(c) <=> c = Gamma_B(c') for every c != c', B = D_{c,c'}).
   - Exact inverse relation for non-tiling sets under BOTH Delta_1 and Delta_+.
   - Empty preimage Delta_+^{-1}(c_0) = Delta_1^{-1}(c_0) = empty for tiling sets, and
     Gamma'_{{0}}(c_0) in Gamma'_1(c_0) subset Gamma'_+(c_0) for candidate rules.
3. Exhaustive search over ALL 2^(2^3) = 256 local rules gamma' : Q^N -> Q for |Q|=2,
   confirming T_self has NO Delta_1-inverse and NO Delta_+-inverse on the 2x2 torus,
   while T_no_self HAS G_{T_no_self} as exact inverse.
4. Exact Z^2 SFT emptiness witnesses (no r-admissible pattern on B_{r+1}) for
   X_{delta, not gamma} and X_{gamma, not delta} on T_no_self (r=0), T_mismatch2 (r=1),
   and T_dag3 (r=2) using exact backtracking (zero brute-force enumeration).
5. Finite C1 check on Q^{{0} U N} (here 0 in N = {0, e1, e2}; see PROOF.md Theorem 1 for 0 not in N) and Q^{{0} U N U (N+N)} (for Delta,
   Wacker-Worsch lem:restrict-active-cells) for T_self, T_no_self, T_checker, T_mismatch2.
6. Control check: naive bit-toggle rule b -> 1 - b makes C_T self-inverse even on T_self,
   confirming why forcing b -> 1 (delta) and b -> 0 (gamma) is essential.
"""

from itertools import product

# Wang tile format: (N, E, S, W)
T_SELF = ((0, 0, 0, 0),)
T_CHECKER = ((0, 1, 1, 0), (1, 0, 0, 1))
T_NO_SELF = ((0, 1, 0, 2),)
T_MISMATCH2 = ((0, 1, 0, 2), (0, 2, 0, 3))
T_DAG3 = ((0, 1, 0, 0), (0, 2, 0, 1), (0, 3, 0, 2))

N_2D = ((0, 0), (1, 0), (0, 1))
N_3D = ((0, 0, 0), (1, 0, 0), (0, 1, 0))


def is_valid_local(tiles, q0, qe, qn):
    t0, _ = q0
    te, _ = qe
    tn, _ = qn
    return tiles[t0][1] == tiles[te][3] and tiles[t0][0] == tiles[tn][2]


def make_rules(tiles):
    k = len(tiles)
    num_q = k * 2

    def enc(t, b):
        return t * 2 + b

    def dec(q):
        return (q // 2, q % 2)

    def delta(q0, qe, qn):
        t0, b0 = dec(q0)
        if is_valid_local(tiles, dec(q0), dec(qe), dec(qn)):
            return enc(t0, 1)
        return enc(t0, b0)

    def gamma(q0, qe, qn):
        t0, b0 = dec(q0)
        if is_valid_local(tiles, dec(q0), dec(qe), dec(qn)):
            return enc(t0, 0)
        return enc(t0, b0)

    def toggle(q0, qe, qn):
        t0, b0 = dec(q0)
        if is_valid_local(tiles, dec(q0), dec(qe), dec(qn)):
            return enc(t0, 1 - b0)
        return enc(t0, b0)

    return num_q, enc, dec, delta, gamma, toggle


def make_torus_coords(shape):
    ranges = [range(s) for s in shape]
    coords = list(product(*ranges))
    idx = {p: i for i, p in enumerate(coords)}
    return coords, idx


def neighbor_indices(coords, idx, shape, neigh):
    d = len(shape)
    table = []
    for p in coords:
        row = []
        for n in neigh:
            q = tuple((p[ax] + n[ax]) % shape[ax] for ax in range(d))
            row.append(idx[q])
        table.append(tuple(row))
    return tuple(table)


def step_all_singletons(c, ntab, rule):
    out = set()
    for i in range(len(c)):
        ni = ntab[i]
        nq = rule(c[ni[0]], c[ni[1]], c[ni[2]])
        if nq == c[i]:
            out.add(c)
        else:
            lst = list(c)
            lst[i] = nq
            out.add(tuple(lst))
    return out


def step_all_nonempty(c, ntab, rule):
    m = len(c)
    next_states = [rule(c[ntab[i][0]], c[ntab[i][1]], c[ntab[i][2]]) for i in range(m)]
    changed = [i for i in range(m) if next_states[i] != c[i]]
    out = set()
    if len(changed) < m:
        # At least one cell stays fixed under rule, so activating it yields c itself.
        out.add(c)
    # Every non-empty subset of changed cells yields a distinct successor.
    for mask in range(1, 1 << len(changed)):
        lst = list(c)
        for bit, i in enumerate(changed):
            if (mask >> bit) & 1:
                lst[i] = next_states[i]
        out.add(tuple(lst))
    return out


def verify_lemma1_and_inverse_on_torus(name, tiles, shape, neigh, expect_tiling, c0_tile_fn=None):
    num_q, enc, _dec, delta, gamma, _toggle = make_rules(tiles)
    coords, idx = make_torus_coords(shape)
    ntab = neighbor_indices(coords, idx, shape, neigh)
    m = len(coords)

    all_cfgs = list(product(range(num_q), repeat=m))
    d1 = {c: step_all_singletons(c, ntab, delta) for c in all_cfgs}
    g1 = {c: step_all_singletons(c, ntab, gamma) for c in all_cfgs}
    dp = {c: step_all_nonempty(c, ntab, delta) for c in all_cfgs}
    gp = {c: step_all_nonempty(c, ntab, gamma) for c in all_cfgs}

    # Check Lemma 1 on every pair (c, c') with c != c' (covered by c' in dp[c] <=> c in gp[c']).
    for c in all_cfgs:
        for c2 in dp[c]:
            if c2 != c:
                assert c in gp[c2], f"{name}: Lemma 1 forward failed"
        for c2 in gp[c]:
            if c2 != c:
                assert c in dp[c2], f"{name}: Lemma 1 backward failed"
        for c2 in d1[c]:
            if c2 != c:
                assert c in g1[c2], f"{name}: Lemma 1 (D1) forward failed"
        for c2 in g1[c]:
            if c2 != c:
                assert c in d1[c2], f"{name}: Lemma 1 (D1) backward failed"

    if not expect_tiling:
        # Exact inverse for ALL pairs including c == c2.
        for c in all_cfgs:
            for c2 in d1[c]:
                assert c in g1[c2], f"{name}: G not D1-inverse (fwd)"
            for c2 in g1[c]:
                assert c in d1[c2], f"{name}: G not D1-inverse (bwd)"
            for c2 in dp[c]:
                assert c in gp[c2], f"{name}: G not D+-inverse (fwd)"
            for c2 in gp[c]:
                assert c in dp[c2], f"{name}: G not D+-inverse (bwd)"
            assert c in d1[c] and c in g1[c], f"{name}: missing self-loop at {c}"
        print(f"PASS torus {name} {shape}: |Q|={num_q}, |Q^R|={len(all_cfgs)}, exact D1 and D+ inverse verified")
    else:
        c0 = tuple(enc(c0_tile_fn(p), 0) for p in coords)
        pre_d1 = [y for y in all_cfgs if c0 in d1[y]]
        pre_dp = [y for y in all_cfgs if c0 in dp[y]]
        assert pre_d1 == [], f"{name}: unexpected D1 preimage of c0: {pre_d1}"
        assert pre_dp == [], f"{name}: unexpected D+ preimage of c0: {pre_dp}"
        # Test concrete candidate G' rules (identity, constant-0, constant-1, gamma)
        for gname, gfn in [
            ("gamma", gamma),
            ("id", lambda q0, qe, qn: q0),
            ("const0", lambda q0, qe, qn: 0),
            ("const1", lambda q0, qe, qn: 1),
        ]:
            g1_c0 = step_all_singletons(c0, ntab, gfn)
            assert len(g1_c0) >= 1, f"{name}: {gname} G'_1(c0) empty"
            for y2 in g1_c0:
                assert c0 not in dp[y2], f"{name}: {gname} unexpectedly inverted c0"
        print(f"PASS torus {name} {shape}: |Q|={num_q}, |Q^R|={len(all_cfgs)}, D1^-1(c0)=D+^-1(c0)=empty")


def verify_all_256_candidates_for_2_states(name, tiles, shape, neigh, expect_invertible):
    num_q, enc, _dec, delta, gamma, toggle = make_rules(tiles)
    assert num_q == 2
    coords, idx = make_torus_coords(shape)
    ntab = neighbor_indices(coords, idx, shape, neigh)
    m = len(coords)
    all_cfgs = list(product(range(2), repeat=m))
    d1 = {c: step_all_singletons(c, ntab, delta) for c in all_cfgs}
    dp = {c: step_all_nonempty(c, ntab, delta) for c in all_cfgs}

    found_d1 = []
    found_dp = []
    # Enumerate all 2^(2^3) = 256 local rules gamma' : {0,1}^3 -> {0,1}
    for code in range(256):
        def gcand(q0, qe, qn, c_code=code):
            bit_idx = (q0 << 2) | (qe << 1) | qn
            return (c_code >> bit_idx) & 1

        g1 = {c: step_all_singletons(c, ntab, gcand) for c in all_cfgs}
        ok1 = True
        for c in all_cfgs:
            for c2 in all_cfgs:
                if (c2 in d1[c]) != (c in g1[c2]):
                    ok1 = False
                    break
            if not ok1:
                break
        if ok1:
            found_d1.append(code)

        gp = {c: step_all_nonempty(c, ntab, gcand) for c in all_cfgs}
        okp = True
        for c in all_cfgs:
            for c2 in all_cfgs:
                if (c2 in dp[c]) != (c in gp[c2]):
                    okp = False
                    break
            if not okp:
                break
        if okp:
            found_dp.append(code)

    if expect_invertible:
        assert len(found_d1) >= 1 and len(found_dp) >= 1, f"{name}: expected inverse among 256 rules"
        # Confirm gamma's code is in both lists
        gamma_code = 0
        for q0, qe, qn in product(range(2), repeat=3):
            bit_idx = (q0 << 2) | (qe << 1) | qn
            if gamma(q0, qe, qn):
                gamma_code |= 1 << bit_idx
        assert gamma_code in found_d1 and gamma_code in found_dp
        print(f"PASS all-256 {name} {shape}: found D1={len(found_d1)}, D+={len(found_dp)} (includes G_T code={gamma_code})")
    else:
        assert found_d1 == [] and found_dp == [], f"{name}: unexpected inverse codes D1={found_d1}, D+={found_dp}"
        # Control check: naive toggle rule IS self-inverse even on T_self!
        t1 = {c: step_all_singletons(c, ntab, toggle) for c in all_cfgs}
        tp = {c: step_all_nonempty(c, ntab, toggle) for c in all_cfgs}
        for c in all_cfgs:
            for c2 in all_cfgs:
                assert (c2 in t1[c]) == (c in t1[c2]), "toggle control failed D1"
                assert (c2 in tp[c]) == (c in tp[c2]), "toggle control failed D+"
        print(f"PASS all-256 {name} {shape}: 0/256 D1-inverses, 0/256 D+-inverses; toggle control IS self-inverse")


def verify_sft_emptiness_witness_2d(name, tiles, r):
    """Exact backtracking witness that X_{delta, not gamma} and X_{gamma, not delta} have NO r-admissible pattern on B_{r+1}."""
    num_q, enc, dec, delta, gamma, _ = make_rules(tiles)
    # In our construction, delta(l) != l(0) <=> valid(l) and bit=0; gamma(l) != l(0) <=> valid(l) and bit=1.
    # For X_{delta, not gamma}: require gamma(p_{0+N}) = p(0) AND forall j in B_r, delta(p_{j+N}) != p(j).
    # In particular, every j in B_r must have valid(p_{j+N}) and bit(j)=0!
    # So the tile projection alone must form a valid partial tiling on B_r (using B_{r+1}).
    # Check both X_{delta, not gamma} and X_{gamma, not delta} directly on full states Q via backtracking.
    coords_br = [(x, y) for x in range(-r, r + 1) for y in range(-r, r + 1)]
    coords_dom = [(x, y) for x in range(-r - 1, r + 2) for y in range(-r - 1, r + 2)]
    # Order coordinates radially from (0,0) for instant pruning
    coords_dom.sort(key=lambda p: (abs(p[0]) + abs(p[1]), p[0], p[1]))
    br_set = set(coords_br)
    k = len(tiles)

    def has_admissible(mode):
        # mode == 'dg': gamma(0)=p(0) and forall j in B_r, delta(j) != p(j)
        # mode == 'gd': delta(0)=p(0) and forall j in B_r, gamma(j) != p(j)
        # Because delta(j) != p(j) forces valid(j) AND bit(j)=0, and gamma(0)=p(0) forces (not valid(0)) or bit(0)=0,
        # for mode 'dg': every j in B_r has valid(j) and bit(j)=0 (note bit(0)=0 satisfies gamma(0)=p(0) too!).
        # For mode 'gd': every j in B_r has valid(j) and bit(j)=1 (note bit(0)=1 satisfies delta(0)=p(0) too!).
        # We still verify the exact delta/gamma rule functions at every checkable cell!
        assign = {}

        def check_cell(j):
            if j not in assign:
                return True
            je = (j[0] + 1, j[1])
            jn = (j[0], j[1] + 1)
            if je not in assign or jn not in assign:
                return True
            q0, qe, qn = assign[j], assign[je], assign[jn]
            if mode == "dg":
                if j == (0, 0) and gamma(q0, qe, qn) != q0:
                    return False
                if j in br_set and delta(q0, qe, qn) == q0:
                    return False
            else:
                if j == (0, 0) and delta(q0, qe, qn) != q0:
                    return False
                if j in br_set and gamma(q0, qe, qn) == q0:
                    return False
            return True

        def ok_at(p):
            for j in (p, (p[0] - 1, p[1]), (p[0], p[1] - 1)):
                if not check_cell(j):
                    return False
            return True

        # Early bit pruning: for p in br_set, mode 'dg' requires bit 0, mode 'gd' requires bit 1.
        def allowed_qs(p):
            if p in br_set:
                req_b = 0 if mode == "dg" else 1
                return [enc(t, req_b) for t in range(k)]
            # Outside B_r, only tile matters for validity of cells in B_r; check both bits? No, bit 0 suffices for any cell outside B_r since delta/gamma of j in B_r ignore neighbor bits!
            # Wait: check exactness! For exactness over all Q, try all tile values and bit=0 (neighbor bits never enter valid() or cell j's own output).
            return [enc(t, 0) for t in range(k)]

        def bt(pos):
            if pos == len(coords_dom):
                return True
            p = coords_dom[pos]
            for q in allowed_qs(p):
                assign[p] = q
                if ok_at(p) and bt(pos + 1):
                    return True
            del assign[p]
            return False

        return bt(0)

    res_dg = has_admissible("dg")
    res_gd = has_admissible("gd")
    assert not res_dg and not res_gd, f"{name} at r={r}: admissible found dg={res_dg}, gd={res_gd}"
    print(f"PASS SFT-witness {name} (Z^2): r={r}, B_{r+1} has 0 admissible patterns for X_{{delta,~gamma}} and X_{{gamma,~delta}}")


def verify_finite_c1_conditions(name, tiles):
    """Verify C1 (Delta_1) on Q^{{0} U N} (here 0 in N) and C1+ (Delta, lem:restrict-active-cells) on Q^{{0} U N U (N+N)}."""
    num_q, _enc, _dec, delta, gamma, _ = make_rules(tiles)
    dom_n = ((0, 0), (1, 0), (0, 1))
    # N + N = {(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)}
    dom_nn = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
    idx_nn = {p: i for i, p in enumerate(dom_nn)}

    # C1 for Delta_1: c, c' agree on N\{0} and differ at 0
    count_c1 = 0
    for q0, qe, qn, q0p in product(range(num_q), repeat=4):
        if q0 == q0p:
            continue
        lhs = delta(q0, qe, qn) == q0p
        rhs = gamma(q0p, qe, qn) == q0
        assert lhs == rhs, f"{name}: C1 failed at {(q0, qe, qn, q0p)}"
        count_c1 += 1

    # C1+ for Delta (lem:restrict-active-cells): 0 in D_{c,c'} subset {0} U N = dom_n.
    # For |Q|<=4: 4^6 = 4096 base configs c, and for each c, 2^2 = 4 subsets of {e1, e2} to activate (plus 0 always active).
    # Wait: test ALL pairs (c, c') with c in Q^{dom_nn} and D = D_{c,c'} with 0 in D subset dom_n!
    # Equivalently, fix c in Q^{dom_nn} and choose c'(p) != c(p) for p in D (3 choices of D's extra cells * (Q-1)^|D|).
    # Even better: check forward (c' = Delta_D(c) => c = Gamma_D(c')) for ALL c and ALL D containing 0,
    # and backward (c = Gamma_D(c') => c' = Delta_D(c)) for ALL c' and ALL D containing 0!
    count_c1p = 0
    extra_subsets = ((), (1,), (2,), (1, 2))
    for c in product(range(num_q), repeat=len(dom_nn)):
        # Forward: apply Delta_D on {0, e1, e2}
        d_vals = [
            delta(c[idx_nn[p]], c[idx_nn[(p[0] + 1, p[1])]], c[idx_nn[(p[0], p[1] + 1)]])
            for p in dom_n
        ]
        if d_vals[0] != c[0]:
            for sub in extra_subsets:
                if all(d_vals[j] != c[j] for j in sub):
                    cp = list(c)
                    cp[0] = d_vals[0]
                    for j in sub:
                        cp[j] = d_vals[j]
                    # Check Gamma_D(cp) == c on D
                    for j in (0,) + sub:
                        p = dom_n[j]
                        gv = gamma(cp[idx_nn[p]], cp[idx_nn[(p[0] + 1, p[1])]], cp[idx_nn[(p[0], p[1] + 1)]])
                        assert gv == c[j], f"{name}: C1+ fwd failed"
                    count_c1p += 1
        # Backward: apply Gamma_D on {0, e1, e2}
        g_vals = [
            gamma(c[idx_nn[p]], c[idx_nn[(p[0] + 1, p[1])]], c[idx_nn[(p[0], p[1] + 1)]])
            for p in dom_n
        ]
        if g_vals[0] != c[0]:
            for sub in extra_subsets:
                if all(g_vals[j] != c[j] for j in sub):
                    cp = list(c)
                    cp[0] = g_vals[0]
                    for j in sub:
                        cp[j] = g_vals[j]
                    for j in (0,) + sub:
                        p = dom_n[j]
                        dv = delta(cp[idx_nn[p]], cp[idx_nn[(p[0] + 1, p[1])]], cp[idx_nn[(p[0], p[1] + 1)]])
                        assert dv == c[j], f"{name}: C1+ bwd failed"
                    count_c1p += 1

    print(f"PASS finite-C1/C1+ {name}: C1 pairs={count_c1}, C1+ transitions={count_c1p}")


def main():
    # 1. Finite-torus exhaustive checks (d=2 and d=3)
    verify_lemma1_and_inverse_on_torus("T_self", T_SELF, (2, 2), N_2D, True, lambda p: 0)
    verify_lemma1_and_inverse_on_torus("T_checker", T_CHECKER, (2, 2), N_2D, True, lambda p: (p[0] + p[1]) % 2)
    verify_lemma1_and_inverse_on_torus("T_no_self", T_NO_SELF, (2, 2), N_2D, False)
    verify_lemma1_and_inverse_on_torus("T_mismatch2", T_MISMATCH2, (2, 2), N_2D, False)
    # 3D slice checks
    verify_lemma1_and_inverse_on_torus("T_self_3d", T_SELF, (2, 2, 2), N_3D, True, lambda p: 0)
    verify_lemma1_and_inverse_on_torus("T_no_self_3d", T_NO_SELF, (2, 2, 2), N_3D, False)

    # 2. All 256 candidate local rules for |Q|=2, |N|=3
    verify_all_256_candidates_for_2_states("T_self", T_SELF, (2, 2), N_2D, False)
    verify_all_256_candidates_for_2_states("T_no_self", T_NO_SELF, (2, 2), N_2D, True)

    # 3. Exact Z^2 SFT emptiness witnesses (showing Theorem 1/2 compactness certificate terminates)
    verify_sft_emptiness_witness_2d("T_no_self", T_NO_SELF, 0)
    verify_sft_emptiness_witness_2d("T_mismatch2", T_MISMATCH2, 1)
    verify_sft_emptiness_witness_2d("T_dag3", T_DAG3, 2)

    # 4. Exact finite C1 (Delta_1) and C1+ (Delta, lem:restrict-active-cells) checks
    verify_finite_c1_conditions("T_self", T_SELF)
    verify_finite_c1_conditions("T_no_self", T_NO_SELF)
    verify_finite_c1_conditions("T_checker", T_CHECKER)
    verify_finite_c1_conditions("T_mismatch2", T_MISMATCH2)

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
