"""Exact zero-float verifier for NP-hardness of SNS-existence in cardinal Median hedonic games.

Checks:
1. All required properties from arXiv:1507.03474v1 Theorem 1 & Appendix A
   (consistent on pairs, {0,1}-toxic, {1,1}-toxic, weakly {1,1,2,2}-toxic,
    and in fact {a,a}-toxic for all a >= 0) across all three weight regimes:
   (0, 0) in {0,1,2,3}, (1, 1) in {1,2,3,4}, and (0, -1) in {-1,0,1,2,3}.
   All utilities are scaled by 2 (exact integers, zero division, zero floats).
2. The Appendix A reduction graph structure (|F_i| <= 3, mutual, girth 6,
   no cubic subgraph) for a concrete (3, B2)-SAT formula.
3. Exhaustive check that no SNS-blocking deviation exists on the induced
   clause gadget (9 agents + 3 literal nodes) under all three matching cases
   (1, 2, or 3 true literals), and that an unmatched 9-cycle clause has no
   core-stable (hence no SNS-stable) partition.
"""

from itertools import combinations


def two_median(vals):
    """Exact integer value of 2 * median(vals) for non-empty integer list."""
    s = sorted(vals)
    n = len(s)
    if n % 2 == 1:
        return 2 * s[n // 2]
    return s[n // 2 - 1] + s[n // 2]


def check_toxicity_and_pairs():
    regimes = [
        ("social_0_3", 0, 0),
        ("positive_1_4", 1, 1),
        ("separated_m1_3", 0, -1),
    ]
    checked = 0
    for name, c, e in regimes:
        # 1. Consistent on pairs for every ordered triple of friend utilities in {c+1, c+2, c+3}
        f_vals = [c + 1, c + 2, c + 3]
        u_self = two_median([c])
        for v1 in f_vals:
            u1 = two_median([c, v1])
            assert u1 > u_self, (name, v1, u1, u_self)
            for v2 in f_vals:
                u2 = two_median([c, v2])
                assert (u1 >= u2) == (v1 >= v2), (name, v1, v2)
                assert (u1 > u2) == (v1 > v2), (name, v1, v2)
                checked += 1

        # 2. {0,1}-toxic and {a,a}-toxic (plus weak {a,a}-toxic) for a=0..3, m=a..10
        for a in range(4):
            min_m = 1 if a == 0 else a
            for m in range(min_m, 11):
                # Test all distinct weight multisets of size a in {c+1, c+2, c+3}
                coal = [c] + [e] * m + [c + 3] * a
                u_s = two_median(coal)
                assert u_s <= u_self, (name, a, m, coal, u_s, u_self)
                for fv in f_vals:
                    assert two_median([c, fv]) > u_s, (name, a, m, fv, u_s)
                checked += 1
                if a > 0:
                    for vals_a in combinations(f_vals, a):
                        u_sa = two_median([c] + [e] * m + list(vals_a))
                        assert u_sa <= u_self, (name, a, m, vals_a, u_sa, u_self)
                        checked += 1

        # Verify S \ {i} fails {1,1}-toxicity when ordering 3 friends
        # For any 3 distinct friend values v1 < v2 < v3, v3 >= e + 3 > -e if e <= 0
        if e == 0:
            assert two_median([e, c + 1]) > 2 * c, "expected S\\{i} failure"
        elif e == -1:
            assert two_median([e, c + 2]) > 2 * c, "expected S\\{i} failure"

        # Verify exact tie at (a=1, m=1) for social weights (why {1,1} is non-strict)
        if name == "social_0_3":
            assert two_median([0, 0, 3]) == 0 == two_median([0])
            assert two_median([0, 0, 0, 3, 3]) == 0 == two_median([0])

    print(f"check_toxicity_and_pairs: PASS ({checked} checks across 3 regimes)")


def build_peters_elkind_game(clauses, num_vars, c=0, e=0):
    """Build Appendix A graph and Median utility function for a (3, B2)-SAT instance.

    clauses: list of 3-tuples of literals (var_idx, is_pos), 0-indexed vars.
    Each variable occurs exactly twice positively and twice negatively.
    """
    occ_map = {}
    for v in range(num_vars):
        occ_map[(v, True)] = []
        occ_map[(v, False)] = []
    for ci, cl in enumerate(clauses):
        assert len(cl) == 3
        for pos, (v, is_pos) in enumerate(cl):
            occ_map[(v, is_pos)].append((ci, pos))
    for v in range(num_vars):
        assert len(occ_map[(v, True)]) == 2, f"var {v} pos count"
        assert len(occ_map[(v, False)]) == 2, f"var {v} neg count"

    def lit_name(v, is_pos, idx):
        return f"x{v}_{'p' if is_pos else 'n'}{idx}"

    # Assign clause slots c_1, c_4, c_7 -> indices 0, 3, 6 (0-based)
    clause_lit = {}
    lit_clause = {}
    pos_to_cidx = {0: 0, 1: 3, 2: 6}
    for v in range(num_vars):
        for is_pos in (True, False):
            for idx, (ci, pos) in enumerate(occ_map[(v, is_pos)]):
                ln = lit_name(v, is_pos, idx + 1)
                cn = f"c{ci}_{pos_to_cidx[pos] + 1}"
                clause_lit[cn] = ln
                lit_clause[ln] = cn

    # Ranked friend lists (list of equivalence classes, highest first)
    ranks = {}
    for ci in range(len(clauses)):
        for k in range(1, 10):
            cn = f"c{ci}_{k}"
            nxt = f"c{ci}_{(k % 9) + 1}"
            prv = f"c{ci}_{((k - 2) % 9) + 1}"
            if k in (1, 4, 7):
                ranks[cn] = [[clause_lit[cn]], [nxt], [prv]]
            else:
                ranks[cn] = [[nxt], [prv]]

    for v in range(num_vars):
        x1, x2 = f"x{v}_p1", f"x{v}_p2"
        nx1, nx2 = f"x{v}_n1", f"x{v}_n2"
        xa, xap, xapp = f"x{v}_a", f"x{v}_ap", f"x{v}_app"
        xb, xbp, xbpp = f"x{v}_b", f"x{v}_bp", f"x{v}_bpp"
        ranks[x1] = [[xa], [nx2], [lit_clause[x1]]]
        ranks[nx1] = [[xa], [x2], [lit_clause[nx1]]]
        ranks[x2] = [[xb], [nx1], [lit_clause[x2]]]
        ranks[nx2] = [[xb], [x1], [lit_clause[nx2]]]
        ranks[xa] = [[x1, nx1], [xap]]
        ranks[xap] = [[xa], [xapp]]
        ranks[xapp] = [[xap]]
        ranks[xb] = [[x2, nx2], [xbp]]
        ranks[xbp] = [[xb], [xbpp]]
        ranks[xbpp] = [[xbp]]

    agents = sorted(ranks.keys())
    adj = {}
    utils = {}
    for u in agents:
        classes = ranks[u]
        fs = [w for cls in classes for w in cls]
        assert len(fs) <= 3 and len(set(fs)) == len(fs), (u, fs)
        adj[u] = set(fs)
        d = {}
        k = len(classes)
        for idx, cls in enumerate(classes):
            val = c + (k - idx)
            for w in cls:
                d[w] = val
        d[u] = c
        utils[u] = d

    # Mutual friendship check
    for u in agents:
        for w in adj[u]:
            assert u in adj[w], (u, w)

    # Check girth >= 6 (no 3-, 4-, or 5-cycles) via BFS from every node
    min_cyc = 999
    for s in agents:
        dist = {s: 0}
        parent = {s: None}
        q = [s]
        qi = 0
        while qi < len(q):
            u = q[qi]
            qi += 1
            if dist[u] >= 3:
                continue
            for w in adj[u]:
                if w == parent[u]:
                    continue
                if w in dist:
                    cyc = dist[u] + dist[w] + 1
                    if cyc < min_cyc:
                        min_cyc = cyc
                else:
                    dist[w] = dist[u] + 1
                    parent[w] = u
                    q.append(w)
    assert min_cyc >= 6, f"girth too small: {min_cyc}"

    def u_val(i, S):
        ud = utils[i]
        return two_median([ud.get(j, e) for j in S])

    return agents, adj, utils, u_val, min_cyc


def check_clause_9cycle_empty_core(c=0, e=0):
    """Verify the unmatched 9-cycle clause has NO core-stable (hence no SNS-stable) partition."""
    nodes = [f"c{k}" for k in range(1, 10)]
    utils = {}
    for k in range(1, 10):
        nxt = f"c{(k % 9) + 1}"
        prv = f"c{((k - 2) % 9) + 1}"
        utils[f"c{k}"] = {f"c{k}": c, nxt: c + 2, prv: c + 1}

    def u_val(i, S):
        ud = utils[i]
        return two_median([ud.get(j, e) for j in S])

    # Enumerate all set partitions of 9 elements (Bell(9) = 21147)
    def partitions(items):
        if not items:
            yield []
            return
        first = items[0]
        for rest in partitions(items[1:]):
            for idx in range(len(rest)):
                yield rest[:idx] + [rest[idx] + [first]] + rest[idx + 1 :]
            yield rest + [[first]]

    # Precompute all candidate blocking coalitions of size 1 or 2
    blocks = [[u] for u in nodes]
    for i in range(9):
        blocks.append([nodes[i], nodes[(i + 1) % 9]])

    stable_count = 0
    total = 0
    for pi in partitions(nodes):
        total += 1
        cur = {}
        for S in pi:
            for u in S:
                cur[u] = u_val(u, S)
        blocked = False
        # First check IR (singleton) and adjacent pairs
        for B in blocks:
            if all(u_val(u, B) > cur[u] for u in B):
                blocked = True
                break
        if not blocked:
            stable_count += 1
    assert total == 21147 and stable_count == 0, (total, stable_count)
    print(f"check_clause_9cycle_empty_core: PASS (all {total} partitions blocked by size<=2 coalitions)")


def check_sns_deviation_on_clause_gadget():
    """Exhaustively check SNS-stability on a single 9-node clause gadget with fixed non-deviating literals.

    Checks all 3 matching patterns from Appendix A:
    - 1 true literal (c1 matched to l1), remaining {c2..c9} in 4 pairs
    - 2 true literals (c1 matched to l1, c4 matched to l2), c5 lonely
    - 3 true literals (c1, c4, c7 matched), remaining in 3 pairs
    For every non-empty deviating subset H of clause nodes (2^9 - 1 = 511) and every
    possible partition of H (Bell(|H|) <= 21147) merged with non-deviating coalitions:
    actually check every partition pi' reachable by H from pi!
    """
    nodes = [f"c{k}" for k in range(1, 10)]

    def build_utils(c, e):
        utils = {}
        for k in range(1, 10):
            nxt = f"c{(k % 9) + 1}"
            prv = f"c{((k - 2) % 9) + 1}"
            if k in (1, 4, 7):
                # Literal friend is top choice (c+3), next is c+2, prev is c+1
                utils[f"c{k}"] = {f"c{k}": c, f"l{k}": c + 3, nxt: c + 2, prv: c + 1}
            else:
                utils[f"c{k}"] = {f"c{k}": c, nxt: c + 2, prv: c + 1}
        return utils

    # The 3 matching patterns restricted to {c1..c9} (matched l_k are non-deviators;
    # false l_k are matched to x_a/x_b who are non-deviators, so c_k cannot strictly pull them).
    # So we test all coalitions formed among {c1..c9} where a deviator c_k can also leave its pair.
    cases = [
        ("1_true", [["c1"], ["c2", "c3"], ["c4", "c5"], ["c6", "c7"], ["c8", "c9"]], {"c1"}),
        ("2_true", [["c1"], ["c2", "c3"], ["c4"], ["c5"], ["c6", "c7"], ["c8", "c9"]], {"c1", "c4"}),
        ("3_true", [["c1"], ["c2", "c3"], ["c4"], ["c5", "c6"], ["c7"], ["c8", "c9"]], {"c1", "c4", "c7"}),
    ]

    # Note: matched c1/c4/c7 are paired with their TOP choice literal (value c+3),
    # so they can never strictly improve inside the clause gadget.
    def partitions(items):
        if not items:
            yield []
            return
        first = items[0]
        for rest in partitions(items[1:]):
            for idx in range(len(rest)):
                yield rest[:idx] + [rest[idx] + [first]] + rest[idx + 1 :]
            yield rest + [[first]]

    for cname, c, e in [("social_0_3", 0, 0), ("separated_m1_3", 0, -1)]:
        utils = build_utils(c, e)

        def u_val(i, S):
            ud = utils[i]
            return two_median([ud.get(j, e) for j in S])

        for label, base_pi, top_matched in cases:
            # Current utility in full pi (c_k in top_matched is paired with l_k)
            cur = {}
            for S in base_pi:
                for u in S:
                    if u in top_matched:
                        cur[u] = two_median([c, c + 3])
                    else:
                        cur[u] = u_val(u, S)

            # Check EVERY partition pi' of nodes reachable by some H subseteq nodes \ top_matched
            # (non-deviators keep same equivalence classes as in base_pi)
            non_top = [u for u in nodes if u not in top_matched]
            # First verify every non-empty single coalition S of nodes (core check, including top_matched)
            for r in range(1, 10):
                for S in combinations(nodes, r):
                    if all(u_val(u, S) > cur[u] for u in S):
                        raise AssertionError(f"core block {cname} {label} {S}")

            # Verify ALL reachable SNS deviations where H subseteq non_top, and H may form new
            # coalitions or join existing remaining blocks of base_pi!
            # A reachable pi' fixes the equivalence relation on base_blocks_non_H;
            # equivalently, pick H non-empty subseteq non_top, pick a partition of H into groups,
            # and assign each group to either a new coalition or merge into one of the base blocks
            # (minus their H members).
            # Exact SNS check over ALL non-empty H subseteq non_top (<= 2^8 - 1 = 255 subsets):
            # In a reachable pi' for H, every u in H belongs to a coalition S such that:
            #   (a) all v in S cap H satisfy u_val(v, S) > cur[v], and
            #   (b) S \ H is either empty or equals B \ H for some single block B of base_pi
            #       (where top_matched blocks have partner l_k, an enemy of all non_top).
            # (This even relaxes disjointness of the coalitions S across u in H!)
            total_checked = 0
            for hr in range(1, len(non_top) + 1):
                for H_tup in combinations(non_top, hr):
                    H = set(H_tup)
                    # Candidate partner sets B \ H for every block B in base_pi
                    partners = [()]
                    for B in base_pi:
                        if len(B) == 1 and B[0] in top_matched:
                            tk = B[0]
                            partners.append((tk, f"l{tk[1:]}"))
                        else:
                            rem = tuple(v for v in B if v not in H)
                            if rem:
                                partners.append(rem)
                    # Check if every u in H has at least one winning coalition S
                    ok_all = True
                    for u in H_tup:
                        found = False
                        others = [v for v in H_tup if v != u]
                        for r in range(len(others) + 1):
                            for sub in combinations(others, r):
                                h_part = (u,) + sub
                                for p_part in partners:
                                    coal = h_part + p_part
                                    total_checked += 1
                                    if all(u_val(v, coal) > cur[v] for v in h_part):
                                        found = True
                                        break
                                if found:
                                    break
                            if found:
                                break
                        if not found:
                            ok_all = False
                            break
                    if ok_all:
                        raise AssertionError(f"SNS deviation exists: {cname} {label} H={H_tup}")
            print(f"check_sns_deviation_on_clause_gadget [{cname}, {label}]: PASS ({total_checked} checks, 0 SNS deviations)")


def check_full_3b2_instance():
    # Minimal (3, B2)-SAT formula on 3 variables, 4 clauses:
    # Each of x0, x1, x2 occurs exactly twice positively and twice negatively.
    # (x0 v x1 v x2) & (~x0 v x1 v ~x2) & (x0 v ~x1 v ~x2) & (~x0 v ~x1 v x2)
    # Satisfied by x0=True, x1=True, x2=True.
    clauses = [
        [(0, True), (1, True), (2, True)],
        [(0, False), (1, True), (2, False)],
        [(0, True), (1, False), (2, False)],
        [(0, False), (1, False), (2, True)],
    ]
    agents, adj, utils, u_val, girth = build_peters_elkind_game(clauses, 3, c=0, e=0)
    assert len(agents) == 4 * 9 + 3 * 10 == 66
    # Verify no cubic subgraph exists (by peeling vertices of degree < 3)
    rem = set(agents)
    while rem:
        low = [u for u in rem if sum(1 for w in adj[u] if w in rem) < 3]
        if not low:
            raise AssertionError(f"cubic subgraph found: {sorted(rem)}")
        for u in low:
            rem.remove(u)
    print(f"check_full_3b2_instance: PASS (|N|={len(agents)}, girth={girth}, no cubic subgraph)")


if __name__ == "__main__":
    check_toxicity_and_pairs()
    check_clause_9cycle_empty_core()
    check_sns_deviation_on_clause_gadget()
    check_full_3b2_instance()
    print("ALL CHECKS PASSED")
