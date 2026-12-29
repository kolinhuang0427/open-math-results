"""Pure-stdlib, zero-float, zero-div, zero-mod, zero-bitop verification for
targets/dey-1504.08248-stv-frugal-bribery/PROOF.md.
"""

import ast
import itertools


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    forbidden_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
        ast.Invert,
    )
    bad_names = ("float", "complex")
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, forbidden_ops):
            raise AssertionError("Forbidden operator: " + type(node).__name__)
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in bad_names:
                raise AssertionError("Forbidden numeric constant")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("Forbidden name: " + node.id)
    return count


def compute_params(n, m):
    assert n >= 2 and m >= 2
    ell = n + 11
    h = ell + 1
    threshold = 2 * m * (h + 1) + 20 * ell + 20
    t = 1
    pow2_t = 2
    while 7 * pow2_t < threshold:
        t += 1
        pow2_t = pow2_t + pow2_t
    pow2_t1 = pow2_t + pow2_t
    a = 7 * pow2_t + 10 * ell
    s_c = a + 10 * ell
    s_k = s_c + h
    # Verify all strict inequalities (1)-(8) from PROOF.md Step 1
    assert a >= 2 * m * (h + 1) + 30 * ell + 20
    assert a > 32 * ell  # also covers Step 3 w = 2A - 20*ell + 2 > S_k + ell - 1
    assert 7 * pow2_t == a - 10 * ell
    assert 7 * pow2_t1 == a + a - 20 * ell
    assert s_c + ell < s_k
    assert s_c + h + 1 > s_k
    assert a + a - m * (h + 1) > s_k + ell
    assert s_c + 3 * (h + 1) < a + a
    assert s_k + s_c > a + a - 19 * ell + 1
    assert s_k + s_c > a + a + ell
    assert a + a - 20 * ell + 12 > s_k
    assert (a + a - 20 * ell + 12) + s_k > a + a + ell
    assert 7 * pow2_t < 4 * m * (h + 1) + 40 * ell + 40
    return {
        "n": n,
        "m": m,
        "ell": ell,
        "h": h,
        "t": t,
        "pow2_t": pow2_t,
        "pow2_t1": pow2_t1,
        "a": a,
        "s_c": s_c,
        "s_k": s_k,
    }


def make_ballot(prefix, all_cands):
    seen = set(prefix)
    tail = [c for c in all_cands if c not in seen]
    return prefix + tail


def build_stv_instance(n, clauses):
    """Build unweighted STV-Frugal-bribery instance from 3-SAT clauses.
    Literal encoding: positive x_i = (i), negative ~x_i = -(i), 1 <= i <= n.
    """
    m = len(clauses)
    params = compute_params(n, m)
    ell = params["ell"]
    h = params["h"]
    t = params["t"]
    a = params["a"]
    s_c = params["s_c"]
    s_k = params["s_k"]

    # Candidates as integer IDs
    # 0..2n-1: literals (2*i = x_{i+1}, 2*i+1 = ~x_{i+1})
    # next m: c_0..c_{m-1}
    # next t: u_0..u_{t-1}
    # last 4: w, z, k, p
    def lit_id(lit):
        if lit > 0:
            i = lit - 1
            return i + i
        i = (-lit) - 1
        return i + i + 1

    def neg_id(lid):
        half = 0
        while half + half + 1 < lid:
            half += 1
        if half + half == lid:
            return lid + 1
        return lid - 1

    base_c = n + n
    base_u = base_c + m
    cand_w = base_u + t
    cand_z = cand_w + 1
    cand_k = cand_w + 2
    cand_p = cand_w + 3
    num_cands = cand_w + 4
    all_cands = list(range(num_cands))

    # Map each literal to clauses containing it
    lit_clauses = {lid: [] for lid in range(base_c)}
    for j, cl in enumerate(clauses):
        assert len(cl) == 3
        lids = [lit_id(lit) for lit in cl]
        assert len(set(lids)) == 3
        for lid in lids:
            lit_clauses[lid].append(base_c + j)

    # Compact weighted-ballot representation preserves exact unweighted multiset
    # semantics while running raw ballot-transfer STV simulation quickly.
    t_groups = []
    t_groups.append((8, make_ballot([cand_w, cand_p], all_cands)))
    t_groups.append((7, make_ballot([cand_z, cand_w, cand_p], all_cands)))
    weight_u = 14
    for r in range(t):
        t_groups.append((weight_u, make_ballot([base_u + r, cand_w, cand_p], all_cands)))
        weight_u = weight_u + weight_u
    t_groups.append((s_k, make_ballot([cand_k, cand_w, cand_p], all_cands)))
    for j in range(m):
        t_groups.append((s_c, make_ballot([base_c + j, cand_w, cand_k, cand_p], all_cands)))
    for lid in range(base_c):
        used = 0
        for cid in lit_clauses[lid]:
            t_groups.append((h + 1, make_ballot([lid, cand_w, cid, cand_k, cand_p], all_cands)))
            used += h + 1
        rem = a - used
        assert rem > 0
        mate = neg_id(lid)
        t_groups.append((rem, make_ballot([lid, cand_w, mate, cand_k, cand_p], all_cands)))

    m_groups = []
    m_groups.append((1, make_ballot([cand_p, cand_w, cand_k], all_cands)))
    m_groups.append((ell - 1, make_ballot([cand_k, cand_p, cand_w], all_cands)))

    # Validate exact ballot permutations and vulnerability conditions
    for wt, ballot in t_groups:
        assert wt > 0 and len(ballot) == num_cands and len(set(ballot)) == num_cands
        assert ballot.index(cand_w) < ballot.index(cand_p)
    m_total = 0
    for wt, ballot in m_groups:
        assert wt > 0 and len(ballot) == num_cands and len(set(ballot)) == num_cands
        assert ballot.index(cand_p) < ballot.index(cand_w)
        m_total += wt
    assert m_total == ell

    return {
        "params": params,
        "num_cands": num_cands,
        "all_cands": all_cands,
        "t_groups": t_groups,
        "m_groups": m_groups,
        "base_c": base_c,
        "base_u": base_u,
        "cand_w": cand_w,
        "cand_z": cand_z,
        "cand_k": cand_k,
        "cand_p": cand_p,
        "lit_id": lit_id,
    }


def run_stv(num_cands, vote_groups, tie_order, check_unique_for=None):
    """Exact STV simulation on full ballot preference orders.
    tie_order lists candidates from highest survival priority (kept on tie)
    to lowest (eliminated first on tie).
    """
    alive = [True] * num_cands
    alive_count = num_cands
    tie_rank = [0] * num_cands
    for r, c in enumerate(tie_order):
        tie_rank[c] = r
    # Track pointer into each ballot for O(total_ballot_groups * num_cands) exact simulation
    ptrs = [0] * len(vote_groups)
    elim_order = []
    while alive_count > 1:
        scores = [0] * num_cands
        for g_idx, (wt, ballot) in enumerate(vote_groups):
            ptr = ptrs[g_idx]
            while not alive[ballot[ptr]]:
                ptr += 1
            ptrs[g_idx] = ptr
            scores[ballot[ptr]] += wt
        min_score = None
        for c in range(num_cands):
            if alive[c]:
                if min_score is None or scores[c] < min_score:
                    min_score = scores[c]
        tied = [c for c in range(num_cands) if alive[c] and scores[c] == min_score]
        if check_unique_for is not None and check_unique_for in tied:
            if len(tied) > 1:
                raise AssertionError("Tie involved protected candidate")
        # Eliminate lowest survival priority (largest tie_rank)
        victim = tied[0]
        for c in tied[1:]:
            if tie_rank[c] > tie_rank[victim]:
                victim = c
        alive[victim] = False
        alive_count -= 1
        elim_order.append((victim, min_score, list(tied)))
    winner = None
    for c in range(num_cands):
        if alive[c]:
            winner = c
    return winner, elim_order


def solve_3sat_bruteforce(n, clauses):
    for bits in itertools.product((False, True), repeat=n):
        ok = True
        for cl in clauses:
            sat = False
            for lit in cl:
                if lit > 0 and bits[lit - 1]:
                    sat = True
                    break
                if lit < 0 and not bits[(-lit) - 1]:
                    sat = True
                    break
            if not sat:
                ok = False
                break
        if ok:
            return bits
    return None


def make_sat_bribe(inst, assign):
    n = inst["params"]["n"]
    all_cands = inst["all_cands"]
    cand_z = inst["cand_z"]
    cand_p = inst["cand_p"]
    lit_id = inst["lit_id"]
    m_prime = [
        (2, make_ballot([cand_z, cand_p], all_cands)),
        (9, make_ballot([cand_p], all_cands)),
    ]
    for i in range(n):
        # e_i is TRUE literal (eliminated), s_i is FALSE literal (gets +1 vote)
        s_lit = -(i + 1) if assign[i] else (i + 1)
        m_prime.append((1, make_ballot([lit_id(s_lit), cand_p], all_cands)))
    return m_prime


def verify_inequalities_grid():
    count = 0
    for n in (2, 3, 5, 10, 25, 50):
        for m in (2, 4, 10, 50, 200):
            compute_params(n, m)
            count += 1
    return count


def verify_sat_and_unsat():
    formulas = [
        # (n, clauses, expected_sat)
        # SAT 1: n=2, m=2
        (2, [(1, 2, -1), (-1, 2, -2)], True),  # skip tautology test separately below
        # SAT 2: n=2, m=2 (non-tautological: need distinct vars if possible, wait: with n=2 max 3-clause repeats var)
        # So test n=3, m=2..8!
        (3, [(1, 2, 3), (-1, -2, -3)], True),
        (3, [(1, 2, 3), (-1, 2, 3), (1, -2, 3), (-1, -2, -3)], True),
        # UNSAT: all 8 clauses on 3 variables
        (
            3,
            [
                (1, 2, 3),
                (1, 2, -3),
                (1, -2, 3),
                (1, -2, -3),
                (-1, 2, 3),
                (-1, 2, -3),
                (-1, -2, 3),
                (-1, -2, -3),
            ],
            False,
        ),
        # UNSAT: 7 clauses? Wait, 7 is SAT (missing 1); test 8 with extra clause order
        (
            3,
            [
                (-1, -2, -3),
                (1, -2, 3),
                (-1, 2, 3),
                (1, 2, -3),
                (1, 2, 3),
                (-1, -2, 3),
                (1, -2, -3),
                (-1, 2, -3),
            ],
            False,
        ),
        # SAT: tight 7-clause 3-SAT (unique satisfying assignment: T, T, T!)
        (
            3,
            [
                (1, 2, 3),
                (1, 2, -3),
                (1, -2, 3),
                (1, -2, -3),
                (-1, 2, 3),
                (-1, 2, -3),
                (-1, -2, 3),
            ],
            True,
        ),
    ]
    # Remove the placeholder tautology entry (first item)
    formulas = formulas[1:]

    checked_sat = 0
    checked_adv = 0
    for n, clauses, expected_sat in formulas:
        assign = solve_3sat_bruteforce(n, clauses)
        assert (assign is not None) == expected_sat
        inst = build_stv_instance(n, clauses)
        nc = inst["num_cands"]
        cw = inst["cand_w"]
        cz = inst["cand_z"]
        ck = inst["cand_k"]
        cp = inst["cand_p"]
        all_cands = inst["all_cands"]

        # 3 distinct tie-breaking orders: p worst, p best, reverse order
        tie_orders = [
            [c for c in all_cands if c != cp] + [cp],
            [cp] + [c for c in all_cands if c != cp],
            list(reversed(all_cands)),
        ]

        # 1. Verify E = T + M has strict unique winner w under all tie orders
        e_votes = inst["t_groups"] + inst["m_groups"]
        for to in tie_orders:
            win, _ = run_stv(nc, e_votes, to, check_unique_for=cw)
            assert win == cw

        if expected_sat:
            # 2. Verify forward direction under all tie orders (and check k dies strictly before p)
            m_sat = make_sat_bribe(inst, assign)
            for to in tie_orders:
                win, elim = run_stv(nc, inst["t_groups"] + m_sat, to, check_unique_for=cp)
                assert win == cp
                elim_seq = [c for c, _, _ in elim]
                assert elim_seq.index(cw) == 0
                assert elim_seq.index(cz) == 1
                assert ck in elim_seq
                # Confirm k was strictly uniquely eliminated (len(tied) == 1)
                for c, _, tied in elim:
                    if c == ck:
                        assert len(tied) == 1
                checked_sat += 1
        else:
            # 3. Verify comprehensive adversarial M' attacks all fail on UNSAT formulas!
            ell = inst["params"]["ell"]
            attacks = []
            # All 2^n truth-assignment bribes
            for bits in itertools.product((False, True), repeat=n):
                attacks.append(make_sat_bribe(inst, bits))
            # Variant: 0 votes on z, all 11 on p, plus truth assignments
            for bits in itertools.product((False, True), repeat=n):
                prof = [(11, make_ballot([cp], all_cands))]
                for i in range(n):
                    s_lit = -(i + 1) if bits[i] else (i + 1)
                    prof.append((1, make_ballot([inst["lit_id"](s_lit), cp], all_cands)))
                attacks.append(prof)
            # Variant: dump all ell votes on single candidate (each c_j, k, z, w, p, u_r, literal)
            for target in all_cands:
                attacks.append([(ell, make_ballot([target, cp], all_cands))])
            # Variant: rescue w/z minimally and dump all n remaining votes on each clause c_j
            for j in range(len(clauses)):
                cid = inst["base_c"] + j
                attacks.append([
                    (2, make_ballot([cz, cp], all_cands)),
                    (9, make_ballot([cp], all_cands)),
                    (n, make_ballot([cid, cp], all_cands)),
                ])
                # Also try saving 1 vote on p (4 on p? no, 8+1=9 -> 0 saved; try 2 on z, 9 on p, n on c_j with z>c_j)
                attacks.append([
                    (2, make_ballot([cz, cid, cp], all_cands)),
                    (9, make_ballot([cp, cid], all_cands)),
                    (n, make_ballot([cid, cp], all_cands)),
                ])
            # Variant: rescue z minimally, put all n votes on k
            attacks.append([
                (2, make_ballot([cz, cp], all_cands)),
                (9, make_ballot([cp], all_cands)),
                (n, make_ballot([ck, cp], all_cands)),
            ])
            # Variant: rescue z minimally, put all n votes on p
            attacks.append([
                (2, make_ballot([cz, cp], all_cands)),
                (9 + n, make_ballot([cp], all_cands)),
            ])
            # Variant: rescue z minimally, put all n votes on u_0 / u_{t-1}
            attacks.append([
                (2, make_ballot([cz, cp], all_cands)),
                (9, make_ballot([cp], all_cands)),
                (n, make_ballot([inst["base_u"], cp], all_cands)),
            ])
            attacks.append([
                (2, make_ballot([cz, cp], all_cands)),
                (9, make_ballot([cp], all_cands)),
                (n, make_ballot([inst["base_u"] + inst["params"]["t"] - 1, cp], all_cands)),
            ])
            # Variant: 0 on z, 16 on p? (ell = 14 < 16, impossible; test 0 on z, ell on p)
            # Already in single-candidate dump above.
            # Variant: 1 on z, 9 on p, n+1 on c_0 (testing tie-break w vs z!)
            attacks.append([
                (1, make_ballot([cz, cp], all_cands)),
                (9, make_ballot([cp], all_cands)),
                (n + 1, make_ballot([inst["base_c"], cp], all_cands)),
            ])
            # Variant: 2 on z, 9 on p, put 2 on x_1 and 1 on ~x_1 (trying to block both!)
            attacks.append([
                (2, make_ballot([cz, cp], all_cands)),
                (9, make_ballot([cp], all_cands)),
                (2, make_ballot([0, cp], all_cands)),
                (1, make_ballot([1, cp], all_cands)),
            ])

            for prof in attacks:
                total = sum(wt for wt, _ in prof)
                assert total == ell
                for to in tie_orders:
                    win, _ = run_stv(nc, inst["t_groups"] + prof, to)
                    assert win != cp
                    checked_adv += 1

    return checked_sat, checked_adv


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    grid = verify_inequalities_grid()
    print("INEQUALITIES_GRID_OK cases=" + str(grid))

    sat_ok, adv_ok = verify_sat_and_unsat()
    print("STV_REDUCTION_OK sat_checks=" + str(sat_ok) + " adv_checks=" + str(adv_ok))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
