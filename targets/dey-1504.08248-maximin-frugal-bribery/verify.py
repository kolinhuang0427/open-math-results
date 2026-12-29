"""Pure-stdlib, zero-float, zero-div, zero-mod, zero-bitop verification for
targets/dey-1504.08248-maximin-frugal-bribery/PROOF.md.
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


def half_exact(x):
    assert x >= 0
    q = 0
    while q + q < x:
        q += 1
    assert q + q == x, "Expected even integer"
    return q


def split_digraph(num_v, arcs):
    """Step 1: vertex splitting D -> D' eliminating loops and 2-cycles."""
    clean_arcs = []
    seen = set()
    for u, v in arcs:
        if u != v and (u, v) not in seen:
            seen.add((u, v))
            clean_arcs.append((u, v))
    v_prime = []
    for v in range(num_v):
        v_prime.append(("in", v))
        v_prime.append(("out", v))
    idx_of = {node: i for i, node in enumerate(v_prime)}
    arcs_prime = []
    for v in range(num_v):
        arcs_prime.append((idx_of[("in", v)], idx_of[("out", v)]))
    for u, v in clean_arcs:
        arcs_prime.append((idx_of[("out", u)], idx_of[("in", v)]))
    return len(v_prime), arcs_prime


def check_split_properties(num_v, arcs_prime):
    assert half_exact(num_v) >= 1
    arc_set = set(arcs_prime)
    assert len(arc_set) == len(arcs_prime)
    in_deg = [0] * num_v
    out_deg = [0] * num_v
    for u, v in arcs_prime:
        assert u != v, "Self-loop in D'"
        assert (v, u) not in arc_set, "2-cycle in D'"
        out_deg[u] += 1
        in_deg[v] += 1
    for v in range(num_v):
        assert in_deg[v] <= 2 and out_deg[v] <= 2
        assert in_deg[v] + out_deg[v] <= 3
    return in_deg, out_deg


def has_hamiltonian_cycle_bruteforce(num_v, arcs):
    if num_v == 0:
        return False
    arc_set = set()
    for u, v in arcs:
        if u != v:
            arc_set.add((u, v))
    if num_v == 1:
        return False
    rest = list(range(1, num_v))
    for perm in itertools.permutations(rest):
        prev = 0
        ok = True
        for nxt in perm:
            if (prev, nxt) not in arc_set:
                ok = False
                break
            prev = nxt
        if ok and (prev, 0) in arc_set:
            return True
    return False


def greedy_matching_color(num_v, arcs_prime):
    """Step 2: greedy <= 5 proper edge-coloring of underlying simple graph."""
    adj_colors = [set() for _ in range(num_v)]
    classes = [[] for _ in range(5)]
    for u, v in arcs_prime:
        chosen = None
        for c in range(5):
            if c not in adj_colors[u] and c not in adj_colors[v]:
                chosen = c
                break
        assert chosen is not None, "Greedy 5-coloring failed"
        adj_colors[u].add(chosen)
        adj_colors[v].add(chosen)
        classes[chosen].append((u, v))
    nonempty = [cls for cls in classes if cls]
    # Verify disjointness and partition
    all_arcs = []
    for cls in nonempty:
        used = set()
        for u, v in cls:
            assert u not in used and v not in used
            used.add(u)
            used.add(v)
            all_arcs.append((u, v))
    assert set(all_arcs) == set(arcs_prime)
    assert len(all_arcs) == len(arcs_prime)
    assert len(nonempty) <= 5
    return nonempty


def matching_pair_votes(n, matching, cand_w, cand_p):
    """Returns (sigma_1, sigma_2) over {0..n-1, cand_w, cand_p}."""
    matched = set()
    blocks = []
    for u, v in matching:
        blocks.append([u, v])
        matched.add(u)
        matched.add(v)
    for z in range(n):
        if z not in matched:
            blocks.append([z])
    v1 = []
    for b in blocks:
        v1.extend(b)
    v1.append(cand_w)
    v1.append(cand_p)
    v2 = []
    for b in reversed(blocks):
        v2.extend(b)
    v2.append(cand_w)
    v2.append(cand_p)
    return v1, v2


def compute_margins(num_cands, votes):
    """Compute exact pairwise margin matrix D[a][b] = N(a,b) - N(b,a)."""
    n_votes = len(votes)
    wins = [[0] * num_cands for _ in range(num_cands)]
    for vote in votes:
        assert len(vote) == num_cands and len(set(vote)) == num_cands
        pos = [0] * num_cands
        for rank, cand in enumerate(vote):
            pos[cand] = rank
        for a in range(num_cands):
            pa = pos[a]
            row = wins[a]
            for b in range(num_cands):
                if pa < pos[b]:
                    row[b] += 1
    margins = [[0] * num_cands for _ in range(num_cands)]
    for a in range(num_cands):
        for b in range(num_cands):
            if a != b:
                assert wins[a][b] + wins[b][a] == n_votes
                margins[a][b] = wins[a][b] - wins[b][a]
    return wins, margins


def maximin_scores(num_cands, margins):
    scores = []
    for a in range(num_cands):
        vals = [margins[a][b] for b in range(num_cands) if b != a]
        scores.append(min(vals))
    return scores


def maximin_winners(scores):
    best = max(scores)
    return [i for i, s in enumerate(scores) if s == best]


def candidate_wins(scores, cand_p, mode, lex_order=None):
    winners = maximin_winners(scores)
    if mode == "unique":
        return winners == [cand_p]
    if mode == "co":
        return cand_p in winners
    if mode == "lex":
        assert lex_order is not None
        best_rank = None
        chosen = None
        pos = {c: r for r, c in enumerate(lex_order)}
        for w in winners:
            if best_rank is None or pos[w] < best_rank:
                best_rank = pos[w]
                chosen = w
        return chosen == cand_p
    raise AssertionError("Unknown mode: " + mode)


def build_election(n, arcs_prime, mode, lex_order=None):
    """Step 3: Construct (T, M, alpha, cand_w, cand_p)."""
    assert n >= 14
    half_n = half_exact(n)
    cand_w = n
    cand_p = n + 1
    num_cands = n + 2
    n0 = n + n + 2
    alpha = {}
    if mode == "co":
        for v in range(n):
            alpha[v] = 4
    elif mode == "unique":
        for v in range(n):
            alpha[v] = 6
    elif mode == "lex":
        assert lex_order is not None
        pos = {c: r for r, c in enumerate(lex_order)}
        for v in range(n):
            alpha[v] = 4 if pos[cand_p] < pos[v] else 6
    else:
        raise AssertionError("Unknown mode: " + mode)

    matchings = greedy_matching_color(n, arcs_prime)
    t0 = []
    for m in matchings:
        s1, s2 = matching_pair_votes(n, m, cand_w, cand_p)
        t0.append(list(s1))
        t0.append(list(s2))
        t0.append(list(s1))
        t0.append(list(s2))
        m_plus = [(u, v) for (u, v) in m if alpha[v] == 6]
        if m_plus:
            sp1, sp2 = matching_pair_votes(n, m_plus, cand_w, cand_p)
            t0.append(list(sp1))
            t0.append(list(sp2))
    used = len(t0)
    assert used <= n0
    pad_pairs = half_exact(n0 - used)
    z1, z2 = matching_pair_votes(n, [], cand_w, cand_p)
    for _ in range(pad_pairs):
        t0.append(list(z1))
        t0.append(list(z2))
    assert len(t0) == n0

    # Move w to the top in the first n - 1 votes
    t_votes = []
    for idx, vote in enumerate(t0):
        if idx < n - 1:
            rest = [c for c in vote if c != cand_w]
            t_votes.append([cand_w] + rest)
        else:
            t_votes.append(list(vote))

    # Build M: n/2 copies of p > w > pi, n/2 copies of p > w > pi_rev
    pi = list(range(n))
    pi_rev = list(reversed(pi))
    m_votes = []
    for _ in range(half_n):
        m_votes.append([cand_p, cand_w] + pi)
        m_votes.append([cand_p, cand_w] + pi_rev)
    assert len(m_votes) == n

    # Verify exact D_T matrix and initial election E = T + M
    _, d_t = compute_margins(num_cands, t_votes)
    arc_set = set(arcs_prime)
    for u in range(n):
        for v in range(n):
            if u == v:
                continue
            if (u, v) in arc_set:
                assert d_t[u][v] == alpha[v]
                assert d_t[v][u] == -alpha[v]
            elif (v, u) not in arc_set:
                assert d_t[u][v] == 0
        assert d_t[cand_w][u] == -4
        assert d_t[u][cand_w] == 4
        assert d_t[cand_w][cand_p] == n0
        assert d_t[u][cand_p] == n0

    e_votes = t_votes + m_votes
    _, d_e = compute_margins(num_cands, e_votes)
    s_e = maximin_scores(num_cands, d_e)
    assert s_e[cand_w] == n - 4
    assert s_e[cand_p] == -n - 2
    for v in range(n):
        assert s_e[v] <= -4 and s_e[v] < s_e[cand_w]
    assert maximin_winners(s_e) == [cand_w]

    # Verify exact vulnerability: 0 in T, all n in M
    for vote in t_votes:
        assert vote.index(cand_w) < vote.index(cand_p)
    for vote in m_votes:
        assert vote.index(cand_p) < vote.index(cand_w)

    return t_votes, m_votes, alpha, cand_w, cand_p


def make_ham_profile(cycle, cand_w, cand_p):
    n = len(cycle)
    m_prime = []
    for r in range(n):
        shifted = cycle[r:] + cycle[:r]
        m_prime.append([cand_p] + shifted + [cand_w])
    return m_prime


def verify_split_equivalence():
    cases = [
        # (num_v, arcs, expected_ham)
        (3, [(0, 0), (0, 1), (1, 0), (1, 2), (2, 0)], True),
        (4, [(0, 1), (1, 0), (2, 3), (3, 2), (0, 2), (2, 1), (1, 3), (3, 0)], True),
        (4, [(0, 1), (1, 0), (2, 3), (3, 2), (0, 2)], False),
        (5, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 3), (0, 3), (1, 4)], False),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2), (2, 4)], True),
    ]
    for num_v, arcs, expected in cases:
        h_d = has_hamiltonian_cycle_bruteforce(num_v, arcs)
        assert h_d == expected
        n_p, arcs_p = split_digraph(num_v, arcs)
        assert n_p == num_v + num_v
        check_split_properties(n_p, arcs_p)
        h_dp = has_hamiltonian_cycle_bruteforce(n_p, arcs_p)
        assert h_dp == h_d
    return len(cases)


def verify_forward_and_sharpness():
    tests = 0
    for k in (7, 8, 10):
        # Build D with directed Hamiltonian cycle 0->1->...->k-1->0 plus chords
        # keeping in_deg <= 2, out_deg <= 2 (including 2-cycles and a self-loop).
        arcs = [(i, i + 1 if i + 1 < k else 0) for i in range(k)]
        arcs.append((0, 0))  # self-loop removed by split
        arcs.append((1, 0))  # 2-cycle chord
        arcs.append((2, 4))  # skip chord
        arcs.append((4, 2))  # 2-cycle chord
        arcs.append((5, 3))  # backward chord
        n, arcs_p = split_digraph(k, arcs)
        check_split_properties(n, arcs_p)
        cycle = []
        for i in range(k):
            cycle.append(i + i)      # i_in
            cycle.append(i + i + 1)  # i_out

        # Check all 5 winner/tie-breaking settings
        cand_w = n
        cand_p = n + 1
        lex_mixed = []
        for i in range(half_exact(n)):
            lex_mixed.append(i)
        lex_mixed.append(cand_p)
        for i in range(half_exact(n), n):
            lex_mixed.append(i)
        lex_mixed.append(cand_w)

        lex_p_first = [cand_p] + list(range(n)) + [cand_w]
        lex_p_last = list(range(n)) + [cand_w, cand_p]

        configs = [
            ("unique", None),
            ("co", None),
            ("lex", lex_mixed),
            ("lex", lex_p_first),
            ("lex", lex_p_last),
        ]
        for mode, lex_order in configs:
            t_votes, _, alpha, cw, cp = build_election(n, arcs_p, mode, lex_order)
            m_prime = make_ham_profile(cycle, cw, cp)
            e_prime = t_votes + m_prime
            _, d_ep = compute_margins(n + 2, e_prime)
            s_ep = maximin_scores(n + 2, d_ep)
            assert s_ep[cp] == -n - 2
            assert s_ep[cw] == -n - 4
            assert candidate_wins(s_ep, cp, mode, lex_order)
            if mode == "co":
                assert set(maximin_winners(s_ep)) == set([cp] + cycle)
            elif mode == "unique":
                assert maximin_winners(s_ep) == [cp]
            else:
                for v in range(n):
                    if alpha[v] == 6:
                        assert s_ep[v] == -n - 4
                    else:
                        assert s_ep[v] == -n - 2
            tests += 1

    # Sharpness check: C_7 sqcup C_7 (n = 14) with 2 disjoint 7-cycles.
    # Show that a 14-vote profile M'_attack achieves N_{M'}(v, u_v) == 2 on every vertex,
    # which would falsely defeat p if alpha_v = 6 were mistakenly used under co-winner,
    # but is cleanly rejected by our alpha_v = 4!
    c_a = [0, 1, 2, 3, 4, 5, 6]
    c_b = [7, 8, 9, 10, 11, 12, 13]
    arcs_2c7 = [(i, i + 1 if i + 1 < 7 else 0) for i in range(7)]
    arcs_2c7 += [(7 + i, 7 + i + 1 if i + 1 < 7 else 7) for i in range(7)]
    t_co, _, _, cw, cp = build_election(14, arcs_2c7, "co", None)
    t_uniq, _, _, _, _ = build_election(14, arcs_2c7, "unique", None)
    m_attack = []
    for r in range(7):
        sa = c_a[r:] + c_a[:r]
        sb = c_b[r:] + c_b[:r]
        m_attack.append([cp] + sa + sb + [cw])
        m_attack.append([cp] + sa + sb + [cw])
    # Each arc of c_a and c_b is reversed in exactly 2 votes of m_attack!
    wins_m, _ = compute_margins(16, m_attack)
    _, d_co = compute_margins(16, t_co + m_attack)
    for j in range(7):
        prev_a = c_a[j - 1]
        assert wins_m[c_a[j]][prev_a] == 2
        prev_b = c_b[j - 1]
        assert wins_m[c_b[j]][prev_b] == 2
    s_co = maximin_scores(16, d_co)
    # With our correct alpha_v = 4, every vertex scores -14 > -16 = S(p), so p FAILS!
    assert s_co[cp] == -16
    assert all(s_co[v] == -14 for v in range(14))
    assert not candidate_wins(s_co, cp, "co", None)
    # Contrast: with alpha_v = 6 (t_uniq), every vertex scores -16 == S(p),
    # which would have been a FALSE YES under co-winner, though rejected by unique-winner!
    _, d_bad = compute_margins(16, t_uniq + m_attack)
    s_bad = maximin_scores(16, d_bad)
    assert s_bad[cp] == -16
    assert all(s_bad[v] == -16 for v in range(14))
    assert candidate_wins(s_bad, cp, "co", None)      # confirms alpha=6 fails for co!
    assert not candidate_wins(s_bad, cp, "unique", None)  # unique rejects the tie!
    return tests


def verify_backward_and_adversarial():
    # 1. Exhaustive check that every strict linear order on a q-cycle (q >= 2) reverses >= 1 arc
    for q in range(2, 7):
        for perm in itertools.permutations(range(q)):
            pos = [0] * q
            for r, x in enumerate(perm):
                pos[x] = r
            revs = 0
            for j in range(q):
                prev = q - 1 if j == 0 else j - 1
                if pos[j] < pos[prev]:
                    revs += 1
            assert revs >= 1

    # 2. Exhaustive multiset check for C_3 (all 6-vote multisets over 3! = 6 orders)
    # Confirms no 6-vote profile satisfies N(j, j-1) <= 1 for all j in {0, 1, 2}.
    perms3 = list(itertools.permutations(range(3)))
    checked_multisets = 0
    for ms in itertools.combinations_with_replacement(range(len(perms3)), 6):
        checked_multisets += 1
        rev_counts = [0, 0, 0]
        for pid in ms:
            perm = perms3[pid]
            pos = [0, 0, 0]
            for r, x in enumerate(perm):
                pos[x] = r
            for j in range(3):
                prev = 2 if j == 0 else j - 1
                if pos[j] < pos[prev]:
                    rev_counts[j] += 1
        assert max(rev_counts) >= 2
    assert checked_multisets == 462

    # 3. Full n = 14 non-Hamiltonian split digraph (C_4 sqcup C_3 with one-way arcs
    # C_4 -> C_3, so every vertex has in_deg >= 1, out_deg >= 1, in/out <= 2).
    arcs_nonham = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 4),
        (0, 4), (2, 6),
    ]
    assert not has_hamiltonian_cycle_bruteforce(7, arcs_nonham)
    n, arcs_p = split_digraph(7, arcs_nonham)
    assert n == 14
    check_split_properties(n, arcs_p)

    # Check non-arc margin lower bound and adversarial M' profiles across all 3 modes
    cw, cp = n, n + 1
    lex_mixed = [0, 1, 2, 3, 4, 5, 6, cp, 7, 8, 9, 10, 11, 12, 13, cw]
    configs = [("unique", None), ("co", None), ("lex", lex_mixed)]
    adv_profiles = []
    # Profile family A: cyclic shifts of C_8 and C_6 combined (various offsets/repeats)
    c8 = [0, 1, 2, 3, 4, 5, 6, 7]
    c6 = [8, 9, 10, 11, 12, 13]
    for off in range(6):
        prof = []
        for r in range(14):
            r8 = r
            while r8 >= 8:
                r8 -= 8
            r6 = r + off
            while r6 >= 6:
                r6 -= 6
            s8 = c8[r8:] + c8[:r8]
            s6 = c6[r6:] + c6[:r6]
            prof.append([cp] + s8 + s6 + [cw])
        adv_profiles.append(prof)
    # Profile family B: interleaved shifts + reversed orders + w placed above/below
    for off in range(8):
        prof = []
        for r in range(14):
            r8 = r + off
            while r8 >= 8:
                r8 -= 8
            r6 = r
            while r6 >= 6:
                r6 -= 6
            s8 = c8[r8:] + c8[:r8]
            s6 = c6[r6:] + c6[:r6]
            if r < 7:
                prof.append([cp] + s6 + s8 + [cw])
            else:
                prof.append([cp] + list(reversed(s8)) + s6 + [cw])
        adv_profiles.append(prof)
    # Profile family C: single-candidate killer attempts + all-equal profiles
    for start in range(14):
        base = list(range(start, 14)) + list(range(start))
        adv_profiles.append([[cp] + base + [cw]] * 14)
        adv_profiles.append([base + [cw, cp]] * 14)

    arc_set = set(arcs_p)
    trials = 0
    for mode, lex_order in configs:
        t_votes, _, _, _, _ = build_election(n, arcs_p, mode, lex_order)
        _, d_t = compute_margins(n + 2, t_votes)
        # Verify no non-arc pair can ever reach -n - 2 even with N_{M'}(v, u) = 0
        for v in range(n):
            for u in range(n):
                if u != v and (u, v) not in arc_set:
                    assert d_t[v][u] >= 0
                    assert d_t[v][u] - n > -n - 2
            assert d_t[v][cw] - n > -n - 2
            assert d_t[v][cp] - n > -n - 2
        for prof in adv_profiles:
            _, d_ep = compute_margins(n + 2, t_votes + prof)
            s_ep = maximin_scores(n + 2, d_ep)
            assert not candidate_wins(s_ep, cp, mode, lex_order)
            trials += 1

    return checked_multisets, trials


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    split_cases = verify_split_equivalence()
    print("SPLIT_EQUIV_OK cases=" + str(split_cases))

    fwd_tests = verify_forward_and_sharpness()
    print("FORWARD_AND_SHARPNESS_OK tests=" + str(fwd_tests))

    ms_checked, adv_trials = verify_backward_and_adversarial()
    print(
        "BACKWARD_AND_ADVERSARIAL_OK c3_multisets="
        + str(ms_checked)
        + " adv_trials="
        + str(adv_trials)
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
