#!/usr/bin/env python3
"""Exact pure-integer zero-float stdlib verifier for aziz-1407.3247-pav-wm-polywd.

Verifies the NP-hardness proof of single-manipulator PAV Winner Manipulation
on a polynomial-time recognizable family F with strict unique polynomial-time
Winner Determination (arXiv:1407.3247v1, AAMAS 2015, av1.tex L970-974, L991-995).
All PAV scores are scaled by L = lcm(1, 2, ..., t) using pure integer math.
"""

import ast
import itertools


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return (a // gcd(a, b)) * b if (a and b) else 0


def lcm_upto(m):
    res = 1
    for i in range(1, m + 1):
        res = lcm(res, i)
    return res


def scaled_harmonic(x, scale):
    """Return exact integer scale * H_x (requires lcm_upto(x) | scale)."""
    total = 0
    for i in range(1, x + 1):
        assert scale % i == 0
        total += scale // i
    return total


def pav_score_scaled(ballots, committee, scale):
    """Exact integer scale * PAV(committee) over multiset ballots = [(frozenset, mult)]."""
    ws = set(committee)
    total = 0
    for b, mult in ballots:
        c = len(ws.intersection(b))
        if c:
            total += mult * scaled_harmonic(c, scale)
    return total


def build_core(n, edges, s):
    """Build (C, ballots, t, p, Q, V, D, M, B) for 3 <= s <= n (so t = s+1 >= 4)."""
    assert 3 <= s <= n
    t = s + 1
    deg = [0] * n
    seen_edges = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        e = (u, v) if u < v else (v, u)
        assert e not in seen_edges
        seen_edges.add(e)
        deg[u] += 1
        deg[v] += 1

    max_deg = max(deg) if deg else 0
    delta = max_deg if max_deg >= 1 else 1
    big_m = 4 * t
    big_b = big_m * (delta + n + t)

    q_cands = tuple(f"q{j}" for j in range(1, t + 1))
    v_cands = tuple(f"v{i}" for i in range(1, n + 1))
    p_cand = "p"
    d_cands = []
    ballots = []

    # 1. M copies of A_G
    for u, v in sorted(seen_edges):
        ballots.append((frozenset((v_cands[u], v_cands[v])), big_m))
    for i in range(n):
        for r in range(delta - deg[i]):
            dn = f"d_{i + 1}_{r + 1}"
            d_cands.append(dn)
            ballots.append((frozenset((v_cands[i], dn)), big_m))

    # 2. M copies of cross-edges Q x (V U {p})
    for q in q_cands:
        for v in v_cands:
            ballots.append((frozenset((q, v)), big_m))
        ballots.append((frozenset((p_cand, q)), big_m))

    # 3. Equalizing singleton ballots
    for q in q_cands:
        ballots.append((frozenset((q,)), big_m * (delta + t - 1)))
    for v in v_cands:
        ballots.append((frozenset((v,)), big_m * n))
    ballots.append((frozenset((p_cand,)), big_m * (delta + n)))

    # 4. One strict tie-breaking ballot v_q approving Q' = {q_1, ..., q_{t-1}}
    ballots.append((frozenset(q_cands[: t - 1]), 1))

    cands = q_cands + v_cands + (p_cand,) + tuple(d_cands)
    return cands, ballots, t, p_cand, q_cands, v_cands, tuple(d_cands), big_m, big_b


def reduce_is_to_pav(n, edges, s):
    """Full reduction including boundary cases, always producing t >= 4 in F."""
    yes_triv = (3, [], 3)
    no_triv = (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 3)
    if s <= 0:
        return build_core(*yes_triv)
    if s > n:
        return build_core(*no_triv)
    if s == 1:
        return build_core(*(yes_triv if n >= 1 else no_triv))
    if s == 2:
        has_non_edge = len(edges) < (n * (n - 1)) // 2
        return build_core(*(yes_triv if has_non_edge else no_triv))
    return build_core(n, edges, s)


def recognize_and_solve_wd(cands, ballots, k):
    """Unlabeled O(|C|+|A|) recognizer for Claim-1 sufficient family F' >= F (t >= 4).

    Returns (True, Q, M, B) when all Claim-1 sufficient conditions hold (guaranteeing Q
    is the strict unique PAV-winning k-committee with score B*k + H_{k-1}), else
    (False, None, 0, 0). Does not reconstruct the graph on V u {p} and D.
    """
    if k < 4 or len(cands) < k + 3:
        return False, None, 0, 0
    cset = set(cands)
    # Find the unique ballot of size >= 3; it must have size k-1 and multiplicity 1
    big_ballots = [(b, mult) for b, mult in ballots if len(b) >= 3]
    if len(big_ballots) != 1 or big_ballots[0][1] != 1 or len(big_ballots[0][0]) != k - 1:
        return False, None, 0, 0
    q_prime = set(big_ballots[0][0])
    if not q_prime.issubset(cset):
        return False, None, 0, 0

    a0 = [(b, mult) for b, mult in ballots if len(b) <= 2]
    wt = {c: 0 for c in cands}
    adj2 = {}
    for b, mult in a0:
        if len(b) == 1:
            (x,) = tuple(b)
            wt[x] += mult
        elif len(b) == 2:
            x, y = tuple(b)
            key = (x, y) if x < y else (y, x)
            adj2[key] = adj2.get(key, 0) + mult
            wt[x] += mult
            wt[y] += mult
        else:
            return False, None, 0, 0

    big_m = 4 * k
    # All size-2 multiplicities must equal big_m
    if any(mult != big_m for mult in adj2.values()):
        return False, None, 0, 0

    def has_edge(x, y):
        key = (x, y) if x < y else (y, x)
        return key in adj2

    # q_prime must have zero internal size-2 ballots and equal weight B > M
    qp_list = sorted(q_prime)
    for i in range(len(qp_list)):
        for j in range(i + 1, len(qp_list)):
            if has_edge(qp_list[i], qp_list[j]):
                return False, None, 0, 0
    big_b = wt[qp_list[0]]
    if big_b - big_m < 12 * k or any(wt[q] != big_b for q in qp_list):
        return False, None, 0, 0

    # Every candidate must have weight in {M, B}
    if any(wt[c] not in (big_m, big_b) for c in cands):
        return False, None, 0, 0

    # Identify unique q_t outside q_prime with weight B and no edge to q_prime
    qt_cands = [
        c for c in cands
        if c not in q_prime and wt[c] == big_b and all(not has_edge(c, q) for q in qp_list)
    ]
    if len(qt_cands) != 1:
        return False, None, 0, 0
    q_set = set(q_prime) | {qt_cands[0]}
    q_list = sorted(q_set)
    # Every candidate outside Q of weight B must share a size-2 ballot with every q in Q
    for c in cands:
        if c not in q_set and wt[c] == big_b:
            if any(not has_edge(c, q) for q in q_list):
                return False, None, 0, 0
    return True, tuple(q_list), big_m, big_b


def has_indep_set(n, edges, s):
    eset = {(u, v) if u < v else (v, u) for u, v in edges}
    for sub in itertools.combinations(range(n), s):
        if all(((sub[i], sub[j]) if sub[i] < sub[j] else (sub[j], sub[i])) not in eset
               for i in range(len(sub)) for j in range(i + 1, len(sub))):
            return sub
    return None


def verify_identity_and_weights(cands, ballots, t, p, q_cands, v_cands, d_cands, big_m, big_b):
    a0 = [(b, mult) for b, mult in ballots if len(b) <= 2]
    wt = {c: 0 for c in cands}
    edges2 = []
    for b, mult in a0:
        if len(b) == 1:
            (x,) = tuple(b)
            wt[x] += mult
        else:
            edges2.append((b, mult))
            for x in b:
                wt[x] += mult
    for c in q_cands + v_cands + (p,):
        assert wt[c] == big_b, (c, wt[c], big_b)
    for d in d_cands:
        assert wt[d] == big_m, (d, wt[d], big_m)
    assert big_b - big_m >= 12 * t
    # Check identity (1) on all committees when small
    if len(cands) <= 10:
        scale = lcm_upto(t)
        assert scale % 2 == 0
        for w in itertools.combinations(cands, t):
            ws = set(w)
            lhs = pav_score_scaled(a0, w, scale)
            wt_sum = sum(wt[c] for c in w)
            p_cnt = sum(mult for b, mult in edges2 if b.issubset(ws))
            rhs = scale * wt_sum - (scale // 2) * p_cnt
            assert lhs == rhs, (w, lhs, rhs)
    # Check unlabeled recognizer recovers exact Q
    ok, rec_q, rec_m, rec_b = recognize_and_solve_wd(cands, ballots, t)
    assert ok and set(rec_q) == set(q_cands) and rec_m == big_m and rec_b == big_b


def suite1_and_2():
    cases = [
        ("K4, s=3 (NO)", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 3, False),
        ("K4-e, s=3 (NO)", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], 3, False),
        ("K1,3, s=3 (YES)", 4, [(0, 1), (0, 2), (0, 3)], 3, True),
        ("empty3, s=3 (YES, delta=1)", 3, [], 3, True),
        ("C4, s=2 (boundary YES)", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2, True),
        ("K3, s=2 (boundary NO)", 3, [(0, 1), (1, 2), (0, 2)], 2, False),
        ("empty3, s=1 (boundary YES)", 3, [], 1, True),
        ("K2, s=3 (boundary NO)", 2, [(0, 1)], 3, False),
        ("K3, s=0 (boundary YES)", 3, [(0, 1), (1, 2), (0, 2)], 0, True),
    ]
    total_wd_comms = 0
    total_no_pairs = 0
    for name, n, edges, s, want in cases:
        cands, ballots, t, p, q_cands, v_cands, d_cands, big_m, big_b = reduce_is_to_pav(n, edges, s)
        assert t >= 4
        verify_identity_and_weights(cands, ballots, t, p, q_cands, v_cands, d_cands, big_m, big_b)
        scale = lcm_upto(t)
        assert (has_indep_set(n, edges, s) is not None) == want

        # Check WD: Q is strict unique winner
        all_w = list(itertools.combinations(cands, t))
        q_sc = pav_score_scaled(ballots, q_cands, scale)
        assert q_sc == scale * big_b * t + scaled_harmonic(t - 1, scale)
        for w in all_w:
            if set(w) == set(q_cands):
                continue
            sc = pav_score_scaled(ballots, w, scale)
            assert sc < q_sc, (name, "WD fail", w, sc, q_sc)
            total_wd_comms += 1

        if want:
            # Find IS on the actual reduced instance (for boundary cases, build_core's graph!)
            if s <= 2:
                is_wit = (0, 1, 2)
            else:
                is_wit = has_indep_set(n, edges, s)
            w_star = (p,) + tuple(v_cands[i] for i in is_wit)
            b2 = ballots + [(frozenset(w_star), 1)]
            ws_sc = pav_score_scaled(b2, w_star, scale)
            assert ws_sc == scale * big_b * t + scaled_harmonic(t, scale)
            for w in all_w:
                if set(w) == set(w_star):
                    continue
                sc = pav_score_scaled(b2, w, scale)
                assert sc < ws_sc, (name, "YES not unique", w, sc, ws_sc)
        else:
            # Exhaustively check ALL manipulator ballots over core U {all subsets <= t}
            if len(cands) <= 10:
                all_am = [sub for r in range(len(cands) + 1) for sub in itertools.combinations(cands, r)]
            else:
                core = q_cands + (p,) + v_cands
                all_am = [sub for r in range(len(core) + 1) for sub in itertools.combinations(core, r)]
            for am in all_am:
                b2 = ballots + [(frozenset(am), 1)]
                q2 = pav_score_scaled(b2, q_cands, scale)
                for w in all_w:
                    if p not in w:
                        continue
                    sc = pav_score_scaled(b2, w, scale)
                    assert sc < q2, (name, "NO fail", am, w, sc, q2)
                    total_no_pairs += 1
            # Also explicitly verify dummy-containing ballots cannot help any W containing p beat Q
            if d_cands:
                am_d = (p,) + v_cands[: t - 2] + (d_cands[0],)
                b2 = ballots + [(frozenset(am_d), 1)]
                q2 = pav_score_scaled(b2, q_cands, scale)
                for w in all_w:
                    if p in w:
                        assert pav_score_scaled(b2, w, scale) < q2
                        total_no_pairs += 1

    print(
        f"Suite 1+2 PASS: {len(cases)}/{len(cases)} cases, identity+unlabeled-WD OK, "
        f"wd_checked={total_wd_comms}, no_pairs={total_no_pairs}"
    )


def suite3_scale_and_invariants():
    # C_12, s=6 (t=7)
    n = 12
    s = 6
    edges = [(i, (i + 1) % n) for i in range(n)]
    cands, ballots, t, p, q_cands, v_cands, d_cands, big_m, big_b = reduce_is_to_pav(n, edges, s)
    assert t == 7
    assert len(d_cands) == 0
    assert len(cands) == t + n + 1
    assert big_m == 28
    # Exact voter count formula from PROOF.md
    m_edges = len(edges)
    delta = 2
    want_voters = big_m * (m_edges + 0 + t * n + t + t * (delta + t - 1) + n * n + delta + n) + 1
    got_voters = sum(mult for _, mult in ballots)
    assert got_voters == want_voters, (got_voters, want_voters)
    verify_identity_and_weights(cands, ballots, t, p, q_cands, v_cands, d_cands, big_m, big_b)
    scale = lcm_upto(t)
    w_star = (p,) + tuple(v_cands[2 * i] for i in range(6))
    b2 = ballots + [(frozenset(w_star), 1)]
    q_sc = pav_score_scaled(ballots, q_cands, scale)
    ws_sc = pav_score_scaled(b2, w_star, scale)
    assert q_sc == scale * big_b * t + scaled_harmonic(t - 1, scale)
    assert ws_sc == scale * big_b * t + scaled_harmonic(t, scale)
    assert ws_sc - q_sc == scale // t
    # Negative tests for recognizer:
    # (a) corrupt one size-2 ballot multiplicity
    bad_b = list(ballots)
    b0, m0 = bad_b[0]
    bad_b[0] = (b0, m0 + 1)
    assert not recognize_and_solve_wd(cands, bad_b, t)[0]
    # (b) corrupt one candidate weight to neither M nor B via extra singleton
    bad_w = list(ballots) + [(frozenset([v_cands[0]]), 1)]
    assert not recognize_and_solve_wd(cands, bad_w, t)[0]
    # (c) drop cross-edge between a weight-B candidate and q_t, preserving weights via singletons
    bad_e = []
    dropped = False
    for b, mult in ballots:
        if not dropped and b == frozenset([v_cands[0], q_cands[-1]]):
            bad_e.append((frozenset([v_cands[0]]), mult))
            bad_e.append((frozenset([q_cands[-1]]), mult))
            dropped = True
        else:
            bad_e.append((b, mult))
    assert dropped and not recognize_and_solve_wd(cands, bad_e, t)[0]
    print(f"Suite 3 PASS: C_12 (s=6, t=7, |C|={len(cands)}, |A|={got_voters}, gap=1/{t}) + neg recognizer")


def suite4_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    banned_imports = {"math", "numpy", "scipy", "sympy", "fractions", "decimal", "random", "cmath", "statistics"}
    banned_calls = {"float", "complex", "round"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_imports:
                bad.append(("from", node.lineno, node.module))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                bad.append(("const", node.lineno, repr(node.value)))
        elif isinstance(node, (ast.Div, ast.Pow)):
            bad.append(("op", node.lineno, type(node).__name__))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                bad.append(("call", node.lineno, node.func.id))
    assert not bad, f"AST_BAD: {bad}"
    print(f"Suite 4 PASS: AST_BAD: {bad}")


def main():
    suite1_and_2()
    suite3_scale_and_invariants()
    suite4_ast_audit()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
